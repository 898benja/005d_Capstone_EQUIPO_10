# Plan de cierre QA y defensa — FIX&GO

**Corte:** 26-11-2026. **Base del código:** `0bf69c4`, con correcciones locales sin commit. Este plan no declara aprobadas pruebas pendientes ni garantiza una calificación.

## 1. Bloqueo técnico: RNF-15 y DEF-003

La búsqueda con 100 prestadores y 5 usuarios concurrentes cumplió en dos repeticiones (p95 920,79 y 902,00 ms). En una comparación posterior, 250/10 pasó de 2020,06 a 1353,38 ms al agregar un índice compuesto en SQLite temporal. 500/20 bajó de 4634,74 a 2909,62 ms, pero sigue excediendo 2500 ms. Hubo 500/500 HTTP 200 en las cuatro corridas. El índice y su migración están solo locales. Mantener DEF-003 abierto para 500/20; repetir tras publicación y ratificar los umbrales con el equipo.

## 2. Publicación y versión verificable

El equipo de desarrollo debe revisar el contenido de `12_CAMBIOS_LOCALES/` y publicar el código en una rama de trabajo y un pull request; el dossier QA se publica en la ubicación acordada de evidencias. Conservar el commit de la corrección, la URL del PR y el resultado de CI. Repetir QA-004/005/006 y RNF-07/15 sobre **ese commit**. Actualizar las fichas de defecto y el campo versión de las evidencias; ninguna captura con versión por confirmar debe presentarse como prueba inequívoca de la versión publicada.

## 3. Pruebas que requieren ejecución humana

| Prueba | Ejecución y evidencia necesaria | Cierre |
|---|---|---|
| QA-005 en Android | Con el build del commit publicado, intentar un PDF real menor de 3 MB y un falso `%PDF-1.4` con relleno y `%%EOF`. Capturar selección, respuesta y versión del build. Usar datos ficticios. | Mantener Parcial hasta observar ambos resultados. |
| Accesibilidad | En Android, activar TalkBack y recorrer registro, búsqueda, solicitud y confirmaciones. Guardar versión, dispositivo, lista de barreras y captura o video. | Registrar hallazgos; no inferir éxito desde la web. |
| Usabilidad con 5 personas | Preparar tareas iguales para los tres roles, consentimiento y datos ficticios. Registrar tiempo, éxito, errores y comentarios por participante sin datos personales. | Resumir hallazgos y correcciones; no inventar participantes. |
| iOS | Probar en dispositivo o simulador disponible y registrar versión, flujo, incidencias y capturas. | Pendiente hasta ejecutar. |

## 4. Defensa

Ensayar una demostración de cliente, prestador y administrador, con pagos solo en modo prueba. Preparar respuestas sobre: diferencia entre 40 registros manuales y 100 tests Django de apoyo; por qué RNF-15 falló; alcance local de RNF-16 con SQLite integrado; DEF-002 corregido localmente frente a corrección publicada; y resultados de seguridad pendientes (`npm audit` moderado y escaneo de secretos no ejecutado). Cronometrar el ensayo con la plantilla final del equipo.

**Regla de cierre:** agregar fecha, comando, commit, código de salida y archivo de evidencia a cada prueba técnica. Si falla, mantener estado Fallido o Parcial y actualizar defecto. El docente asigna la nota de acuerdo con la rúbrica y la defensa.
