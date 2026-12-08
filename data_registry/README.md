# Registro de datos

El catálogo principal está en [`config/data_sources.toml`](../config/data_sources.toml). El estado de cada fuente diferencia `identified`, `downloaded`, `inspected`, `validated`, `published` y `discontinued`.

`data/raw`, `data/staging`, `data/silver` y `data/gold` contienen únicamente marcadores hasta que exista permiso documentado y un pipeline reproducible. Los binarios de terceros no se versionan por defecto.
