# FIX&GO — auditoría técnica QA del 19 de noviembre de 2026

Versión local: `0bf69c4`. Backend Docker saludable. Pruebas de Django ejecutadas con base temporal, sin modificar cuentas de demostración.

| Caso | Resultado observado | Límite |
|---|---|---|
| QA-030 | `StrictInput(data={'cvv':'123'}).is_valid()` devolvió `False` y error «Hay campos no permitidos en la petición». Las pruebas de PAN/card_number también aprobaron. El endpoint de billetera valida antes de `get_or_create`, por lo que el CVV rechazado no se guarda. | Se revisó el contrato de API local; no representa certificación de PCI. |
| QA-039 | La prueba `test_create_checks_coverage` aceptó una comuna atendida y rechazó la misma solicitud tras retirar la comuna del perfil. Dos pruebas geográficas rechazaron entradas inválidas y coordenadas fuera de rango. Todas aprobaron. | No acredita una geocerca exacta más allá de las reglas implementadas. |
| QA-028 | La configuración efectiva es `django.core.mail.backends.filebased.EmailBackend`. Los mensajes se escriben a archivos locales; este contenedor no envía avisos a un buzón externo. | La recepción externa queda bloqueada hasta configurar un entorno SMTP de prueba. No se enviaron correos durante esta auditoría. |
| QA-040 | Se examinaron las últimas 500 líneas del backend sin imprimir su contenido: 0 patrones de tokens de pago sin redactar, 0 asignaciones de contraseña y 0 trazas `Traceback`. El filtro `PaymentTokenFilter` redacta parámetros de token. | Muestra limitada a 500 líneas; no prueba todo el historial ni todos los tipos de secreto. |
| QA-033 | El registro previo `performance_smoke.json` mide 20 solicitudes secuenciales a `/api/v1/health/`, p95 67,17 ms y 0 errores. | **No es una prueba de latencia de búsqueda** ni de concurrencia. La medición específica del RNF permanece pendiente. |
