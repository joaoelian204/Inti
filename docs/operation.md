# Operación reproducible

## Instalación

Desde Inti: uv sync --locked --all-packages --all-groups. Para la web: npm ci --prefix apps/explorer y npm run build --prefix apps/explorer. Generar docs con uv run mkdocs build --strict.

## Pipeline

uv run inti pipeline run descarga y procesa oferta y REESS de forma independiente. --source limita la ejecución a un conector. --offline reconstruye desde recibos RAW y verifica hashes antes de leerlos.

El pipeline no sobrescribe originales ni releases. Guarda recibos con fecha y URL, reportes por ejecución y un catálogo atómico del último corte válido. Una repetición con entradas, código y lock idénticos reutiliza la release. Los cambios de código generan otra versión aunque los valores no cambien.

Los errores salen con código 1; la última release válida permanece. Se puede consultar el reporte local en data/runs/latest. Cambios de esquema, licencias o dominios requieren revisar el adaptador y sus pruebas.

## Entornos y perfiles

INTI_ROOT permite usar otra raíz explícita. INTI_PROFILE=local habilita la consulta educativa restringida para uso local no comercial; INTI_PROFILE=public solo sirve datasets elegibles. inti serve escucha en 127.0.0.1. No hay autenticación ni exposición pública automática.

## Actualización del README

inti pipeline run ejecuta inti report al terminar, incluso cuando alguna fuente falla. El informe reemplaza únicamente los bloques entre los marcadores inti-status e inti-summary. La cobertura proviene de manifiestos y reportes; las cifras verificadas, de los releases locales. Nada se escribe manualmente.

## Automatización

Los workflows incluyen pruebas, chequeo de fuentes y pipeline mensual/manual con artefactos para revisión. No despliegan ni publican cifras externamente. Un fallo de fuente debe investigarse mediante el reporte de ejecución, sin corregir silenciosamente el original.

## Recuperación

Para volver a procesar se usa RAW y el código/lock indicado por pipeline_hash. Si RAW fue alterado, el pipeline falla y debe recuperarse del recurso oficial o una copia verificada. No se reconstruye a partir de un número anotado en el README.
