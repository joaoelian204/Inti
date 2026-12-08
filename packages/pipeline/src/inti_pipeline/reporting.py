from collections import Counter
from pathlib import Path
from typing import Any

from inti_pipeline.catalog_service import CatalogService
from inti_pipeline.definitions import OFFER_ID, REESS_ID
from inti_pipeline.storage import atomic_write

START = "<!-- inti-status:start -->"
END = "<!-- inti-status:end -->"
SUMMARY_START = "<!-- inti-summary:start -->"
SUMMARY_END = "<!-- inti-summary:end -->"


def _number(value: float | int) -> str:
    numeric = float(value)
    if numeric.is_integer():
        return f"{int(numeric):,}".replace(",", ".")
    return f"{numeric:,.1f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _summary(service: CatalogService) -> str:
    offer = service.records(OFFER_ID)
    reess = service.records(REESS_ID)
    lines: list[str] = []

    if offer:
        modalities = Counter(row["modality"] for row in offer)
        provinces = Counter(row["province"] for row in offer)
        lines += [
            "### Oferta académica",
            "",
            f"- Corte: {offer[0]['period']}",
            f"- Filas: {_number(len(offer))}",
            f"- Instituciones: {_number(len({row['institution'] for row in offer}))}",
            f"- Denominaciones de carrera distintas: {_number(len({row['career'] for row in offer}))}",
            f"- Provincias: {_number(len({row['province'] for row in offer}))} · "
            f"Cantones: {_number(len({(row['province'], row['canton']) for row in offer}))}",
            "- Distribución por modalidad: "
            + " · ".join(
                f"{name} {_number(count)}"
                for name, count in sorted(modalities.items(), key=lambda item: (-item[1], item[0]))
            ),
            "- Filas por provincia (mayor conteo; describe oferta, no calidad): "
            + " · ".join(f"{name} {_number(count)}" for name, count in provinces.most_common(5)),
            "",
        ]
    else:
        lines += [
            "### Oferta académica",
            "",
            "Sin datos locales. Ejecuta `uv run inti pipeline run` para generar el release.",
            "",
        ]

    if reess:
        periods = sorted({row["period"] for row in reess})
        metrics: dict[str, dict[str, Any]] = {}
        for row in reess:
            metric = metrics.setdefault(row["indicator_id"], {"name": row["name"], "unit": row["unit"], "values": {}})
            metric["values"][row["period"]] = row["original_value"]
        lines += [
            "### Contexto laboral nacional (REESS)",
            "",
            "| Indicador | Unidad | " + " | ".join(periods) + " |",
            "|---|---|" + "---:|" * len(periods),
        ]
        for metric in metrics.values():
            values = " | ".join(metric["values"].get(period, "—") for period in periods)
            lines.append(f"| {metric['name']} | {metric['unit']} | {values} |")
        lines.append("")
    else:
        lines += [
            "### Contexto laboral nacional (REESS)",
            "",
            "Sin datos locales. Ejecuta `uv run inti pipeline run` para generar el release.",
            "",
        ]

    lines.append(
        "Estas cifras describen los releases locales. No son un ranking de carreras, instituciones ni una recomendación."
    )
    return "\n".join(lines).strip()


def _replace_block(text: str, start: str, end: str, content: str, label: str) -> str:
    if start not in text or end not in text:
        raise ValueError(f"README sin marcadores de {label}")
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    return before + start + "\n" + content + "\n" + end + after


def update_readme(root: Path) -> str:
    service = CatalogService(root)
    lines = ["| Fuente | Estado de ejecución | Filas | Corte |", "|---|---|---:|---|"]
    for source in service.sources():
        item = source["dataset"]
        report = source["last_run"]
        state = item["status"] if item else "pendiente"
        if report and report["status"] == "failed":
            state = "falló la última ejecución; se conserva corte anterior" if item else "bloqueada"
        lines.append(
            f"| {source['source_id']} | {state} | {item['row_count'] if item else '—'} | "
            f"{', '.join(item['periods']) if item else '—'} |"
        )
    content = "\n".join(lines)
    readme = root / "README.md"
    text = readme.read_text()
    text = _replace_block(text, START, END, content, "estado")
    text = _replace_block(text, SUMMARY_START, SUMMARY_END, _summary(service), "resumen")
    atomic_write(readme, text.encode())
    return content
