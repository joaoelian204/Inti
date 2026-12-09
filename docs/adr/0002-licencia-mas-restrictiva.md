# ADR 0002: la licencia más restrictiva gana

## Contexto

La oferta académica de SENESCYT declara CC BY-NC 2.0 en el portal de Datos Abiertos y CC BY 4.0 en el perfil PDF adjunto. El plan maestro exige no relicenciar datos oficiales y, ante dudas, publicar solo metadatos y enlaces.

## Decisión

Cuando una fuente declara licencias contradictorias, Inti aplica la condición más restrictiva hasta obtener una aclaración escrita de la institución. El registro (`config/data_sources.toml`) decide la publicación mediante `license_status` y `redistribution`; el código no tiene excepciones por fuente.

## Consecuencias

- El perfil público de la API, las descargas y el README omiten las cifras de los datasets bloqueados y muestran solo metadatos (corte, filas, limitaciones).
- La consulta local no comercial sigue disponible con `uv run inti serve`.
- Una respuesta escrita de SENESCYT se archiva en `data_registry/licenses/` y basta con actualizar el registro para desbloquear la publicación.
