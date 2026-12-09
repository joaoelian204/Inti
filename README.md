<div align="center">

# ☀️ Inti

**Observatorio abierto de educación superior y mercado laboral del Ecuador**

*Inti significa «Sol» en kichwa: claridad para decidir con datos verificables.*

[![Quality](https://github.com/joaoelian204/Inti/actions/workflows/ci.yml/badge.svg)](https://github.com/joaoelian204/Inti/actions/workflows/ci.yml)
[![Security](https://github.com/joaoelian204/Inti/actions/workflows/security.yml/badge.svg)](https://github.com/joaoelian204/Inti/actions/workflows/security.yml)
![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/Explorer-React%20%2B%20Vite-61DAFB?logo=react&logoColor=black)
![Polars](https://img.shields.io/badge/Datos-Polars%20%C2%B7%20Parquet-CD792C)
[![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE)
[![Datos: según fuente](https://img.shields.io/badge/Datos-licencia%20por%20fuente-lightgrey.svg)](LICENSES.md)

[Datos en vivo](#-datos-publicados) ·
[Fuentes](#%EF%B8%8F-fuentes-investigadas) ·
[Inicio rápido](#-inicio-rápido) ·
[Arquitectura](#%EF%B8%8F-arquitectura) ·
[Roadmap](#%EF%B8%8F-roadmap) ·
[Documentación](docs/README.md)

</div>

---

> **Principio rector:** publicar únicamente lo que los datos permiten sostener y documentar claramente lo que no se puede medir o concluir.

Inti integra, documenta y publica información oficial de SENESCYT, INEC y otras instituciones ecuatorianas mediante un pipeline reproducible: cada cifra conserva su etiqueta original, el hash SHA-256 del archivo de origen, su licencia y sus limitaciones. Incluye un explorador web, una API de solo lectura y un SDK de Python.

<table>
  <tr>
    <td width="50%"><img src="docs/assets/explorer-trabajo.png" alt="Explorador de Inti: serie mensual de empleo registrado en Ecuador con tabla de valores oficiales"></td>
    <td width="50%"><img src="docs/assets/explorer-fuentes.png" alt="Explorador de Inti: listado de fuentes con su etapa de verificación y limitaciones"></td>
  </tr>
  <tr>
    <td align="center"><sub>Contexto laboral nacional (INEC · REESS)</sub></td>
    <td align="center"><sub>Fuentes, cobertura y limitaciones</sub></td>
  </tr>
</table>

## 📊 Datos publicados

Este bloque se **regenera automáticamente** desde los releases del pipeline (`uv run inti report`). Las cifras son transcripciones verificadas de la fuente oficial; las fuentes cuya licencia aún no permite redistribución solo muestran metadatos.

<!-- inti-summary:start -->
### 💼 Empleo registrado en la seguridad social · Ecuador

| Indicador | Unidad | 2026-03 | 2026-04 | 2026-05 |
|---|---|---:|---:|---:|
| Empleo registrado | personas | 3’391.324 | 3’401.170 | 3’409.283 |
| Plazas de empleo registrado | plazas | 3’454.849 | 3’466.480 | 3’475.082 |
| Masa salarial | USD | 2.608’777.366 | 2.611’020.355 | 2.611’396.438 |
| Salario promedio por plaza | USD por plaza | 842,5 | 840,0 | 837,7 |

<sub>Fuente: INEC / REESS · Licencia CC BY 4.0 · recuperado 2026-12-08 · release `7ff970d6` · [original](https://www.ecuadorencifras.gob.ec/registro-empleo-seguridad-social/)</sub>

> [!NOTE]
> Empleo y plazas no son la misma unidad: una persona puede ocupar varias plazas. El salario promedio es por plaza registrada; no es salario neto ni salario de una carrera.

### 🔒 Base de datos de oferta académica de las IES · SENESCYT / SNIESE

Release validado con **20.045 filas** y corte **2025-02-05**. Las cifras derivadas no se publican en este README porque la licencia de la fuente todavía no permite redistribuirlas; se consultan en local con `uv run inti serve`.

- Corte histórico: el estado VIGENTE corresponde al corte de la fuente, no al día de consulta.
- La fuente advierte que la oferta está en validación y depuración entre CES y SENESCYT.
- No se homologan niveles, modalidades ni nombres parecidos.
- El portal declara CC BY-NC 2.0 y el perfil CC BY 4.0: consulta local no comercial; publicación general bloqueada.

<sub>Datos recuperados por última vez el 2026-12-08. Bloque generado con `uv run inti report` desde los releases; no es un ranking de carreras ni una recomendación.</sub>
<!-- inti-summary:end -->

## 🗂️ Fuentes investigadas

Registro central de fuentes ([`config/data_sources.toml`](config/data_sources.toml)). Ninguna cifra llega a este README sin pasar por descarga, inspección, validación y revisión de licencia.

<!-- inti-status:start -->
| | Fuente | Institución | Dimensión | Etapa | Licencia | Release local |
|:-:|---|---|---|---|---|---|
| 🔎 | [Base estadística de matrícula de UEP 2015-2023](https://www.datosabiertos.gob.ec/dataset/base-de-datos-de-matricula-de-uep-ano-2021) | SENESCYT | 🎓 Educación | Identificada | Por revisar | — |
| 🔒 | [Base de datos de oferta académica de las IES](https://www.datosabiertos.gob.ec/dataset/base-de-datos-de-oferta-academica-de-ies) | SENESCYT | 🎓 Educación | Validada (uso local) | Solo uso local | 20.045 filas · 2025-02-05 |
| 🔎 | [Visualizador de oferta académica vigente](https://appcmi.ces.gob.ec/oferta_vigente/manual_usuario_oferta_vigente/) | CES | 🎓 Educación | Identificada | Por revisar | — |
| 🔎 | [Encuesta Nacional de Empleo, Desempleo y Subempleo](https://www.ecuadorencifras.gob.ec/enemdu-2025/) | INEC | 💼 Trabajo | Identificada | Por revisar | — |
| ✅ | [Registro Estadístico de Empleo en la Seguridad Social](https://www.ecuadorencifras.gob.ec/registro-empleo-seguridad-social/) | INEC | 💼 Trabajo | Publicada | CC BY 4.0 | 12 filas · 2026-03 → 2026-05 |
| 🔎 | [Registro Estadístico de Empresas](https://anda.inec.gob.ec/anda5/index.php/catalog/1103/related-materials) | INEC | 🏭 Territorio y empresas | Identificada | Por revisar | — |
| 🔎 | [Tablas sectoriales de salarios mínimos](https://www.trabajo.gob.ec/biblioteca/) | Ministerio del Trabajo | 💼 Trabajo | Identificada | Por revisar | — |
| 🔎 | [Evaluación y acreditación de carreras e instituciones](https://www.caces.gob.ec/evaluacion-externa-con-fines-de-acreditacion/) | CACES | 🎓 Educación | Identificada | Por revisar | — |
| 🔎 | [Informe de Rendición de Cuentas 2023](https://webhistorico.epn.edu.ec/wp-content/uploads/2024/05/Informe_RDC_2023_v3_VF.pdf#page=29) | Escuela Politécnica Nacional | 🎓 Educación | Identificada | Por revisar | — |

✅ publicada con cifras abiertas · 🔒 validada, cifras solo en uso local · 🧪 en inspección · 🔎 identificada, sin datos · ⚠️ falló la última ejecución (se conserva el corte anterior)
<!-- inti-status:end -->

## 🧭 Qué es y qué no es

| ✅ Inti **sí** es | 🚫 Inti **no** es |
|---|---|
| Un observatorio que consolida fuentes oficiales con procedencia verificable | Un predictor de qué carrera tendrá empleo |
| Un pipeline reproducible RAW → STAGING → SILVER → GOLD | Un ranking de carreras «buenas» y «malas» |
| Un catálogo que dice qué mide cada dato y qué limitaciones tiene | Un sistema que asigna una ocupación o un salario a un título |
| Una API, un SDK y un explorador para reutilizar los datos | Un sustituto de INEC, SENESCYT, CES, CACES o el MDT |

## ✨ Características

- 🔐 **Procedencia total:** cada release guarda el SHA-256 del original, la fecha de recuperación, la versión del pipeline y los hashes de sus artefactos JSON, CSV y Parquet.
- 🧱 **Releases inmutables:** una ejecución fallida nunca sustituye el corte anterior; la publicación concurrente está bloqueada.
- 🧪 **Quality gates:** integridad, esquema, dominio, completitud, unicidad, consistencia, licencia y trazabilidad. Un faltante nunca se rellena con cero.
- 📖 **Diccionario obligatorio:** cada campo publicado declara tipo, columna de origen y definición; el pipeline falla si falta alguna.
- ⚖️ **Licencias por dataset:** el perfil público de la API y este README filtran lo que la licencia no permite redistribuir.
- 🏷️ **Denominaciones originales:** no se fusionan carreras ni modalidades parecidas sin una correspondencia documentada.

## 🏗️ Arquitectura

```mermaid
flowchart LR
    subgraph Fuentes oficiales
        S[SENESCYT<br/>CKAN · XLSX]
        I[INEC<br/>REESS · HTML]
    end
    S & I --> R[(RAW<br/>SHA-256 · recibos)]
    R --> ST[STAGING<br/>parsers]
    ST --> SI[SILVER<br/>quality gates]
    SI --> G[(GOLD<br/>Parquet · CSV · JSON<br/>manifiesto + diccionario)]
    G --> A[API FastAPI<br/>solo lectura]
    G --> K[SDK inti-ec]
    G --> RE[README vivo]
    A --> E[Explorador<br/>React + Vite]
```

| Paquete | Responsabilidad |
|---|---|
| [`packages/core`](packages/core) | Dominio y registro de fuentes. Solo biblioteca estándar. |
| [`packages/pipeline`](packages/pipeline) | Extracción, parsers, validación, releases y reportes. |
| [`packages/cli`](packages/cli) | Comando `inti`. |
| [`services/api`](services/api) | API REST de solo lectura con perfiles local y público. |
| [`packages/sdk`](packages/sdk) | Cliente Python `inti-ec` con exportación a Polars, Pandas y DuckDB. |
| [`apps/explorer`](apps/explorer) | Explorador web en React + TypeScript. |

Las decisiones de diseño están en los [ADR](docs/adr/).

## 🚀 Inicio rápido

Requisitos: Python 3.12+, [uv](https://docs.astral.sh/uv/) y Node.js 20.19+.

```bash
git clone https://github.com/joaoelian204/Inti.git
cd Inti
uv sync --locked --all-packages --all-groups
npm ci --prefix apps/explorer && npm run build --prefix apps/explorer
uv run mkdocs build --strict
uv run inti pipeline run      # descarga y publica los releases (requiere internet)
uv run inti serve             # explorador + API en http://127.0.0.1:8010
```

| Recurso | URL |
|---|---|
| 🖥️ Explorador | http://127.0.0.1:8010 |
| 🔌 API interactiva (OpenAPI) | http://127.0.0.1:8010/docs |
| 📚 Documentación | http://127.0.0.1:8010/documentation/ |
| ❤️ Salud y perfil | http://127.0.0.1:8010/health |

Las ejecuciones posteriores pueden reconstruir sin red con `uv run inti pipeline run --offline`.

## 🛠️ CLI

```bash
uv run inti sources validate                          # valida el registro de fuentes
uv run inti indicators validate                       # valida las fichas de indicadores
uv run inti catalog show                              # releases publicados y sus metadatos
uv run inti pipeline run --source inec_reess          # ejecuta una fuente
uv run inti check-sources                             # detecta cambios en las fuentes oficiales
uv run inti report                                    # regenera los bloques vivos de este README
INTI_PROFILE=public uv run inti serve                 # sirve solo datos redistribuibles
```

## 🔌 API

| Endpoint | Descripción |
|---|---|
| `GET /v1/sources` | Registro de fuentes con etapa, licencia y última ejecución |
| `GET /v1/datasets` | Releases con manifiesto, diccionario y hashes |
| `GET /v1/datasets/{id}/download/{csv\|json\|parquet}` | Descarga verificada por checksum |
| `GET /v1/series` | Series de indicadores laborales |
| `GET /v1/careers` | Búsqueda de oferta académica (sin distinguir tildes) |
| `GET /v1/institutions` · `/v1/territories` | Agregados por institución y territorio |
| `GET /v1/indicators` · `/v1/methodologies` | Fichas técnicas y metodología |

## 🐍 SDK

```python
from inti_sdk import IntiClient

with IntiClient("http://127.0.0.1:8010") as inti:
    series = inti.series("registered_employment")
    frame = inti.to_polars("inec_reess")
```

El SDK se instala desde este workspace; todavía **no está publicado en PyPI**. Más detalles en [API y SDK](docs/api/README.md).

## 🧪 Calidad

```bash
sh scripts/verify.sh
```

Ejecuta pytest, Ruff (lint y formato), mypy estricto, el build del explorador y el build estricto de la documentación. Lo mismo corre en [GitHub Actions](.github/workflows/ci.yml) junto con auditorías de seguridad y dependencias. Las pruebas usan solo fixtures sintéticos identificados como tales.

## ⚖️ Licencias

| Componente | Licencia |
|---|---|
| Código | [MIT](LICENSE) |
| Datos oficiales | Licencia y atribución de la institución de origen; Inti no los relicencia |
| INEC · REESS | CC BY 4.0, declarada en la página oficial |
| SENESCYT · Oferta IES | El portal declara CC BY-NC 2.0 y el PDF CC BY 4.0: se aplica la condición más restrictiva y no se redistribuyen cifras derivadas |

Los archivos originales y los releases locales no se suben a Git. Detalle en [LICENSES.md](LICENSES.md) y [ADR 0002](docs/adr/0002-licencia-mas-restrictiva.md).

## 🗺️ Roadmap

| Fase del [plan maestro](docs/plan-maestro/README.md) | Estado |
|---|---|
| 0 · Inventario y verificación de fuentes | 🟡 9 fuentes registradas, 2 inspeccionadas; el XLSX de matrícula no está accesible |
| 1 · Fundaciones y primer pipeline | ✅ Capas RAW → GOLD, validaciones, releases inmutables y CI |
| 2 · Catálogo educativo | 🟡 Oferta académica integrada (uso local); matrícula pendiente |
| 3 · Contexto laboral y territorial | 🟡 REESS nacional publicado; ENEMDU, REEM y MDT pendientes |
| 4 · Correspondencias CINE-F / CIUO / CIIU | ⏳ Pendiente de revisión experta; no se infieren por nombres |
| 5 · API y SDK | 🟡 API y SDK funcionales en local; publicación en PyPI pendiente |
| 6 · Explorador público y comunidad | 🟡 Explorador local; despliegue público pendiente |

La [matriz de trazabilidad](docs/implementation.md) detalla qué requisito del plan está implementado y cuál sigue bloqueado.

## 🤝 Contribuir

Las contribuciones son bienvenidas. Lee la [guía de contribución](CONTRIBUTING.md), el [código de conducta](CODE_OF_CONDUCT.md) y la [política de seguridad](SECURITY.md). Los cambios se describen en el [CHANGELOG](CHANGELOG.md).

<div align="center">
<sub>Hecho en Ecuador 🇪🇨 · Los datos pertenecen a sus instituciones de origen.</sub>
</div>
