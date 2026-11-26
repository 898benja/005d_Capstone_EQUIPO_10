# FIX&GO — revisión QA del video del recorrido MVP

Fecha de revisión: 18-11-2026. Evidencia: `2026-11-17 23-14-05 (online-video-cutter.com).mp4`, 5 min 47 s, 1280 × 720. SHA-256: `F5306C477FB5A0D695EC3342FABD4CCA7B2F4BB9A14E72F776D498D51B21A18F`. Archivo original conservado en `<USER_HOME>\Downloads`; este informe no incluye el video ni credenciales.

El video muestra una demostración continua de la versión web local. Los tiempos son aproximados, obtenidos de fotogramas cada 10 s. Una pantalla final permite acreditar el resultado visible, pero no todos los criterios negativos o de seguridad del caso completo.

| Tiempo aprox. | Evidencia observada | Casos relacionados | Resultado de esta evidencia |
|---|---|---|---|
| 00:00–01:20 | Registro/postulación de prestador, estado «Postulación recibida» y revisión en Django Admin; después aparece el prestador en Explorar. | QA-004, QA-006, QA-027 | Flujo positivo visible. Falta comprobar privacidad del CV, estado anterior a aprobación y todos los criterios de cada caso. |
| 01:20–02:00 | Prestador edita perfil; cliente elige prestador, describe trabajo, indica ubicación y agrega fotos. | QA-008, QA-009, QA-027, QA-039 | Flujo positivo visible. Faltan variantes de filtros, cobertura y ubicación inválida. |
| 02:00–02:30 | Solicitud #3 pasa de espera a propuesta del prestador; cotización visible por $25.000 CLP. | QA-009, QA-011 | Solicitud y propuesta visibles. Falta verificar rechazo, retiro e importe inválido. |
| 02:30–03:00 | Aparece material adicional y total de $27.500 CLP; cliente acepta y abre Webpay de prueba. | QA-011, QA-013, QA-014 | Total y avance visibles. La grabación no demuestra por sí sola cálculo del servidor ni variantes de materiales. |
| 03:00–03:30 | Transacción aprobada en simulador y comprobante de demostración; la app muestra «Pago confirmado». | QA-014 | Pago de prueba positivo visible. No acredita transacción bancaria real, rechazo ni idempotencia. |
| 03:30–04:20 | Intercambio de mensajes en chat y vista de fotos/estado del trabajo. | QA-017, QA-019 | Flujo positivo visible. Faltan controles de acceso y precondiciones antes de pagar. |
| 04:20–05:40 | Fotos del trabajo, confirmación de finalización por cliente, valoración 5/5 y panel del prestador con un trabajo terminado. | QA-019, QA-021, QA-022, QA-027 | Cierre positivo visible. Faltan pruebas de ausencia de evidencia, duplicados y restricciones de valoración. |

**Decisión QA:** anexar esta revisión como evidencia de demostración del flujo principal. Los casos relacionados quedan con **evidencia parcial**, salvo que se comprueben todos sus resultados esperados y variantes en el libro `Casos_Prueba_Detallados.xlsx`. El estado global de los casos no se cambia automáticamente a «Aprobado». El pago es simulado. No se observó recorrido Android físico en este archivo.

**Siguientes pruebas prioritarias:** QA-003 (sesión y cierre), QA-005 (PDF inválido/límite), QA-010 (dirección antes del pago), QA-018 (chat/inicio antes del pago), QA-024 (acceso cruzado), QA-015 y QA-016 (rechazo/reintento/idempotencia del pago), QA-020 (fotos inválidas) y QA-022 (calificación duplicada). Guardar evidencia específica de cada variante.
