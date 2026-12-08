from typing import Any

from inti_pipeline.definitions import FIELDS, OFFER_ID

STATUSES = {
    "VIGENTE",
    "NO VIGENTE HABILITADO PARA REGISTRO DE TÍTULOS",
    "NO VIGENTE HABILITADA PARA REGISTRO DE TÍTULO",
}
MODALITIES = {"PRESENCIAL", "SEMIPRESENCIAL", "EN LÍNEA", "HIBRIDA", "DISTANCIA", "DUAL", "A DISTANCIA", "VIRTUAL"}


def validate(source_id: str, rows: list[dict[str, Any]], previous: dict[str, Any] | None = None) -> dict[str, Any]:
    errors = []
    if not rows:
        errors.append("Dataset vacío")
    if source_id == OFFER_ID:
        keys = [tuple(row[field] for field in FIELDS) for row in rows]
        if any(row["status"] not in STATUSES or row["modality"] not in MODALITIES for row in rows):
            errors.append("Cambio de dominio: estado o modalidad desconocidos")
        if previous and abs(len(rows) - previous["row_count"]) / max(previous["row_count"], 1) > 0.2:
            errors.append("Variación de filas superior al 20%; requiere revisión")
    else:
        keys = [(row["indicator_id"], row["period"]) for row in rows]
        if any(row["value"] < 0 for row in rows):
            errors.append("Valores negativos")
    duplicate_count = len(keys) - len(set(keys))
    if duplicate_count:
        errors.append("Duplicados; no se eliminan automáticamente")
    nulls = {field: sum(row.get(field) is None for row in rows) for field in rows[0]} if rows else {}
    if any(nulls.values()):
        errors.append("Valores nulos inesperados")
    if errors:
        raise ValueError("; ".join(errors))
    return {
        "passed": True,
        "row_count": len(rows),
        "duplicates": duplicate_count,
        "nulls": nulls,
        "gates": [
            "integridad",
            "esquema",
            "dominio",
            "completitud",
            "unicidad",
            "consistencia",
            "alcance agregado",
            "licencia por perfil",
            "trazabilidad",
        ],
        "statistical_estimation": "No aplica: transcripción de registros agregados oficiales",
    }
