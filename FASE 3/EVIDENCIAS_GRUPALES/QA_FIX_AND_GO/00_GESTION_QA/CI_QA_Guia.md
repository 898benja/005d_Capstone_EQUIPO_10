# Lectura del workflow QA

El archivo `.github/workflows/qa.yml` está creado localmente y aún no ejecutado en GitHub. En Actions, abrir el run del commit publicado y comprobar los jobs `backend` y `mobile`. Descargar `qa-backend-logs` y `qa-mobile-logs`; revisar códigos de salida, fallos de tests y hallazgos de pip-audit/npm audit. Un job fallido bloquea el cierre. Conservar el enlace y commit del run en el seguimiento.
