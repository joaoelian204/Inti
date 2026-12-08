# Arquitectura implementada

Monolito modular dentro del monorepo Inti. El procesamiento se ejecuta por CLI; FastAPI consulta únicamente artefactos ya validados. El explorador no inicia descargas ni transformaciones.

## Responsabilidades

- packages/core: registro, entidades, localización de configuración y reglas puras de precisión. Solo biblioteca estándar.
- packages/pipeline: cliente de fuentes, parsers específicos, contratos, almacenamiento, releases y servicio de catálogo. Depende del core.
- packages/cli: comandos, códigos de salida y arranque del servidor.
- services/api: rutas GET, paginación, perfiles y entrega estática.
- packages/sdk: cliente HTTP reutilizable y exportación. Nombre de distribución inti-ec.
- apps/explorer: React/TypeScript con Vite, tablas y filtros conectados a la API.

No hay conexión a HazardCommons ni una base de datos operativa. DuckDB se usa opcionalmente en memoria para consultas del SDK; no crea archivos de base de datos.

## Datos y ejecución

RAW conserva bytes por SHA-256 y recibos fechados. STAGING contiene la lectura estructurada y textos de documentos. SILVER contiene registros validados y reporte de calidad por versión de código. GOLD contiene releases inmutables con CSV, JSON, Parquet, manifiesto y diccionario.

El catálogo de releases se reemplaza atómicamente después de validar y escribir todos los artefactos. La consulta verifica hashes de archivos. Un bloqueo de proceso evita carreras entre publicaciones. Si una actualización falla, no cambia el corte vigente.

## Licencia y visibilidad

El estado de la fuente identificada y el de cada release son distintos. La oferta puede estar técnicamente validada pero seguir restringida a uso local no comercial. El perfil público excluye esa release en catálogo, datos, búsquedas y descargas.

## Decisiones

Formatos abiertos, instalación fijada por uv.lock y package-lock.json, núcleo aislado, código modular, prueba de parsers con fixtures. Los cambios de esquema oficial provocan errores explícitos. Los identificadores técnicos no se presentan como códigos oficiales.
