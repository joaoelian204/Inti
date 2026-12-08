# Reglas del subproyecto Inti

## Alcance

Este directorio es un subproyecto independiente de HazardCommons. No modifica el core ni los plugins del proyecto padre.

## Reglas de datos

- No guardar archivos originales descargados hasta resolver su licencia y permiso de retención.
- No marcar una fuente como `published` sin archivo, diccionario, licencia, validaciones y trazabilidad.
- No publicar cifras inventadas ni inferir granularidad no presente en la fuente.
- Mantener separadas carrera, título, ocupación, actividad económica, plaza y vacante.
- No ejecutar macros ni contenido activo proveniente de archivos externos.

## Reglas de código

- Python 3.12 o posterior.
- El core usa únicamente la biblioteca estándar.
- Las dependencias externas viven en adaptadores o superficies de entrada.
- Las transformaciones se prueban con fixtures pequeños y reproducibles.
- No se agregan cambios fuera de este subproyecto sin una solicitud explícita.
