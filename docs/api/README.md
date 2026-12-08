# API y SDK

Servidor: uv run inti serve. OpenAPI: /openapi.json. Swagger: /docs. Solo lectura.

| Ruta | Resultado |
|---|---|
| GET /v1/sources | Fuentes, estado y última ejecución |
| GET /v1/datasets | Manifiestos del perfil actual |
| GET /v1/careers | Filas de oferta, búsqueda q y filtros province/modality/level/status |
| GET /v1/institutions | Nombres de institución y conteo de filas de oferta |
| GET /v1/territories | Provincia/cantón y filas de oferta |
| GET /v1/indicators | Métricas REESS disponibles |
| GET /v1/series | Observaciones nacionales, filtro indicator_id |
| GET /v1/methodologies | Manifiestos con unidad, método, alcance, evidencia y limitaciones |

Todas las listas usan items, total, limit y offset; limit entre 1 y 100. Las rutas de detalle añaden el identificador. /v1/careers/facets ofrece valores originales de los filtros.

GET /v1/datasets/{id}/download/{csv|json|parquet} comprueba integridad y devuelve X-Checksum-SHA256 y X-Data-License. La metadata adjunta contiene el diccionario. Los errores de integridad devuelven 503. Una fuente sin dataset en el perfil actual devuelve lista vacía; un detalle inexistente, 404.

## SDK local

La distribución inti-ec exporta IntiClient desde inti_sdk. No está publicada en PyPI. Consultas, descarga verificada por hash, exportación exclusiva a un archivo nuevo y DataFrames Polars están implementados.

Para Pandas: instalar el extra pandas (uv sync --all-packages --all-groups --extra pandas), y usar to_pandas. Para consulta analítica local, query_parquet recibe un archivo Parquet y una selección de columnas; DuckDB opera en memoria, con acceso externo deshabilitado.

El SDK conserva las advertencias en datasets(). Los filtros no permiten SQL remoto, nombres arbitrarios de tabla ni granularidades inexistentes.
