# Bitácora de trabajo

### Entrada 1 · Memoria del proyecto

- **Fecha** — 2026-11-28.
- **Instrucción literal de la consigna**
  > AGENTS.md revisado por ti: comandos, archivos protegidos, solo biblioteca estándar, mensajes exactos, céntimos enteros y no cambiar tests para que pasen. Sin descripción archivo por archivo.
- **Decisión del agente** — Redactar `AGENTS.md` con los comandos de verificación y las restricciones que deben regir cada cambio. Se incluyó el orden RED/GREEN para mantener la secuencia visible en Git.
- **Verificación del agente** — La plantilla registró 10 tests aprobados. El reporte marcó como pendientes los días de atraso y la multa de las devoluciones.

### Entrada 2 · Plan TDD

- **Instrucción literal de la consigna**
  > Obligatorio: implementar devolver y calcular_multa de prestamos.py con TDD, una función a la vez.
- **Plan del agente** — Probar primero la mutación y el retorno del préstamo correcto, el ID desconocido y la doble devolución. Para la multa, probar préstamo activo, devoluciones antes, en y después de la fecha límite y los días 19, 20 y 21 de atraso.
- **Revisión del agente** — Separar los días 19, 20 y 21 permite distinguir la última multa por debajo del tope, el tope exacto y la aplicación efectiva del tope. También hacen falta pruebas directas de `dias_de_atraso`: el código suma un día y los dos tests originales solo cubren devoluciones anticipadas. Se aislará ese error con su propio RED y fix para conservar la delegación de `calcular_multa`.

### Entrada 3 · RED y GREEN de devolver

- **Instrucción literal de la consigna**
  > El RED y el GREEN van en commits separados, y cada RED va antes de su GREEN.
- **Decisión del agente** — Probar que se actualiza y retorna el mismo registro y que los errores tienen el texto exacto. La doble devolución comprueba además que se conserva la primera fecha.
- **Verificación del agente** — RED con 3 fallos por `NotImplementedError` y 10 aprobados. GREEN con 13 aprobados. El reporte empezó a mostrar los días de atraso y dejó las multas pendientes.

### Entrada 4 · Error de la plantilla en dias_de_atraso

- **Instrucción literal de la consigna**
  > No asumas que el código provisto está libre de errores.
- **Hallazgo** — El reporte marcó un día de atraso al devolver el mismo día del vencimiento y dos días al devolver al día siguiente. Según el docstring, los resultados deben ser 0 y 1.
- **Decisión del agente** — Registrar dos pruebas directas y corregir el `+ 1` en `dias_de_atraso`, antes de usar esa función en la multa.
- **Verificación del agente** — RED con 2 fallos de aserción y 13 aprobados. Tras el fix, 15 aprobados y el reporte mostró 0, 0, 1 y 32 días de atraso para las devoluciones de ejemplo.

### Entrada 5 · RED y GREEN de calcular_multa

- **Instrucciones literales de la consigna**
  > Solo la biblioteca estándar de Python (pytest solo para los tests).
  >
  > El dinero se maneja en céntimos enteros.
- **Decisión del agente** — Obtener los valores esperados a partir de 50 céntimos por día y un máximo de 1000. Cubrir el préstamo activo, las devoluciones anticipadas y puntuales, uno y cinco días de atraso y los casos de 19, 20 y 21 días. La implementación llama a `dias_de_atraso` y aplica el tope sobre ese resultado.
- **Verificación del agente** — RED con 8 fallos por `NotImplementedError` y 15 aprobados. GREEN con 23 aprobados. El reporte calculó S/ 0.00 para la devolución puntual, S/ 0.50 para un día de atraso y S/ 10.00 cuando el atraso supera el tope.

### Entrada 6 · Renovación opcional

- **Instrucción literal de la consigna**
  > Opcional: renovar, si te queda tiempo.
- **Decisión del agente** — Probar las cuatro condiciones de error y la renovación tanto antes como en el día del vencimiento. Los siete días se añaden al vencimiento anterior. Se comparte la búsqueda del préstamo activo con `devolver` para mantener las mismas validaciones de ID y estado.
- **Verificación del agente** — RED con 6 fallos por `NotImplementedError` y 23 aprobados. GREEN con 29 aprobados. El reporte conservó los resultados de días y multas.

## Declaración de uso de IA

- **Modelo y proveedor** — GPT‑6, OpenAI, mediante Codex.
- **Qué hizo la IA** — Leyó la plantilla, redactó la memoria y la bitácora, preparó y revisó el plan, escribió los tests y las implementaciones, corrigió el cálculo de atraso, ejecutó las verificaciones y creó los commits.
- **Qué hizo el estudiante en esta sesión** — Proporcionó el repositorio y la consigna, indicó el alcance y los hitos del flujo TDD, pidió preparar la entrega y creó el repositorio público a partir de la plantilla. Las verificaciones descritas arriba fueron ejecutadas por el agente.
