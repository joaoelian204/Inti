# Trazabilidad del plan maestro v2

El TXT original permanece intacto. Esta matriz describe el alcance comprobable del código, no una promesa de finalización del plan completo.

| Secciones / fase | Implementación actual | Pendiente o bloqueo |
|---|---|---|
| 0–2 Identidad y producto | Inti, buscador, ficha, fuentes; cuatro dimensiones agrupadas en educación/territorio y trabajo/evolución | Históricos educativos y datos por persona/carrera no disponibles |
| 3 y 5 Fuentes / fase 0 | Registro de nueve fuentes; oferta SENESCYT validada localmente; REESS publicado; CKAN, XLSX y dos PDF inspeccionados | Matrícula: DNS del recurso externo; demás integraciones pendientes |
| 4 Metodología | Conservación de unidades, denominaciones y corte; sin equivalencias automáticas; helper de supresión con umbrales explícitos | Estimador de encuestas, intervalos y umbrales aprobados |
| 6 Arquitectura / fase 1 | Monolito modular, core stdlib, adaptadores; RAW/STAGING/SILVER/GOLD; JSON/CSV/Parquet | PostgreSQL no necesario; Pandera no añadido, contratos explícitos en Python |
| 7 Quality gates | Hash, cabecera estricta, dominio, nulos, duplicados, variaciones de volumen, bloqueo de errores, ejecución reproducible | Revisión humana de nuevas estructuras y cambios metodológicos |
| 8 API / fase 5 | Ocho endpoints base y detalle/descarga; límites; SDK local | Publicación PyPI, Zenodo o mirrors externos |
| 9 Seguridad | Hosts oficiales HTTPS, límite de bytes, timeouts, mínimo privilegio CI, perfil público restrictivo | Configuración de reportes privados y CODEOWNERS depende de mantenedores reales |
| 10 Indicadores | Cuatro indicadores REESS transcritos con unidad, periodo y fuente | Fórmulas nuevas que requieren microdatos o correspondencias |
| 11 Piloto software | Busca denominaciones reales y distintas de oferta, conserva nivel e institución | Serie de graduados EPN y cruces laborales |
| Fase 2 | Oferta educativa consultable por nombre, provincia, modalidad y estado | Matrícula histórica |
| Fase 3 | Contexto nacional de empleo/plazas/remuneración registrado | ENEMDU, REEM, REESS completo, MDT |
| Fase 4 | Límites de interpretación aplicados; ninguna señal de saturación | Correspondencias revisadas y análisis integrado |
| Fase 6 | Explorador responsive, tablas accesibles, API y docs locales | Despliegue y comunidad |
| 13–16 Calidad, riesgos y evidencia | Tests de errores, corruptos, licencias, idempotencia; notas de fuentes y plan inmutable | Validación humana y ampliación de fuentes |

El mínimo entregado es un recorrido funcional de descarga oficial a consulta local. Los resultados de oferta se marcan como validados localmente, nunca como una publicación general autorizada.
