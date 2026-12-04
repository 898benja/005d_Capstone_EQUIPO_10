# Plan de cierre QA y defensa — FIX&GO

**Corte:** 04-12-2026. **Base del código:** rama de revisión `qa/cierre-7`, commits `360261e`, `9e3e31f` y `7a9a50f`; aún sin integrar a `main`. Este plan no declara aprobadas pruebas pendientes ni garantiza una calificación.

## 1. RNF-15 y DEF-003: reprueba Docker local

La búsqueda con 100 prestadores y 5 usuarios concurrentes cumplió en dos repeticiones WSGI locales (p95 920,79 y 902,00 ms). En la escala 500/20, WSGI local con índice registró p95 2909,62 ms, sobre el umbral propuesto de 2500 ms. La reprueba en Docker QA aislado con Gunicorn 4 workers dio p95 408,54 y 442,15 ms el 02-12 y 2163,99 ms el 03-12, 500/500 HTTP 200 en cada corrida. La variación elevada requiere investigarse. Los entornos no son comparables para atribuir la mejora a una sola causa. DEF-003 queda mitigado en Docker local; falta repetir en la versión publicada y ratificar umbral y entorno con el equipo.

## 2. Publicación y versión verificable

El equipo de desarrollo debe revisar la rama publicada `qa/cierre-7` (commits `360261e`, `9e3e31f`, `7a9a50f`), abrir un pull request y acordar su integración; el dossier QA se publica en la ubicación acordada de evidencias. Conservar el commit de la corrección, la URL del PR y el resultado de CI. Repetir QA-004/005/006 y RNF-07/15 sobre **ese commit**. Actualizar las fichas de defecto y el campo versión de las evidencias; ninguna captura con versión por confirmar debe presentarse como prueba inequívoca de la versión publicada.

## 3. Pruebas que requieren ejecución humana

| Prueba | Ejecución y evidencia necesaria | Cierre |
|---|---|---|
| QA-005 en versión publicada | La reprueba web local del 04-12 aprobó las cinco variantes y la integridad del CV. Publicar backend/cliente, ejecutar CI y repetir PDF real y falso en Android con el build publicado. | Aprobado solo para web local; Android y publicación pendientes. |
| Accesibilidad / DEF-006 | Las capturas con fuente ampliada muestran palabras partidas y cabecera superpuesta. Se ajustó localmente la distribución; repetir visualmente en Android con fuente ampliada. TalkBack requiere una persona y dispositivo disponibles: activar lector, recorrer registro, búsqueda, solicitud y confirmaciones, y registrar barreras. | Registrar reprueba y barreras; no inferir éxito desde TypeScript o capturas anteriores. |
| Usabilidad con 5 personas | Preparar tareas iguales para los tres roles, consentimiento y datos ficticios. Registrar tiempo, éxito, errores y comentarios por participante sin datos personales. | Resumir hallazgos y correcciones; no inventar participantes. |
| iOS | Probar en dispositivo o simulador disponible y registrar versión, flujo, incidencias y capturas. | Pendiente hasta ejecutar. |

## 4. Defensa

Ensayar una demostración de cliente, prestador y administrador, con pagos solo en modo prueba. Preparar respuestas sobre: diferencia entre 40 registros y 100 tests Django de apoyo; por qué RNF-15 falló en WSGI y pasó en Docker QA; alcance local de RNF-16 con SQLite integrado; DEF-002 corregido localmente frente a corrección publicada; `npm audit` con cero avisos en el lockfile local, el override de minimatch y el escaneo de secretos aún no acreditado en CI. Cronometrar el ensayo con la plantilla final del equipo.

**Regla de cierre:** agregar fecha, comando, commit, código de salida y archivo de evidencia a cada prueba técnica. Si falla, mantener estado Fallido o Parcial y actualizar defecto. El docente asigna la nota de acuerdo con la rúbrica y la defensa.
