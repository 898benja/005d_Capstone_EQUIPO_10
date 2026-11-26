# Revisión de brechas de la rúbrica de Fase 3 — FIX&GO

**Fuente:** `PLANILLA DE EVALUACIÓN FASE 3 - PRESENTACION FINAL.xlsx`, hoja `RUBRICA`, filas 4 a 10. **Revisión:** 26-11-2026. **Base Git:** `0bf69c4` con cambios locales sin commit. Esta revisión documental no asigna una nota ni sustituye la evaluación oral.

| Indicador | Peso | Evidencia local actual | Falta para aspirar al nivel máximo |
|---|---:|---|---|
| 1. Relevancia, objetivos, metodología y desarrollo | 15 % | README, Product Vision, backlogs, DoD, retrospectivas y manual técnico existen. El README local enlaza metodología y arquitectura. | Confirmar roles, sprints y retrospectivas con el equipo; presentar objetivos y decisiones técnicas en la defensa. |
| 2. Evidencias de cumplimiento de objetivos | 25 % | Dossier QA, 40 registros, evidencias, 100 tests Django, 28 pruebas Node y typecheck móvil; RNF-07 cumple localmente. | Resolver o justificar RNF-15 fallido, repetir en versión publicada y dispositivo, asociar cada objetivo a una demostración y evidencia publicada. |
| 3. Respuestas a la comisión | 20 % | El dossier permite explicar alcance, defectos, resultados y límites. | Ensayar preguntas en vivo con todo el equipo; no puede acreditarse con archivos. |
| 4. Formato y tiempo | 5 % | Presentación y guion pertenecen al equipo. | Cronometrar ensayo y verificar plantilla final. |
| 5. Claridad y lenguaje técnico | 5 % | Terminología y datos de QA documentados. | Ensayar exposición oral; no puede acreditarse con archivos. |
| 6. Documentación, estructura y evidencias en Git | 20 % | README local completado, metodología y QA ordenados. | Crear commit/PR revisado, publicar en la ubicación acordada, verificar enlaces y actividad del repositorio. Ninguna acción de escritura Git se ejecutó aquí. |
| 7. Dominio de la información | 10 % | Matriz, logs y criterios disponibles para estudio. | Reproducir un caso positivo, uno negativo y DEF-003; responder por qué RNF-15 permanece abierto. |

## Comprobaciones adicionales del instructivo

- El anexo de metodología (pp. 14–16) pide artefactos ágiles y plan de pruebas por sprint. Los archivos locales existen, pero la aprobación colectiva y los sprints oficiales están por confirmar.
- El anexo de GitHub (pp. 17–18) exige repositorio público, activo y README con nombre, descripción, tecnologías, ejecución, integrantes, metodología y arquitectura. El README local contiene esos componentes después de esta revisión; falta comprobar la versión publicada y el acceso público.
- El *Abstract* en inglés está en `docs/ABSTRACT_EN_DRAFT.md` como borrador; requiere revisión del equipo y del documento final.
- Docker local permitió QA-056/057: recuperación en 12,579 s y 27,366 s, con integridad de SQLite/media; umbral de 120 s por ratificar. RNF-15: con índice experimental local, 250/10 pasó p95 1353,38 ms y 500/20 falló p95 2909,62 ms; migración local sin publicar. Tras npm ci, la suite Node pasó 28/28 y el typecheck terminó con salida 0. pip-audit detectó cinco avisos en DRF 3.16.1 y cero en 3.18.2 dentro de las seis dependencias reportadas. npm audit halló tres avisos moderados que siguen abiertos; gitleaks no se ejecutó.

## Regla de cierre

Un documento preparado localmente no cuenta como evidencia en Git hasta que se publique y se verifique su enlace. Un resultado de prueba solo corresponde a la versión, entorno y alcance anotados en su evidencia.
