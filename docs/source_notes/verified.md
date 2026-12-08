# Inspección de fuentes

Fecha de ejecución: 7 de diciembre de 2026 (America/Guayaquil); recibos en UTC. Los hashes exactos se conservan en cada manifiesto y en RAW.

## Oferta SENESCYT

El endpoint CKAN del dataset base-de-datos-de-oferta-academica-de-ies devuelve un XLSX y dos PDF. Se inspeccionaron los tres recursos.

- Hoja OFERTA; cabecera en fila 14; datos desde fila 15.
- Diez columnas: NOMBRE_IES, TIPO_IES, TIPO_FINANCIAMIENTO, NOMBRE_CARRERA, CAMPO_AMPLIO, NIVEL_FORMACIÓN, MODALIDAD, PROVINCIA, CANTÓN, ESTADO.
- 20.045 filas distintas por combinación completa, cero celdas vacías en esas columnas.
- Corte extraído del encabezado: 2025-02-05.
- La fuente incluye una advertencia de validación/depuración CES–SENESCYT.
- Se conservan como distintos los tres textos de estado y los ocho textos de modalidad; no se homologan A DISTANCIA/DISTANCIA ni títulos parecidos.
- El diccionario define la ubicación como provincia/cantón de la IES. No se infiere domicilio del estudiante.
- Hay categorías NA y SIN REGISTRO en tipos de institución/financiamiento: son valores originales, no equivalencias inferidas.

Licencia del portal: CC BY-NC 2.0. Perfil PDF: CC-BY-4.0. Se registra el conflicto; solo consulta local no comercial. Un despliegue público necesita aclaración de la fuente.

## REESS

La página INEC ofrece un resumen nacional con cuatro filas de indicadores y tres meses. El parser descubre las columnas de periodo de la tabla, sin codificar cifras en el programa.

Empleo registrado mide personas; plazas mide puestos; masa salarial está en USD y salario promedio en USD por plaza. El pie de fuente refiere masa y salario a plazas registradas. No hay atribución de carrera.

La página enlaza CC BY 4.0. Se conserva la atribución INEC, el HTML original, las etiquetas, los valores originales con sus separadores y la fecha de recuperación.

## Matrícula UEP

Se consultó CKAN y se inspeccionaron diccionario y metadatos. El XLSX apunta a https://cloud-pro.senescyt.gob.ec/index.php/s/ftgt2bnygA3mHmc. El host no resolvió DNS incluso fuera del sandbox. No se obtuvo el archivo ni se validó su granularidad real.

El perfil menciona 2015–2022 mientras el catálogo anuncia 2015–2023. Este desacuerdo temporal y el conflicto de licencias exigen revisión; el diccionario por sí solo no valida un dataset.

## Fuentes restantes

CES, ENEMDU, REEM, MDT, CACES y EPN conservan estado identificado. Una página accesible no marca sus cifras como procesadas. No hay vacantes verificadas ni matriz de correspondencias aprobada.
