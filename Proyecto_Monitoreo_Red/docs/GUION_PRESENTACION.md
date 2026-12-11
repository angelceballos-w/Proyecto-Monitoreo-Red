# Guion sugerido para la presentación

1. **Portada:** nombre del proyecto, materia e integrante.
2. **Problema:** por qué conviene conocer el estado de los equipos de una red.
3. **Objetivo:** recibir y consultar información de dispositivos.
4. **Arquitectura:** clientes, servidor y navegador.
5. **Topología:** dos subredes y dispositivo de capa 3.
6. **Direccionamiento:** explicar red, máscara, gateway y direcciones asignadas.
7. **TCP:** por qué el registro de estado usa una conexión confiable.
8. **UDP:** por qué los latidos usan datagramas y qué limitaciones tienen.
9. **JSON:** mostrar un ejemplo de mensaje.
10. **HTTP:** explicar el panel y el endpoint `/api/devices`.
11. **Demostración:** iniciar servidor y dos clientes.
12. **Monitoreo:** mostrar `netstat` y puertos.
13. **Firewall:** explicar prueba con puerto permitido y bloqueado.
14. **Resultados:** mostrar solo resultados y capturas obtenidas realmente.
15. **Conclusión:** aprendizajes, dificultades y mejoras.

## Preguntas que debes poder responder
- ¿Por qué TCP y UDP no hacen lo mismo?
- ¿Qué significa que UDP no garantice la entrega?
- ¿Qué información contiene el JSON?
- ¿Qué función cumple HTTP en el proyecto?
- ¿Qué es una dirección IPv4 y qué representa `/24`?
- ¿Qué hace la puerta de enlace?
- ¿Qué demuestra `netstat`?
- ¿Qué cambia cuando el firewall bloquea el puerto?
- ¿Por qué se necesitan dos subredes y cómo se comunican?

## Idea central para explicar
“Los clientes reportan su estado al servidor. TCP se usa para el registro porque necesitamos confirmar que el servidor recibió la información; UDP se usa para avisos periódicos porque son mensajes pequeños y rápidos. Después, HTTP permite consultar los dispositivos desde un navegador.”
