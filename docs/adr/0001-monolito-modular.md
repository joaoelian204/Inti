# ADR 0001: monolito modular inicial

## Decisión

Inti inicia como un monolito modular con paquetes separados para core, CLI, API y SDK. Los datos se procesan fuera de la interfaz y se publican mediante artefactos versionados.

## Motivo

El plan exige reproducibilidad, trazabilidad y bajo acoplamiento. Separar servicios demasiado pronto aumentaría operación y dificultaría verificar el flujo de datos.

## Consecuencia

FastAPI, Polars, DuckDB y el frontend permanecen fuera del core. La extracción, transformación y publicación deberán entrar como módulos con contratos explícitos.
