# Revisión de brechas de la rúbrica de Fase 3 — FIX&GO

**Fuente:** `PLANILLA DE EVALUACIÓN FASE 3 - PRESENTACION FINAL.xlsx`, hoja `RUBRICA`, filas 4 a 10. **Revisión:** 04-12-2026. **Base Git:** rama `qa/cierre-7`, commit `7a9a50f`; integración a `main` pendiente. Esta revisión documental no asigna una nota ni sustituye la evaluación oral.

| Indicador | Peso | Evidencia local actual | Falta para aspirar al nivel máximo |
|---|---:|---|---|
| 1. Relevancia, objetivos, metodología y desarrollo | 15 % | README, Product Vision, backlogs, DoD, retrospectivas y manual técnico existen. El README local enlaza metodología y arquitectura. | Confirmar roles, sprints y retrospectivas con el equipo; presentar objetivos y decisiones técnicas en la defensa. |
| 2. Evidencias de cumplimiento de objetivos | 25 % | Dossier QA, 40 registros, evidencias, 100 tests Django, 28 pruebas Node y typecheck móvil; RNF-07 cumple localmente. DEF-003 tuvo reprueba Docker QA local aprobada. | Acordar el criterio RNF-15 y repetir en versión publicada; repetir QA-032 y asociar cada objetivo a una demostración publicada. |
| 3. Respuestas a la comisión | 20 % | El dossier permite explicar alcance, defectos, resultados y límites. | Ensayar preguntas en vivo con todo el equipo; no puede acreditarse con archivos. |
| 4. Formato y tiempo | 5 % | Presentación y guion pertenecen al equipo. | Cronometrar ensayo y verificar plantilla final. |
| 5. Claridad y lenguaje técnico | 5 % | Terminología y datos de QA documentados. | Ensayar exposición oral; no puede acreditarse con archivos. |
| 6. Documentación, estructura y evidencias en Git | 20 % | README local completado, metodología y QA ordenados. | La rama de software `qa/cierre-7` ya está publicada con `7a9a50f`; abrir PR revisado; CI de la rama pasó en Checks y QA para `7a9a50f`; integrar cuando el equipo lo apruebe y publicar el dossier en la ubicación acordada. |
| 7. Dominio de la información | 10 % | Matriz, logs y criterios disponibles para estudio. | Reproducir un caso positivo, uno negativo y DEF-003; explicar la diferencia entre el fallo WSGI local y la reprueba Docker QA. |

## Comprobaciones adicionales del instructivo

- El anexo de metodología (pp. 14–16) pide artefactos ágiles y plan de pruebas por sprint. Los archivos locales existen, pero la aprobación colectiva y los sprints oficiales están por confirmar.
- El anexo de GitHub (pp. 17–18) exige repositorio público, activo y README con nombre, descripción, tecnologías, ejecución, integrantes, metodología y arquitectura. El README local contiene esos componentes después de esta revisión; falta comprobar la versión publicada y el acceso público.
- El *Abstract* en inglés está en `docs/ABSTRACT_EN_DRAFT.md` como borrador; requiere revisión del equipo y del documento final.
- Docker local permitió QA-056/057: recuperación en 12,579 s y 27,366 s, con integridad de SQLite/media; umbral de 120 s por ratificar. RNF-15: con índice experimental WSGI local, 250/10 pasó p95 1353,38 ms y 500/20 falló p95 2909,62 ms. La reprueba Docker QA aislada con Gunicorn 4 workers dio p95 408,54 y 442,15 ms el 02-12 y 2163,99 ms el 03-12 en 500/20, 500/500 HTTP 200 cada vez. La variación es alta; no se calcula una mejora causal entre entornos diferentes. El 03-12, la suite Node pasó 28/28, TypeScript y Expo Doctor 20/20 terminaron con salida 0. pip-audit había informado cero avisos en DRF 3.18.2 dentro de las seis dependencias reportadas. npm audit informó cero avisos en el lockfile local actualizado; la rama pasó CI en `7a9a50f`, pero falta revisar el override de minimatch y el alcance de sus jobs. gitleaks no se ejecutó.

## Regla de cierre

Un documento preparado localmente no cuenta como evidencia en Git hasta que se publique y se verifique su enlace. Un resultado de prueba solo corresponde a la versión, entorno y alcance anotados en su evidencia.
