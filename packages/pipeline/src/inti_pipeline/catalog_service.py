import json
import unicodedata
from dataclasses import asdict
from pathlib import Path
from typing import Any

from inti_core import load_registry

from inti_pipeline.definitions import OFFER_ID
from inti_pipeline.releases import manifest, manifests, rows
from inti_pipeline.storage import digest


def normalize(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text.casefold()) if not unicodedata.combining(c))


class CatalogService:
    def __init__(self, root: Path, public: bool = False) -> None:
        self.root = root
        self.public = public

    def datasets(self) -> list[dict[str, Any]]:
        return manifests(self.root, self.public)

    def records(self, dataset_id: str) -> list[dict[str, Any]]:
        try:
            item = manifest(self.root, dataset_id, self.public)
        except StopIteration:
            return []
        return rows(self.root, item)

    def careers(self, query: str = "", **filters: str | None) -> list[dict[str, Any]]:
        result = self.records(OFFER_ID)
        if query:
            term = normalize(query)
            result = [r for r in result if term in normalize(r["career"] + " " + r["institution"])]
        active = {key: normalize(str(value)) for key, value in filters.items() if value}
        return [r for r in result if all(normalize(str(r.get(key, ""))) == value for key, value in active.items())]

    def facets(self) -> dict[str, list[str]]:
        records = self.records(OFFER_ID)
        return {key: sorted({r[key] for r in records}) for key in ("province", "modality", "level", "status", "field")}

    def institutions(self) -> list[dict[str, Any]]:
        grouped: dict[str, dict[str, Any]] = {}
        for row in self.records(OFFER_ID):
            name = row["institution"]
            item = grouped.setdefault(
                name,
                {
                    "institution_id": digest(name.encode())[:20],
                    "name": name,
                    "institution_type": row["institution_type"],
                    "offer_rows": 0,
                },
            )
            item["offer_rows"] += 1
        return sorted(grouped.values(), key=lambda item: item["name"])

    def territories(self) -> list[dict[str, Any]]:
        values: dict[tuple[str, str], int] = {}
        for row in self.records(OFFER_ID):
            key = (row["province"], row["canton"])
            values[key] = values.get(key, 0) + 1
        return [
            {"province": province, "canton": canton, "offer_rows": count}
            for (province, canton), count in sorted(values.items())
        ]

    def sources(self) -> list[dict[str, Any]]:
        datasets = {item["dataset_id"]: item for item in self.datasets()}
        result = []
        for source in load_registry(self.root).sources:
            row = asdict(source)
            item = datasets.get(source.source_id)
            row["dataset"] = item
            row["connector_status"] = (
                "implemented" if source.source_id in {"senescyt_oferta_ies", "inec_reess"} else "pending"
            )
            report = self.root / "data/runs/latest" / f"{source.source_id}.json"
            row["last_run"] = json.loads(report.read_text()) if report.exists() else None
            result.append(row)
        return result
