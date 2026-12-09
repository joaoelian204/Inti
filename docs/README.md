# Documentación de Inti

Esta carpeta separa la especificación base del proyecto de la documentación técnica que se actualiza durante la construcción.

## Fuente base

[`plan-maestro/Plan_Maestro_Inti_actualizado_v2.txt`](plan-maestro/Plan_Maestro_Inti_actualizado_v2.txt) es la copia versionable del documento recibido. Define el propósito, alcance, fuentes, reglas metodológicas, arquitectura, gobernanza y roadmap inicial de Inti.

El archivo base se conserva como referencia histórica. Las decisiones nuevas, aclaraciones y cambios de implementación se documentan en archivos separados para evitar perder el contexto original.

## Documentación viva

- [Arquitectura](architecture.md): límites entre core, API, SDK, pipelines y explorador.
- [Gobernanza de datos](data_governance.md): estados de verificación, licencias y quality gates.
- [Metodología](methodology/README.md): reglas para indicadores y correspondencias.
- [Notas de fuentes](source_notes/README.md): evidencia de inspección de recursos oficiales.
- [Diccionario de datos](data_dictionary/README.md): contrato de variables publicadas.
- [API](api/README.md): superficie de solo lectura y criterios de publicación.
- [Roadmap](roadmap.md): avance implementado y siguiente trabajo seguro.
- ADR: [0001 monolito modular](adr/0001-monolito-modular.md), [0002 licencia más restrictiva](adr/0002-licencia-mas-restrictiva.md), [0003 README vivo](adr/0003-readme-vivo.md), [0004 denominaciones originales](adr/0004-denominaciones-originales.md).

## Regla de actualización

Cada cambio de arquitectura, fuente, indicador o política debe actualizar la documentación correspondiente y añadir pruebas o evidencia. El plan maestro no se sobrescribe para reflejar cambios posteriores.
