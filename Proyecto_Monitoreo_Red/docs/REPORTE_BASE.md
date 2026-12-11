# REPORTE TÉCNICO — BORRADOR

**Instituto Tecnológico de Sonora**  
**Materia:** Redes  
**Proyecto:** Sistema de Monitoreo de Dispositivos de Red mediante Arquitectura Cliente-Servidor  
**Integrante:** Ángel Antonio Ceballos Gómez  
**Docente:** [Completar]  
**Fecha:** [Completar]

> Completa los campos entre corchetes y sustituye esta nota por resultados reales. No entregues este borrador sin ejecutar y documentar las pruebas.

## 1. Introducción y problema
En una red pequeña puede ser difícil conocer rápidamente qué dispositivos están reportando actividad. El proyecto propone una aplicación cliente-servidor que recibe información de equipos y permite consultar los registros desde un navegador.

## 2. Descripción de la solución
La solución utiliza un servidor Python que escucha en tres servicios: TCP para registrar el estado del dispositivo, UDP para recibir latidos y HTTP para presentar un panel. Cada cliente envía un identificador y datos serializados en JSON.

## 3. Diseño de red
[Insertar diagrama físico y lógico.]  
[Insertar tabla de direccionamiento IPv4.]  
La propuesta contempla dos subredes /24 conectadas mediante un dispositivo de capa 3. La conectividad entre subredes debe comprobarse con pruebas reales o en simulador.

## 4. Desarrollo de las aplicaciones
El servidor utiliza sockets TCP y UDP. TCP establece una conexión antes de intercambiar datos y permite confirmar la recepción mediante una respuesta JSON. UDP envía datagramas sin establecer conexión y no garantiza entrega ni orden. JSON se utiliza para serializar los mensajes.

## 5. Protocolo de aplicación
Se integra HTTP mediante un servidor web incluido en Python. La ruta `/` muestra el panel y `/api/devices` devuelve los dispositivos registrados en formato JSON.

## 6. Seguridad y monitoreo
[Documentar las reglas aplicadas al firewall.]  
[Insertar capturas de los comandos de monitoreo antes y después de permitir/bloquear los puertos.]  
Puertos utilizados: TCP 5000, UDP 5001 y TCP 8000. Solo deben abrirse en el perfil y alcance de red necesarios para la práctica.

## 7. Pruebas de funcionamiento
| Prueba | Procedimiento | Resultado real |
|---|---|---|
| Servidor TCP | Iniciar servidor y cliente; revisar respuesta JSON | [Completar] |
| Latido UDP | Observar consola del servidor al recibir datagrama | [Completar] |
| Panel HTTP | Abrir `http://127.0.0.1:8000` | [Completar] |
| API HTTP | Abrir `/api/devices` | [Completar] |
| Firewall | Bloquear temporalmente un puerto y repetir prueba | [Completar] |
| Red | Probar conectividad entre subredes | [Completar] |

## 8. Conclusión personal
[Redactar con tus resultados: qué aprendiste de TCP, UDP, HTTP, direccionamiento, seguridad; qué dificultades tuviste y qué mejorarías.]

## 9. Referencias
- Python Software Foundation. (s. f.). *Python 3 Documentation*. https://docs.python.org/3/
- [Agregar fuentes consultadas en formato APA.]
- Repositorio del proyecto: [Agregar enlace GitHub]
