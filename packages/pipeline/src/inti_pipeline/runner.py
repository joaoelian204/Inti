import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

from inti_core import load_registry

from inti_pipeline.definitions import OFFER_ID, REESS_ID
from inti_pipeline.extract import extract, load_receipt
from inti_pipeline.http import OfficialClient
from inti_pipeline.locking import pipeline_lock
from inti_pipeline.offer import inspect_documents, parse_offer
from inti_pipeline.publish import build_release, fingerprint
from inti_pipeline.reess import parse_reess
from inti_pipeline.releases import manifests
from inti_pipeline.storage import digest, write_json
from inti_pipeline.validate import validate


def run_source(root: Path, source_id: str, offline: bool = False) -> dict[str, Any]:
    with pipeline_lock(root):
        return _run_source(root, source_id, offline)


def _run_source(root: Path, source_id: str, offline: bool = False) -> dict[str, Any]:
    run_id = str(uuid4())
    report: dict[str, Any] = {
        "run_id": run_id,
        "source_id": source_id,
        "started_at": datetime.now(UTC).isoformat(),
        "offline": offline,
        "status": "failed",
    }
    try:
        if source_id not in {OFFER_ID, REESS_ID}:
            raise ValueError("Extractor todavía no validado para esta fuente")
        if not load_registry(root).source(source_id).may_retain_raw:
            raise ValueError("La fuente no autoriza la retención de archivos originales")
        receipt = load_receipt(root, source_id) if offline else extract(root, source_id, OfficialClient())
        report["stage"] = "downloaded"
        if source_id == OFFER_ID:
            documents = inspect_documents(root, receipt)
            artifact = next(a for a in receipt["artifacts"] if a["path"].endswith(".xlsx"))
            records, _ = parse_offer((root / artifact["path"]).read_bytes())
        else:
            documents = {}
            records = parse_reess((root / receipt["artifacts"][0]["path"]).read_bytes())
        report["stage"] = "inspected"
        version = digest(json.dumps([a["sha256"] for a in receipt["artifacts"]]).encode())[:24]
        write_json(root / "data/staging" / source_id / version / "records.json", records)
        write_json(root / "data/staging" / source_id / version / "documents.json", documents)
        previous = next((i for i in manifests(root) if i["dataset_id"] == source_id), None)
        quality = validate(source_id, records, previous)
        code = fingerprint(root)
        write_json(root / "data/silver" / source_id / version / code / "records.json", records)
        write_json(root / "data/silver" / source_id / version / code / "quality.json", quality)
        item = build_release(root, receipt, records, quality)
        report.update(status="success", stage=item["status"], version=item["version"], row_count=len(records))
    except Exception as error:
        report["error"] = f"{type(error).__name__}: {error}"
    report["finished_at"] = datetime.now(UTC).isoformat()
    write_json(root / "data/runs" / f"{run_id}.json", report)
    write_json(root / "data/runs/latest" / f"{source_id}.json", report)
    return report
