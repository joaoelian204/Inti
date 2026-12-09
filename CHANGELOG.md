# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). El proyecto sigue [versionado semántico](https://semver.org/lang/es/).

## [Sin publicar]

### Añadido
- README profesional con bloques de datos y de fuentes generados desde los releases.
- Diccionario de datos con columna de origen y definición por campo; el pipeline falla si un campo no está documentado.
- ADR 0002 (licencia más restrictiva), 0003 (README vivo) y 0004 (denominaciones originales).
- Plantillas de issues, CODEOWNERS y capturas del explorador.
- Secciones del plan maestro y todos los ADR en el menú de la documentación.

### Cambiado
- El resumen del README usa el filtro del perfil público: las fuentes sin permiso de redistribución solo muestran metadatos.

## [0.1.0] - 2026-12-07

### Añadido
- Pipeline RAW → STAGING → SILVER → GOLD con releases inmutables, hashes y quality gates.
- Conectores de oferta académica SENESCYT e INEC REESS.
- API FastAPI de solo lectura, SDK de Python, CLI `inti` y explorador React.
- CI de calidad, auditoría de dependencias y ejecución programada.
