from collections import Counter
from pathlib import Path
from typing import Any

from inti_core import load_registry

from inti_pipeline.catalog_service import CatalogService
from inti_pipeline.definitions import OFFER_ID, REESS_ID
from inti_pipeline.storage import atomic_write

START = "<!-- inti-status:start -->"
END = "<!-- inti-status:end -->"
SUMMARY_START = "<!-- inti-summary:start -->"
SUMMARY_END = "<!-- inti-summary:end -->"

DIMENSIONS = {
    "senescyt_matricula_uep": "🎓 Educación",
    "senescyt_oferta_ies": "🎓 Educación",
    "ces_oferta_vigente": "🎓 Educación",
    "caces_acreditacion": "🎓 Educación",
    "epn_rendicion_2023": "🎓 Educación",
    "inec_enemdu": "💼 Trabajo",
    "inec_reess": "💼 Trabajo",
    "mdt_salarios_sectoriales": "💼 Trabajo",
    "inec_reem": "🏭 Territorio y empresas",
}
STAGES = {
    "identified": ("🔎", "Identificada"),
    "downloaded": ("📥", "Descargada"),
    "inspected": ("🧪", "Inspeccionada"),
    "validated": ("🧪", "Validada"),
    "published": ("✅", "Publicada"),
    "discontinued": ("⛔", "Descontinuada"),
}
LICENSES = {
    "approved": "Aprobada",
    "local_only": "Solo uso local",
    "requires_review": "Por revisar",
}
LEGEND = (
    "✅ publicada con cifras abiertas · 🔒 validada, cifras solo en uso local · 🧪 en inspección · "
    "🔎 identificada, sin datos · ⚠️ falló la última ejecución (se conserva el corte anterior)"
)


def _number(value: float | int) -> str:
    numeric = float(value)
    if numeric.is_integer():
        return f"{int(numeric):,}".replace(",", ".")
    return f"{numeric:,.1f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _periods(item: dict[str, Any]) -> str:
    periods = item["periods"]
    return periods[0] if len(periods) == 1 else f"{periods[0]} → {periods[-1]}"


def _status_row(source: dict[str, Any]) -> str:
    item = source["dataset"]
    report = source["last_run"]
    icon, stage = STAGES[source["verification_stage"]]
    if item and not item["public_eligible"]:
        icon, stage = "🔒", "Validada (uso local)"
    if report and report["status"] == "failed":
        icon, stage = "⚠️", stage if item else "Bloqueada"
    license_label = LICENSES.get(source["license_status"], source["license_status"])
    if item and source["license_status"] == "approved":
        license_label = item["license"].replace("-", " ")
    release = f"{_number(item['row_count'])} filas · {_periods(item)}" if item else "—"
    name = f"[{source['product']}]({source['official_url']})"
    dimension = DIMENSIONS.get(source["source_id"], "—")
    return f"| {icon} | {name} | {source['institution']} | {dimension} | {stage} | {license_label} | {release} |"


def status_table(service: CatalogService) -> str:
    lines = [
        "| | Fuente | Institución | Dimensión | Etapa | Licencia | Release local |",
        "|:-:|---|---|---|---|---|---|",
        *(_status_row(source) for source in service.sources()),
        "",
        LEGEND,
    ]
    return "\n".join(lines)


def _provenance(item: dict[str, Any]) -> str:
    return (
        f"<sub>Fuente: {item['attribution']} · Licencia {item['license'].replace('-', ' ')} · "
        f"recuperado {item['retrieved_at'][:10]} · release `{item['version'][:8]}` · "
        f"[original]({item['source_url']})</sub>"
    )


def _reess_section(item: dict[str, Any], records: list[dict[str, Any]]) -> list[str]:
    periods = sorted({row["period"] for row in records})
    metrics: dict[str, dict[str, Any]] = {}
    for row in records:
        metric = metrics.setdefault(row["indicator_id"], {"name": row["name"], "unit": row["unit"], "values": {}})
        metric["values"][row["period"]] = row["original_value"]
    lines = [
        "### 💼 Empleo registrado en la seguridad social · Ecuador",
        "",
        "| Indicador | Unidad | " + " | ".join(periods) + " |",
        "|---|---|" + "---:|" * len(periods),
    ]
    for metric in metrics.values():
        values = " | ".join(metric["values"].get(period, "—") for period in periods)
        lines.append(f"| {metric['name']} | {metric['unit']} | {values} |")
    lines += [
        "",
        _provenance(item),
        "",
        "> [!NOTE]",
        "> Empleo y plazas no son la misma unidad: una persona puede ocupar varias plazas. "
        "El salario promedio es por plaza registrada; no es salario neto ni salario de una carrera.",
        "",
    ]
    return lines


def _offer_section(item: dict[str, Any], records: list[dict[str, Any]]) -> list[str]:
    modalities = Counter(row["modality"] for row in records)
    provinces = Counter(row["province"] for row in records)
    return [
        "### 🎓 Oferta académica de las IES",
        "",
        "| Corte | Filas | Instituciones | Denominaciones de carrera | Provincias | Cantones |",
        "|---|---:|---:|---:|---:|---:|",
        f"| {records[0]['period']} | {_number(len(records))} | "
        f"{_number(len({row['institution'] for row in records}))} | "
        f"{_number(len({row['career'] for row in records}))} | "
        f"{_number(len({row['province'] for row in records}))} | "
        f"{_number(len({(row['province'], row['canton']) for row in records}))} |",
        "",
        "- Modalidad: "
        + " · ".join(
            f"{name} {_number(count)}"
            for name, count in sorted(modalities.items(), key=lambda entry: (-entry[1], entry[0]))
        ),
        "- Provincias con más filas (describe oferta, no calidad): "
        + " · ".join(f"{name} {_number(count)}" for name, count in provinces.most_common(5)),
        "",
        _provenance(item),
        "",
    ]


def _restricted_section(item: dict[str, Any], product: str) -> list[str]:
    return [
        f"### 🔒 {product} · {item['attribution']}",
        "",
        f"Release validado con **{_number(item['row_count'])} filas** y corte **{_periods(item)}**. "
        "Las cifras derivadas no se publican en este README porque la licencia de la fuente todavía no permite "
        "redistribuirlas; se consultan en local con `uv run inti serve`.",
        "",
        *(f"- {limit}" for limit in item["limitations"]),
        "",
    ]


SECTIONS = {REESS_ID: _reess_section, OFFER_ID: _offer_section}


def summary(root: Path) -> str:
    public = CatalogService(root, public=True)
    local = CatalogService(root)
    published = {item["dataset_id"]: item for item in public.datasets()}
    products = {source.source_id: source.product for source in load_registry(root).sources}
    lines: list[str] = []
    for item in local.datasets():
        dataset_id = item["dataset_id"]
        if dataset_id in published and dataset_id in SECTIONS:
            lines += SECTIONS[dataset_id](published[dataset_id], public.records(dataset_id))
        else:
            lines += _restricted_section(item, products[dataset_id])
    if not lines:
        return "Sin datos locales. Ejecuta `uv run inti pipeline run` para generar los releases."
    updated = max(item["retrieved_at"] for item in local.datasets())[:10]
    lines.append(
        f"<sub>Datos recuperados por última vez el {updated}. Bloque generado con `uv run inti report` "
        "desde los releases; no es un ranking de carreras ni una recomendación.</sub>"
    )
    return "\n".join(lines).strip()


def _replace_block(text: str, start: str, end: str, content: str, label: str) -> str:
    if start not in text or end not in text:
        raise ValueError(f"README sin marcadores de {label}")
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    return before + start + "\n" + content + "\n" + end + after


def update_readme(root: Path) -> str:
    content = status_table(CatalogService(root))
    readme = root / "README.md"
    text = readme.read_text()
    text = _replace_block(text, START, END, content, "estado")
    text = _replace_block(text, SUMMARY_START, SUMMARY_END, summary(root), "resumen")
    atomic_write(readme, text.encode())
    return content
