# Inti

Observatorio abierto de educación superior y mercado laboral del Ecuador.

Producto local funcional construido desde el [plan maestro v2](docs/plan-maestro/Plan_Maestro_Inti_actualizado_v2.txt). Permite buscar oferta académica oficial, filtrar territorio/modalidad/estado, consultar contexto laboral nacional, revisar procedencia y descargar datasets verificables. No recomienda carreras ni atribuye automáticamente ocupaciones o salarios a títulos.

## Ejecutar

Requisitos: Linux, Python 3.12+, uv y Node.js 20.19+.

```bash
cd /home/joaom/Documentos/ProyectoNose/Inti
uv sync --locked --all-packages --all-groups
npm ci --prefix apps/explorer
npm run build --prefix apps/explorer
uv run mkdocs build --strict
uv run inti pipeline run
uv run inti serve
```

Abrir **http://127.0.0.1:8010**. El comando sirve la aplicación compilada y la API en el mismo origen. React necesita este servidor; abrir `index.html` directamente con `file://` no ejecuta el producto.

- API interactiva: http://127.0.0.1:8010/docs
- Documentación: http://127.0.0.1:8010/documentation/
- Salud y perfil: http://127.0.0.1:8010/health

La primera ejecución descarga los originales desde SENESCYT e INEC y requiere internet. Las ejecuciones posteriores pueden reconstruir desde RAW con `uv run inti pipeline run --offline`. Si todavía no hay datos, la interfaz muestra un estado vacío.

## Implementado y ejecutado

- Workspace Python instalable: core independiente, pipeline, CLI, FastAPI y SDK `inti-ec`.
- Descubrimiento CKAN de oferta SENESCYT; descarga de XLSX, diccionario y perfil PDF.
- Parser de diez columnas reales, nombres originales, fila de origen y fecha de corte extraída.
- Extractor del resumen nacional REESS publicado en HTML por INEC.
- RAW por SHA-256, recibos de descarga, STAGING, SILVER, GOLD inmutable, diccionario y manifiesto.
- Validaciones de integridad, esquema, dominio, nulos, duplicados, tipos y cambios importantes de volumen.
- JSON, CSV y Parquet; descarga verificada por hash. Nunca se rellena un faltante con cero.
- Búsqueda sin distinguir tildes, filtros reales, paginación, ficha de oferta, series y fuentes.
- API de solo lectura con límites de consulta, perfiles local/público y errores de integridad.
- SDK con consulta, exportación, Polars, Pandas opcional y lectura local Parquet con DuckDB.
- Reportes de ejecución y actualización automática de esta sección del README.
- Pruebas unitarias/integración, pruebas Chromium, lint, tipos del core/CLI, documentación y CI.

## Cobertura del pipeline

Esta tabla no muestra los valores observados: indica si cada fuente registrada ya tiene conector, ejecución registrada y release disponible. Las fuentes en `pendiente` están identificadas en el registro, pero todavía no se integran al pipeline.

El bloque se genera desde los manifiestos y reportes locales mediante `uv run inti report`. No representa disponibilidad en una instalación nueva: en un clon limpio hay que ejecutar el pipeline para crear los releases.

<!-- inti-status:start -->
| Fuente | Estado de ejecución | Filas | Corte |
|---|---|---:|---|
| senescyt_matricula_uep | pendiente | — | — |
| senescyt_oferta_ies | validated_local | 20045 | 2025-02-05 |
| ces_oferta_vigente | pendiente | — | — |
| inec_enemdu | pendiente | — | — |
| inec_reess | published | 12 | 2026-03, 2026-04, 2026-05 |
| inec_reem | pendiente | — | — |
| mdt_salarios_sectoriales | pendiente | — | — |
| caces_acreditacion | pendiente | — | — |
| epn_rendicion_2023 | pendiente | — | — |
<!-- inti-status:end -->

`validated_local` significa validación técnica para consulta local no comercial. `published` significa dataset disponible en GOLD para el perfil público; **no significa desplegado en internet**. Las fuentes restantes conservan estado pendiente hasta integrar y validar sus recursos.

## Datos verificados

Este bloque también se genera desde los releases locales. Muestra cifras descriptivas de la oferta y del contexto laboral; no es un ranking de carreras, instituciones ni una recomendación.

<!-- inti-summary:start -->
### Oferta académica

- Corte: 2025-02-05
- Filas: 20.045
- Instituciones: 293
- Denominaciones de carrera distintas: 5.715
- Provincias: 24 · Cantones: 182
- Distribución por modalidad: PRESENCIAL 12.966 · SEMIPRESENCIAL 2.782 · EN LÍNEA 2.107 · HIBRIDA 1.344 · DISTANCIA 379 · DUAL 244 · A DISTANCIA 222 · VIRTUAL 1
- Filas por provincia (mayor conteo; describe oferta, no calidad): PICHINCHA 5.875 · GUAYAS 4.248 · AZUAY 1.493 · MANABÍ 1.408 · TUNGURAHUA 1.147

### Contexto laboral nacional (REESS)

| Indicador | Unidad | 2026-03 | 2026-04 | 2026-05 |
|---|---|---:|---:|---:|
| Empleo registrado | personas | 3’391.324 | 3’401.170 | 3’409.283 |
| Plazas de empleo registrado | plazas | 3’454.849 | 3’466.480 | 3’475.082 |
| Masa salarial | USD | 2.608’777.366 | 2.611’020.355 | 2.611’396.438 |
| Salario promedio por plaza | USD por plaza | 842,5 | 840,0 | 837,7 |

Estas cifras describen los releases locales. No son un ranking de carreras, instituciones ni una recomendación.
<!-- inti-summary:end -->

La oferta tiene corte **2025-02-05**. Sus 20.045 filas no son estudiantes ni un total de carreras únicas. Los estados VIGENTE/NO VIGENTE se conservan exactamente como aparecen al corte. La tabla REESS consultada contiene cuatro indicadores y tres meses; no se fabrica una serie histórica más larga.

## Licencias y perfiles

La [ficha oficial SENESCYT](https://www.datosabiertos.gob.ec/dataset/base-de-datos-de-oferta-academica-de-ies) declara CC BY-NC 2.0; el PDF adjunto declara CC BY 4.0. Inti registra la discrepancia, usa la condición más restrictiva para el estudio local y bloquea la oferta en el perfil público. No se suben originales ni datos locales a Git.

La [página REESS](https://www.ecuadorencifras.gob.ec/registro-empleo-seguridad-social/) declara CC BY 4.0. Los artefactos mantienen atribución, enlace, periodo, fecha de recuperación y transformaciones.

```bash
INTI_PROFILE=public uv run inti serve
```

El perfil público filtra catálogo, consultas y descargas de conjuntos cuya publicación sigue bloqueada. La configuración predeterminada escucha únicamente en 127.0.0.1. Véase [licencias](LICENSES.md).

## Operación

```bash
uv run inti sources validate
uv run inti indicators validate
uv run inti catalog show
uv run inti pipeline run --source inec_reess
uv run inti pipeline run --source senescyt_oferta_ies --offline
uv run inti check-sources
uv run inti report
```

Una fuente que falla no sustituye el corte anterior. El comando devuelve código 1 y conserva su reporte en `data/runs/`. El bloqueo de concurrencia impide dos publicaciones simultáneas. El proceso no crea ni migra bases de datos.

## SDK

```python
from inti_sdk import IntiClient

with IntiClient("http://127.0.0.1:8010") as inti:
    oferta = inti.careers("software", province="MANABI")
    series = inti.series("registered_employment")
    frame = inti.to_polars("inec_reess")
```

El SDK se instala desde este workspace; **no se ha publicado en PyPI**. Las opciones Pandas/DuckDB se explican en [API y SDK](docs/api/README.md).

## Verificación

```bash
uv run pytest
uv run ruff check packages services scripts tests
uv run ruff format --check packages services scripts tests
uv run mypy -p inti_core -p inti_cli
npm run build --prefix apps/explorer
uv run mkdocs build --strict
```

Con datos extraídos y `inti serve` activo, ejecutar `cd apps/explorer && npx playwright test`. Las pruebas unitarias usan únicamente fixtures sintéticos identificados como tales; el explorador utiliza los datos del pipeline.

## Alcance pendiente del plan

Este MVP no completa todas las fases del plan. La [matriz de trazabilidad](docs/implementation.md) separa lo implementado de los bloqueos y revisiones pendientes.

- Matrícula: el catálogo y dos PDF responden; el recurso XLSX en `cloud-pro.senescyt.gob.ec` no resolvió DNS durante la verificación.
- ENEMDU: pendiente de descarga, revisión de diseño muestral y umbrales aprobados. No se publican estimaciones por carrera.
- REEM, CES, MDT, CACES y EPN: registrados; faltan conectores específicos y/o revisión de permisos, cobertura y evidencia.
- Correspondencias CINE-F/CIUO/CIIU: pendientes de revisión experta; no se infieren por nombres.
- Publicación general de oferta, hosting, usuarios administrativos y operación externa: pendientes.
- OpenDoc no está integrado; la documentación modular está disponible en Markdown y MkDocs, como permite el plan.

Arquitectura y ejecución: [documentación](docs/README.md), [arquitectura](docs/architecture.md), [metodología](docs/methodology/README.md), [roadmap](docs/roadmap.md).
