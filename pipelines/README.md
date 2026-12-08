# Pipelines

El pipeline seguirá `raw -> staging -> silver -> gold`. Cada etapa debe ser idempotente, conservar valores originales, registrar errores y producir un reporte reproducible.
