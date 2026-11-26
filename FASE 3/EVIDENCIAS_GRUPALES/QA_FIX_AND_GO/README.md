# QA de FIX&GO — corte del 26 de noviembre de 2026

Este dossier reúne el trabajo de aseguramiento de calidad del MVP. La [matriz](01_MATRIZ/Casos_QA_40_Casos.xlsx) contiene 40 registros: 35 aprobados, 4 parciales y 1 registro de apoyo automatizado. Los 100 tests Django y 28 tests del cliente son pruebas de apoyo; no se suman como casos manuales.

## Dónde empezar

1. [Dossier de gestión QA](00_GESTION_QA/Dossier_Gestion_QA_FIX_AND_GO.pdf): plan, alcance, riesgos, estrategia y resultados.
2. [Informe ejecutivo](03_INFORME/Informe_QA_40_Casos.pdf): resumen para la presentación.
3. [Matriz de casos](01_MATRIZ/Casos_QA_40_Casos.xlsx) y [trazabilidad](00_GESTION_QA/Trazabilidad_40_Casos.csv): estado y evidencia de cada registro.
4. [Validación de requisitos no funcionales](07_REQUISITOS_NO_FUNCIONALES/Validacion_No_Funcional.xlsx) y [registro de defectos](08_DEFECTOS/Registro_Defectos.xlsx).
5. [Evidencias](11_EVIDENCIAS/): capturas, resultados de comandos y mediciones. Los logs publicados sustituyen rutas personales por `<USER_HOME>`.

## Estado técnico que debe explicarse

- La búsqueda con 100 prestadores y 5 usuarios concurrentes cumplió el p95 local en dos ejecuciones posteriores a la optimización.
- En una comparación local con SQLite aislada, el índice compuesto redujo el p95 de 250/10 de 2.020 a 1.353 ms. En 500/20 bajó de 4.635 a 2.910 ms, pero **sigue sobre el límite propuesto de 2.500 ms**. DEF-003 permanece abierto.
- La suite Django pasó 100/100 tests después de la migración local. La corrección del PDF y la migración del índice todavía requieren revisión y publicación en el [repositorio de desarrollo](https://github.com/898benja/fix-and-go). Los resultados de esas correcciones no se atribuyen a la versión publicada.
- La recuperación de API y web en Docker local se verificó con datos ficticios. El umbral de 120 segundos de RNF-16 está pendiente de ratificación por el equipo.

El [plan de cierre](00_GESTION_QA/Plan_Cierre_Para_Nivel_Maximo.md) enumera lo que falta probar en la versión publicada, en dispositivos y con participantes. Los pagos de las pruebas fueron en modo de demostración.
