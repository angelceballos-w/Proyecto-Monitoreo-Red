#!/usr/bin/env python3
"""Servidor de monitoreo: TCP (datos), UDP (latidos) y HTTP (panel)."""
import argparse
import json
import socket
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

devices = {}
lock = threading.Lock()

def now_iso():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

def update_device(device_id, source_ip, status=None, message=None, via=None):
    with lock:
        item = devices.setdefault(device_id, {
            "device_id": device_id, "first_seen": now_iso()
        })
        item["ip"] = source_ip
        item["last_seen"] = now_iso()
        if status is not None:
            item["status"] = status
        if message is not None:
            item["message"] = message
        if via:
            item["last_via"] = via

def tcp_server(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((host, port))
        sock.listen()
        print(f"[TCP] Escuchando en {host}:{port}")
        while True:
            conn, addr = sock.accept()
            threading.Thread(target=handle_tcp, args=(conn, addr), daemon=True).start()

def handle_tcp(conn, addr):
    with conn:
        conn.settimeout(5)
        data = b""
        try:
            while b"\n" not in data and len(data) < 65536:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                data += chunk
            if not data:
                return
            payload = json.loads(data.split(b"\n", 1)[0].decode("utf-8"))
            device_id = str(payload.get("device_id", "")).strip()
            if not device_id:
                raise ValueError("Falta device_id")
            update_device(device_id, addr[0], payload.get("status", "conectado"),
                          payload.get("message", "Registro recibido"), "TCP")
            response = {"ok": True, "received_at": now_iso(), "protocol": "TCP"}
            conn.sendall((json.dumps(response) + "\n").encode("utf-8"))
            print(f"[TCP] {device_id} desde {addr[0]}")
        except (ValueError, json.JSONDecodeError, socket.timeout) as exc:
            try:
                conn.sendall((json.dumps({"ok": False, "error": str(exc)}) + "\n").encode())
            except OSError:
                pass

def udp_server(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((host, port))
        print(f"[UDP] Escuchando en {host}:{port}")
        while True:
            data, addr = sock.recvfrom(65535)
            try:
                payload = json.loads(data.decode("utf-8"))
                device_id = str(payload.get("device_id", "")).strip()
                if not device_id:
                    continue
                update_device(device_id, addr[0], via="UDP")
                print(f"[UDP] Latido de {device_id} desde {addr[0]}")
            except (UnicodeDecodeError, json.JSONDecodeError):
                print(f"[UDP] Paquete inválido desde {addr[0]}")

class DashboardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/devices":
            with lock:
                snapshot = list(devices.values())
            body = json.dumps(snapshot, ensure_ascii=False, indent=2).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        html = """<!doctype html><html lang="es"><head><meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Monitor de red</title><style>
        body{font:16px Arial;margin:35px;background:#f4f6f8;color:#17202a}
        main{max-width:950px;margin:auto;background:white;padding:25px;border-radius:12px}
        table{width:100%;border-collapse:collapse;margin-top:18px}
        th,td{text-align:left;padding:11px;border-bottom:1px solid #ddd}
        th{background:#174a70;color:white}.muted{color:#667}
        </style></head><body><main><h1>Monitor de dispositivos de red</h1>
        <p class="muted">Panel HTTP · actualización automática cada 3 segundos</p>
        <p id="count">Consultando dispositivos...</p><table><thead><tr>
        <th>Dispositivo</th><th>IP observada</th><th>Estado TCP</th>
        <th>Último contacto</th><th>Último protocolo</th></tr></thead>
        <tbody id="rows"></tbody></table></main><script>
        async function refresh(){try{let r=await fetch('/api/devices');let d=await r.json();
        document.getElementById('count').textContent='Dispositivos registrados: '+d.length;
        document.getElementById('rows').innerHTML=d.map(x=>`<tr><td>${x.device_id}</td>
        <td>${x.ip||'-'}</td><td>${x.status||'Sin registro TCP'}</td>
        <td>${x.last_seen||'-'}</td><td>${x.last_via||'-'}</td></tr>`).join('');
        }catch(e){document.getElementById('count').textContent='Error consultando el servidor';}}
        refresh();setInterval(refresh,3000);</script></body></html>"""
        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("[HTTP]", fmt % args)

def main():
    parser = argparse.ArgumentParser(description="Servidor TCP/UDP/HTTP de monitoreo")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--tcp-port", type=int, default=5000)
    parser.add_argument("--udp-port", type=int, default=5001)
    parser.add_argument("--http-port", type=int, default=8000)
    args = parser.parse_args()

    threading.Thread(target=tcp_server, args=(args.host, args.tcp_port), daemon=True).start()
    threading.Thread(target=udp_server, args=(args.host, args.udp_port), daemon=True).start()
    httpd = ThreadingHTTPServer((args.host, args.http_port), DashboardHandler)
    print(f"[HTTP] Panel disponible en http://127.0.0.1:{args.http_port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nCerrando servidor...")
        httpd.server_close()

if __name__ == "__main__":
    main()
