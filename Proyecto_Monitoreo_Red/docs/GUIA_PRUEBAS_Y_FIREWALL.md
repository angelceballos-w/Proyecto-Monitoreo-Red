# Guía de pruebas, firewall y monitoreo

## A. Prueba funcional inicial
1. Inicia el servidor: `python codigo/servidor.py`.
2. Inicia un cliente: `python codigo/cliente.py --server 127.0.0.1 --id PC-ANGEL`.
3. Abre `http://127.0.0.1:8000` y verifica que aparezca `PC-ANGEL`.
4. Abre `http://127.0.0.1:8000/api/devices` para ver la respuesta JSON.
5. Ejecuta un segundo cliente con otro ID y comprueba que aparezcan ambos.

## B. Monitoreo de puertos en Windows
En PowerShell:
```powershell
netstat -ano | findstr ":5000"
netstat -ano | findstr ":5001"
netstat -ano | findstr ":8000"
```
Para probar conectividad TCP desde otro equipo:
```powershell
Test-NetConnection DIRECCION_IP_SERVIDOR -Port 5000
Test-NetConnection DIRECCION_IP_SERVIDOR -Port 8000
```
UDP no se valida de forma equivalente con `Test-NetConnection`; confirma la recepción observando la consola del servidor o usando una herramienta de captura.

## C. Firewall de Windows (ejecutar PowerShell como administrador)
Crear reglas de entrada para la práctica:
```powershell
New-NetFirewallRule -DisplayName "Proyecto Redes TCP 5000" -Direction Inbound -Protocol TCP -LocalPort 5000 -Action Allow
New-NetFirewallRule -DisplayName "Proyecto Redes UDP 5001" -Direction Inbound -Protocol UDP -LocalPort 5001 -Action Allow
New-NetFirewallRule -DisplayName "Proyecto Redes HTTP 8000" -Direction Inbound -Protocol TCP -LocalPort 8000 -Action Allow
```
Para una prueba controlada, deshabilita temporalmente una regla concreta:
```powershell
Disable-NetFirewallRule -DisplayName "Proyecto Redes TCP 5000"
```
Repite la conexión y registra el resultado. Después vuelve a habilitarla:
```powershell
Enable-NetFirewallRule -DisplayName "Proyecto Redes TCP 5000"
```
Al terminar, elimina las reglas creadas si ya no las necesitas:
```powershell
Remove-NetFirewallRule -DisplayName "Proyecto Redes TCP 5000"
Remove-NetFirewallRule -DisplayName "Proyecto Redes UDP 5001"
Remove-NetFirewallRule -DisplayName "Proyecto Redes HTTP 8000"
```
No desactives todo el firewall. Limita las reglas al perfil y equipos de laboratorio cuando sea posible.

## D. Comandos Linux equivalentes (si se usa Ubuntu con UFW)
```bash
sudo ufw allow 5000/tcp
sudo ufw allow 5001/udp
sudo ufw allow 8000/tcp
sudo ufw status numbered
```
Para retirar reglas, usa `sudo ufw delete allow 5000/tcp` (y equivalente para los otros puertos).

## E. Evidencias que debes capturar
- Servidor iniciado mostrando TCP, UDP y HTTP escuchando.
- Cliente enviando datos y recibiendo confirmación TCP.
- Consola del servidor mostrando latidos UDP.
- Panel web con dos o más clientes.
- Endpoint `/api/devices` con JSON.
- `netstat` mostrando los puertos.
- Prueba antes y después de bloquear/permitir TCP 5000.
- Diagrama y configuración IPv4 de las dos subredes.
