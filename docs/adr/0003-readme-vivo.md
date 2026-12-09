# ADR 0003: README generado desde los releases

## Contexto

Escribir cifras a mano en la documentación las desincroniza de los datos y permite publicar valores sin trazabilidad.

## Decisión

Los bloques `inti-summary` e `inti-status` del README se generan con `uv run inti report` a partir de los manifiestos GOLD y del registro de fuentes. El resumen se construye con el mismo filtro que el perfil público de la API.

## Consecuencias

- Toda cifra del README corresponde a un release con hash, fecha de recuperación y licencia.
- Las fuentes no redistribuibles aparecen solo con metadatos.
- El resto del README es texto editorial y se edita a mano.
