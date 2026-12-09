# Diccionario

Cada release incluye `dictionary.json` y `manifest.json`. El diccionario declara, por campo, el tipo (`type`), la columna o elemento de origen (`source_field`) y una definición (`description`). El manifiesto añade unidad, cobertura, licencia, fuente, hashes y transformaciones.

El pipeline falla si un campo publicado no tiene definición: no se publica una columna sin documentar. Las definiciones viven en `packages/pipeline/src/inti_pipeline/definitions.py` (`FIELD_DEFINITIONS`).

## Oferta

institution: NOMBRE_IES; institution_type: TIPO_IES; funding: TIPO_FINANCIAMIENTO; career: NOMBRE_CARRERA; field: CAMPO_AMPLIO; level: NIVEL_FORMACIÓN; modality: MODALIDAD; province: PROVINCIA; canton: CANTÓN; status: ESTADO. Todos conservan el texto original.

record_id es un hash técnico del contenido de la fila. source_row identifica la fila del XLSX. period es el corte extraído del encabezado. Los nombres normalizados son nombres de columna, no una homologación de valores.

## REESS

indicator_id: identificador Inti de la métrica; name: nombre para presentación; period: mes YYYY-MM; value: número normalizado de la celda; unit: personas/plazas/USD/USD por plaza; territory: Ecuador; original_value: cadena exacta de la celda; evidence_label: etiqueta original.

Las cifras ausentes o inválidas bloquean el dataset. No se convierten en cero.
