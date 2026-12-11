#!/usr/bin/env python3
"""Cliente de monitoreo: registra estado por TCP y envía latidos por UDP."""
import argparse
import json
import socket
import time
from datetime import datetime, timezone

def timestamp():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

def send_tcp(server, port, payload):
    message = (json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8")
    with socket.create_connection((server, port), timeout=4) as sock:
        sock.settimeout(4)
        sock.sendall(message)
        response = sock.recv(4096).decode("utf-8", errors="replace").strip()
        print("[TCP] Respuesta:", response)

def send_udp(server, port, payload):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.sendto(data, (server, port))
    print("[UDP] Latido enviado")

def main():
    parser = argparse.ArgumentParser(description="Cliente del monitor de red")
    parser.add_argument("--server", default="127.0.0.1", help="IP del servidor")
    parser.add_argument("--id", required=True, help="Nombre único del dispositivo")
    parser.add_argument("--interval", type=int, default=10, help="Segundos entre envíos")
    parser.add_argument("--tcp-port", type=int, default=5000)
    parser.add_argument("--udp-port", type=int, default=5001)
    args = parser.parse_args()
    if args.interval < 1:
        parser.error("--interval debe ser al menos 1 segundo")

    print(f"Cliente {args.id}; servidor {args.server}; Ctrl+C para salir")
    try:
        while True:
            payload = {
                "device_id": args.id,
                "status": "conectado",
                "message": "Dispositivo activo",
                "timestamp": timestamp()
            }
            try:
                send_tcp(args.server, args.tcp_port, payload)
            except OSError as exc:
                print("[TCP] No se pudo registrar:", exc)
            try:
                send_udp(args.server, args.udp_port, {
                    "device_id": args.id, "timestamp": timestamp(), "event": "heartbeat"
                })
            except OSError as exc:
                print("[UDP] No se pudo enviar latido:", exc)
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("\nCliente detenido.")

if __name__ == "__main__":
    main()
