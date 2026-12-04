# Lectura del workflow QA

El archivo `.github/workflows/qa.yml` está en la rama publicada `qa/cierre-7`; los workflows Checks y QA terminaron correctamente en `7a9a50f` (runs 47287893401 y 47287893350). Conservar enlaces y revisar futuros runs tras integrar a main. En Actions, abrir el run del commit publicado y comprobar los jobs `backend` y `mobile`. Descargar `qa-backend-logs` y `qa-mobile-logs`; revisar códigos de salida, fallos de tests y hallazgos de pip-audit/npm audit. Un job fallido bloquea el cierre. Conservar el enlace y commit del run en el seguimiento.
