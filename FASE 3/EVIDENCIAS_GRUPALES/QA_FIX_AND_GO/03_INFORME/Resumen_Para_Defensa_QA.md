# Resumen QA para la defensa de FIX&GO

**Versión de esta revisión:** 3 de diciembre de 2026. El código tiene dos commits locales (`360261e` backend y `9e3e31f` Expo/CI) aún sin push. La evidencia histórica conserva sus versiones originales.

> «Planificamos 39 escenarios de aceptación para cliente, prestador y administrador y un registro separado de apoyo automatizado. De los 39, 36 están aprobados para el alcance documentado y 3 permanecen parciales. La suite técnica ejecutada en la copia local pasó 100 pruebas Django y 28 pruebas del cliente; también pasaron TypeScript y las 20 comprobaciones de Expo Doctor. Esas pruebas automatizadas no se suman a los casos manuales.»

> «En rendimiento, el caso 500 prestadores/20 concurrentes falló inicialmente en WSGI local con p95 de 2909,62 ms. En Docker QA aislado con Gunicorn obtuvimos tres corridas bajo el umbral propuesto de 2500 ms: 408,54, 442,15 y 2163,99 ms, todas con 500/500 respuestas HTTP 200. La variación es alta; falta repetir en la versión publicada y acordar el entorno objetivo. No comparo esos entornos como si fueran un experimento causal.»

> «El registro de prestador ya muestra una postulación recibida en Android y la validación estructural del PDF pasa en backend. Mantengo QA-005 parcial hasta comparar la huella SHA-256 del PDF original con la descarga administrativa y repetir los negativos en la interfaz. En accesibilidad, la fuente ampliada mostró palabras partidas y cabecera superpuesta: abrimos DEF-006, ajustamos la interfaz localmente y esperamos la reprueba Android y TalkBack. QA-040 sigue parcial por trazas históricas aún sin clasificar.»

**Si preguntan por seguridad:** `npm audit` informó cero vulnerabilidades con el lockfile local actualizado; el override de `minimatch` y la ejecución en CI siguen por confirmar. `check --deploy` mostró cinco advertencias propias de la configuración local; no se presenta como una validación de producción.

**Si preguntan por trazabilidad:** la matriz, el informe, los 16 RNF, los 6 defectos y el registro de evidencia se relacionan por ID y ruta. El verificador del paquete revisa 40 estados, rutas y hashes. La calificación final depende de la rúbrica y de la defensa, no de un porcentaje aislado.
