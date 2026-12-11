# Diseño de red propuesto

## Objetivo
Monitorear dispositivos conectados mediante una arquitectura cliente-servidor. El servidor recibe registros confiables por TCP, avisos rápidos por UDP y ofrece una interfaz HTTP para consultar los dispositivos registrados.

## Topología lógica
```text
 Subred A: 192.168.10.0/24                 Subred B: 192.168.20.0/24
 ┌─────────────────────────┐               ┌─────────────────────────┐
 │ Servidor de monitoreo   │               │ PC Cliente 1            │
 │ 192.168.10.10           │── Router/L3 ──│ 192.168.20.10           │
 │ TCP 5000 / UDP 5001     │               │                         │
 │ HTTP 8000               │               │ PC Cliente 2            │
 └─────────────────────────┘               │ 192.168.20.11           │
                                           └─────────────────────────┘
```

## Plan IPv4
| Elemento | Dirección IPv4 | Máscara | Puerta de enlace |
|---|---|---|---|
| Red A | 192.168.10.0 | 255.255.255.0 (/24) | — |
| Servidor | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 |
| Router, interfaz A | 192.168.10.1 | 255.255.255.0 | — |
| Red B | 192.168.20.0 | 255.255.255.0 (/24) | — |
| Router, interfaz B | 192.168.20.1 | 255.255.255.0 | — |
| Cliente 1 | 192.168.20.10 | 255.255.255.0 | 192.168.20.1 |
| Cliente 2 | 192.168.20.11 | 255.255.255.0 | 192.168.20.1 |

Estas direcciones son un diseño propuesto, no una descripción de tu red doméstica. Para una simulación en Packet Tracer, configura las dos interfaces del router y verifica el enrutamiento. Para una prueba local en una sola computadora usa 127.0.0.1; esa prueba valida el software, pero no demuestra por sí sola dos subredes.

## Justificación de protocolos
- **TCP (puerto 5000):** se utiliza para el registro de estado porque se requiere entrega confiable y conexión orientada a flujo.
- **UDP (puerto 5001):** se utiliza para latidos periódicos porque se prioriza baja sobrecarga y rapidez. UDP no garantiza entrega ni orden; por eso los latidos son periódicos y la ausencia de uno no se debe interpretar como desconexión definitiva sin una regla de tiempo.
- **HTTP (puerto 8000):** permite consultar el panel desde un navegador y obtener los datos en `/api/devices`.

## Modelo OSI/TCP-IP
La aplicación y el formato JSON pertenecen a la capa de aplicación; TCP y UDP a transporte; IPv4 a Internet/red; Ethernet o Wi-Fi al acceso a red. En OSI se relaciona con aplicación, transporte, red, enlace y física.
