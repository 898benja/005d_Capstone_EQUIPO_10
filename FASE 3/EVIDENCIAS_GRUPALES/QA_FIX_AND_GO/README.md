# QA de FIX&GO — actualización local del 3 de diciembre de 2026

Este paquete reúne el plan, la matriz, la trazabilidad, 16 requisitos no funcionales, 7 defectos y sus evidencias. La matriz conserva **40 registros**: **37 aprobados**, **2 parciales** y **1 de apoyo automatizado**. Entre los **39 escenarios de aceptación**, la aprobación documentada es **37/39 = 94,9 %**; los dos parciales no se cuentan como aprobados. Las 100 pruebas Django y 28 pruebas del cliente son apoyo técnico y no aumentan el denominador manual.

## Lectura sugerida

1. [Dossier QA](00_GESTION_QA/Dossier_Gestion_QA_FIX_AND_GO.pdf): estrategia, entorno, procedimiento, riesgos y resultados.
2. [Informe ejecutivo](03_INFORME/Informe_QA_40_Casos.pdf): resumen para la defensa.
3. [Matriz](01_MATRIZ/Casos_QA_40_Casos.xlsx) y [trazabilidad](00_GESTION_QA/Trazabilidad_40_Casos.csv): casos, estados y evidencia.
4. [RNF](07_REQUISITOS_NO_FUNCIONALES/Validacion_No_Funcional.xlsx) y [defectos](08_DEFECTOS/Registro_Defectos.xlsx).
5. [Verificador del paquete](00_GESTION_QA/verificar_paquete.py): comprueba recuentos, trazabilidad, rutas de evidencia y SHA-256; su ejecución consta en `11_EVIDENCIAS/verificacion_paquete_20261203.log`.
6. [Resumen para la defensa](03_INFORME/Resumen_Para_Defensa_QA.md): explicación breve de resultados y pendientes.

## Comprobaciones de esta actualización

- En la copia local basada en `0bf69c4` con cambios sin commit pasaron 100/100 tests Django, 28/28 tests del cliente, TypeScript y Expo Doctor 20/20. `npm audit --json` informó 0 vulnerabilidades. Cada comando nuevo tiene fecha, commit base y código de salida en `11_EVIDENCIAS/`.
- QA-038 quedó aprobado **solo para arranque local**: Docker mostró backend saludable, API y base de datos `ok`, web HTTP 200.
- DEF-003: la corrida histórica WSGI local de 500 prestadores/20 concurrentes falló el umbral propuesto (p95 2909,62 ms). En Docker QA aislado con Gunicorn 4 workers se obtuvieron p95 408,54 y 442,15 ms el 02-12 y 2163,99 ms el 03-12, 500/500 HTTP 200 por corrida. La variación entre corridas es alta y requiere análisis. Son entornos distintos; no se atribuye la diferencia a una sola causa. Falta repetir en versión publicada y acordar el umbral.
- DEF-005: el lockfile local actualizado dio 0 avisos npm; se conserva pendiente la revisión en CI y de la compatibilidad del override `minimatch 11.0.10`.
- QA-005 quedó aprobado para la web local corregida el 04-12-2026: cuatro archivos inválidos o fuera de límite rechazados y PDF válido ficticio aceptado, con hash idéntico en el CV guardado. DEF-002 quedó corregido y reprobado localmente; la rama y CI ya están publicados, pero falta integrar a main y repetir en Android. QA-032 sigue parcial y vinculado a **DEF-006**: las capturas Android de fuente ampliada muestran palabras partidas en la navegación y cabecera superpuesta; se ajustó localmente la distribución y pasaron TypeScript y 28 tests, pero falta repetir visualmente en Android. TalkBack queda pendiente y requiere ejecución humana con un lector de pantalla. QA-040 sigue parcial: la auditoría del contenedor actual detectó DEF-007 (avisos locales fallaban por permisos); la corrección del commit `7a9a50f` pasó un envío ficticio en Docker local. Los 24 Traceback históricos carecen de log bruto para clasificación individual y `check --deploy` mostró cinco advertencias de desarrollo.

**Estado de publicación:** el software tiene commits `360261e` (backend), `9e3e31f` (Expo/CI) y `7a9a50f` (correo Docker, estáticos y URL web) publicados en la rama de revisión `qa/cierre-7`; no están integrados a `main`. El dossier se prepara en `codex/fase3-qa-evidencias`. GitHub Actions pasó para `7a9a50f`: workflows Checks y QA, jobs backend/mobile correctos; evidencia en `11_EVIDENCIAS/CI_qa_cierre_7_20261204.log`. Los pagos de prueba usaron datos ficticios.
