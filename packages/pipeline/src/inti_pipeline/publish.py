import json
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import polars as pl
from inti_core import load_registry

from inti_pipeline.definitions import FIELD_DEFINITIONS, LABOR_LIMITS, OFFER_ID, OFFER_LIMITS, SOURCE_URLS
from inti_pipeline.releases import artifact_path, manifests
from inti_pipeline.storage import digest, write_json


def fingerprint(root: Path) -> str:
    paths = sorted(
        path
        for folder in ("packages", "config")
        for path in (root / folder).rglob("*")
        if path.is_file() and path.suffix in {".py", ".toml"}
    )
    paths += [root / "uv.lock"]
    return digest(b"".join(str(p.relative_to(root)).encode() + p.read_bytes() for p in paths))


def build_release(
    root: Path, receipt: dict[str, Any], records: list[dict[str, Any]], quality: dict[str, Any]
) -> dict[str, Any]:
    source_id = receipt["source_id"]
    pipeline_hash = fingerprint(root)
    inputs = [item["sha256"] for item in receipt["artifacts"]]
    version = digest(json.dumps([inputs, pipeline_hash], sort_keys=True).encode())[:24]
    destination = root / "data/gold" / source_id / version
    public_eligible = not load_registry(root).source(source_id).publication_blockers()
    if (destination / "manifest.json").exists():
        item = json.loads((destination / "manifest.json").read_text())
        for format in ("json", "csv", "parquet"):
            artifact_path(root, item, format)
    else:
        item = _write_release(destination, receipt, records, quality, pipeline_hash, version, public_eligible)
    index = [existing for existing in manifests(root) if existing["dataset_id"] != source_id]
    write_json(root / "data/gold/catalog.json", sorted([*index, item], key=lambda entry: entry["dataset_id"]))
    return item


def _write_release(
    destination: Path,
    receipt: dict[str, Any],
    records: list[dict[str, Any]],
    quality: dict[str, Any],
    code: str,
    version: str,
    public_eligible: bool,
) -> dict[str, Any]:
    source_id = receipt["source_id"]
    educational = source_id == OFFER_ID
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        staging = Path(temp) / "release"
        staging.mkdir()
        frame = pl.DataFrame(records)
        frame.write_parquet(staging / "data.parquet", compression="zstd")
        frame.write_csv(staging / "data.csv")
        write_json(staging / "data.json", records)
        definitions = FIELD_DEFINITIONS[source_id]
        missing = set(frame.columns) - set(definitions)
        if missing:
            raise ValueError(f"Campos sin definición en el diccionario: {sorted(missing)}")
        dictionary = [
            {
                "field": name,
                "type": str(dtype),
                "source_field": definitions[name][0],
                "description": definitions[name][1],
            }
            for name, dtype in frame.schema.items()
        ]
        write_json(staging / "dictionary.json", dictionary)
        item = {
            "dataset_id": source_id,
            "version": version,
            "status": "published" if public_eligible else "validated_local",
            "public_eligible": public_eligible,
            "row_count": len(records),
            "periods": sorted({r["period"] for r in records}),
            "source_url": SOURCE_URLS[source_id],
            "retrieved_at": receipt["retrieved_at"],
            "created_at": datetime.now(UTC).isoformat(),
            "license": receipt["license"],
            "license_url": "https://creativecommons.org/licenses/by-nc/2.0/"
            if educational
            else "https://creativecommons.org/licenses/by/4.0/",
            "attribution": "SENESCYT / SNIESE" if educational else "INEC / REESS",
            "unit": "fila de oferta académica" if educational else "observación de indicador nacional por mes",
            "coverage": "IES incluidas en el corte oficial" if educational else "Ecuador nacional",
            "limitations": OFFER_LIMITS if educational else LABOR_LIMITS,
            "kind": "official_transcription",
            "methodology_id": source_id,
            "transformations": [
                "Conservación de etiquetas originales",
                "Identificación de corte y filas",
                "Exportación JSON/CSV/Parquet",
            ],
            "pipeline_hash": code,
            "artifacts": receipt["artifacts"],
            "quality": quality,
            "dictionary": dictionary,
            "hashes": {ext: digest((staging / f"data.{ext}").read_bytes()) for ext in ("json", "csv", "parquet")},
        }
        write_json(staging / "manifest.json", item)
        staging.rename(destination)
    return item
