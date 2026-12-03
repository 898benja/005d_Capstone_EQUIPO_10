# QA de FIX&GO — actualización local del 3 de diciembre de 2026

Este paquete reúne el plan, la matriz, la trazabilidad, 16 requisitos no funcionales, 6 defectos y sus evidencias. La matriz conserva **40 registros**: **36 aprobados**, **3 parciales** y **1 de apoyo automatizado**. Entre los **39 escenarios de aceptación**, la aprobación documentada es **36/39 = 92,3 %**; los tres parciales no se cuentan como aprobados. Las 100 pruebas Django y 28 pruebas del cliente son apoyo técnico y no aumentan el denominador manual.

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
- QA-005 sigue parcial. Una captura Android muestra «Postulación recibida» y el ejecutor informó que el PDF se seleccionó. La descarga del panel tiene SHA-256 registrado; falta el original para comparar y repetir los casos negativos en la misma versión. QA-032 sigue parcial y vinculado a **DEF-006**: las capturas Android de fuente ampliada muestran palabras partidas en la navegación y cabecera superpuesta; se ajustó localmente la distribución y pasaron TypeScript y 28 tests, pero falta repetir visualmente en Android y probar TalkBack. QA-040 sigue parcial: 23 tests dirigidos pasaron, pero 24 Traceback históricos no están clasificados y `check --deploy` mostró cinco advertencias de desarrollo.

**Estado de publicación:** el software tiene commits locales `360261e` (backend) y `9e3e31f` (Expo/CI) en la rama `qa/cierre-7`; el dossier se prepara localmente en `codex/fase3-qa-evidencias`. No se ha hecho push ni se acredita un run de GitHub Actions. Los pagos de prueba usaron datos ficticios.
