[README.md](https://github.com/user-attachments/files/36198752/README.md)
# Sistema de Monitoreo de Dispositivos de Red

Proyecto integrador de Redes: arquitectura cliente-servidor con TCP, UDP y HTTP.

## 1. Requisitos
- Python 3.9 o superior.
- No requiere instalar paquetes externos.
- Para la demostración inicial, servidor y cliente pueden ejecutarse en la misma computadora.
- Para probar dos subredes reales, se necesita conectividad/enrutamiento entre ellas.

## 2. Archivos
- `codigo/servidor.py`: recibe registros TCP, latidos UDP y publica el panel HTTP.
- `codigo/cliente.py`: envía estado por TCP y latidos por UDP.
- `docs/DISEÑO_RED.md`: topología y direccionamiento propuesto.
- `docs/REPORTE_BASE.md`: borrador de reporte que debes completar con tus datos y evidencias.
- `docs/GUIA_PRUEBAS_Y_FIREWALL.md`: pruebas y comandos de monitoreo/firewall.
- `docs/GUION_PRESENTACION.md`: estructura sugerida para exponer.

## 3. Ejecutar en una sola computadora (prueba local)
Abre una terminal en la carpeta del proyecto:

**Terminal 1 - servidor**
```bash
python codigo/servidor.py
```

**Terminal 2 - cliente**
```bash
python codigo/cliente.py --server 127.0.0.1 --id PC-ANGEL
```

Abre en el navegador: `http://127.0.0.1:8000`

Puedes abrir más terminales y ejecutar clientes con identificadores diferentes:
```bash
python codigo/cliente.py --server 127.0.0.1 --id LAPTOP-01
```

## 4. Prueba en equipos de la misma red
1. Ejecuta el servidor en la computadora que actuará como servidor.
2. Consulta su IPv4 con `ipconfig` (Windows) o `ip addr` (Linux).
3. En el cliente usa esa IPv4 en `--server`, por ejemplo:
```bash
python codigo/cliente.py --server 192.168.10.10 --id PC-CLIENTE-01
```
4. En el navegador del cliente abre `http://192.168.10.10:8000`.

## 5. Puertos
- TCP 5000: registro confiable del estado.
- UDP 5001: latidos/avisos rápidos.
- TCP 8000: panel HTTP.

## 6. Importante para la entrega
La versión incluida es una base funcional de desarrollo, no evidencia de que ya se haya probado en tu red. Ejecuta las pruebas, toma capturas reales, completa el reporte con los resultados obtenidos y agrega tu repositorio GitHub. No inventes resultados ni capturas.
