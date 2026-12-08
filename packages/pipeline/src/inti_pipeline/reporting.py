from pathlib import Path

from inti_pipeline.catalog_service import CatalogService
from inti_pipeline.storage import atomic_write

START = "<!-- inti-status:start -->"
END = "<!-- inti-status:end -->"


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
            f"| {source['source_id']} | {state} | {item['row_count'] if item else '—'} | {', '.join(item['periods']) if item else '—'} |"
        )
    content = "\n".join(lines)
    readme = root / "README.md"
    text = readme.read_text()
    if START not in text or END not in text:
        raise ValueError("README sin marcadores de estado")
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    atomic_write(readme, (before + START + "\n" + content + "\n" + END + after).encode())
    return content
