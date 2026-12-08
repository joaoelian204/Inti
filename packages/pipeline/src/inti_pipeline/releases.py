import json
import re
from pathlib import Path
from typing import Any

from inti_pipeline.storage import digest

SAFE_ID = re.compile(r"^[a-z0-9_]+$")


def manifests(root: Path, public: bool = False) -> list[dict[str, Any]]:
    index = root / "data/gold/catalog.json"
    if not index.exists():
        return []
    items = json.loads(index.read_text())
    return [item for item in items if not public or item["public_eligible"]]


def manifest(root: Path, source_id: str, public: bool = False) -> dict[str, Any]:
    return next(item for item in manifests(root, public) if item["dataset_id"] == source_id)


def artifact_path(root: Path, item: dict[str, Any], format: str) -> Path:
    if format not in {"json", "csv", "parquet"}:
        raise ValueError("Formato no permitido")
    release = root / "data/gold" / item["dataset_id"] / item["version"]
    path = (release / f"data.{format}").resolve()
    if not path.is_relative_to((root / "data/gold").resolve()):
        raise ValueError("Ruta fuera de GOLD")
    if digest(path.read_bytes()) != item["hashes"][format]:
        raise ValueError("Artefacto GOLD alterado")
    return path


def rows(root: Path, item: dict[str, Any]) -> list[dict[str, Any]]:
    return json.loads(artifact_path(root, item, "json").read_text())
