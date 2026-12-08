import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from inti_pipeline.definitions import CKAN_URL, OFFER_ID, REESS_ID, REESS_URL
from inti_pipeline.http import OfficialClient
from inti_pipeline.storage import digest, retain, write_json


def extract(root: Path, source_id: str, client: OfficialClient) -> dict[str, Any]:
    if source_id == OFFER_ID:
        metadata = client.get(CKAN_URL)
        package = json.loads(metadata)["result"]
        if (
            package.get("license_id") != "cc-nc"
            or package.get("license_url", "").replace("http:", "https:")
            != "https://creativecommons.org/licenses/by-nc/2.0/"
        ):
            raise ValueError("Cambio de licencia SENESCYT; requiere revisión")
        resources = [r for r in package["resources"] if r["format"].upper() in {"XLSX", "PDF"}]
        if sum(r["format"].upper() == "XLSX" for r in resources) != 1 or len(resources) != 3:
            raise ValueError("Cambio en recursos de oferta: se esperaba XLSX, diccionario y metadatos")
        artifacts = [_artifact(root, source_id, CKAN_URL, metadata, ".json", "catalog")]
        for resource in resources:
            content = client.get(resource["url"])
            artifacts.append(
                _artifact(root, source_id, resource["url"], content, "." + resource["format"].lower(), resource["name"])
            )
        license_id = "CC-BY-NC-2.0"
    elif source_id == REESS_ID:
        from bs4 import BeautifulSoup

        content = client.get(REESS_URL)
        soup = BeautifulSoup(content, "html.parser")
        if not soup.find("a", href=lambda value: value and "creativecommons.org/licenses/by/4.0" in value):
            raise ValueError("No se encuentra licencia CC BY 4.0 en REESS")
        artifacts = [_artifact(root, source_id, REESS_URL, content, ".html", "Resumen REESS")]
        license_id = "CC-BY-4.0"
    else:
        raise ValueError("Fuente sin extractor validado")
    receipt = {
        "source_id": source_id,
        "retrieved_at": datetime.now(UTC).isoformat(),
        "license": license_id,
        "artifacts": artifacts,
    }
    receipt_id = digest(json.dumps(receipt, sort_keys=True).encode())
    write_json(root / "data/raw" / source_id / "receipts" / f"{receipt_id}.json", receipt)
    write_json(root / "data/raw" / source_id / "latest.json", receipt)
    return receipt


def _artifact(root: Path, source_id: str, url: str, content: bytes, suffix: str, name: str) -> dict[str, Any]:
    path = retain(root, source_id, content, suffix)
    return {
        "url": url,
        "sha256": digest(content),
        "path": str(path.relative_to(root)),
        "bytes": len(content),
        "name": name,
    }


def load_receipt(root: Path, source_id: str) -> dict[str, Any]:
    path = root / "data/raw" / source_id / "latest.json"
    if not path.exists():
        raise ValueError("No hay descarga previa; ejecuta pipeline sin --offline")
    receipt = json.loads(path.read_text())
    if receipt["source_id"] != source_id:
        raise ValueError("Recibo pertenece a otra fuente")
    for artifact in receipt["artifacts"]:
        file = (root / artifact["path"]).resolve()
        if not file.is_relative_to((root / "data/raw").resolve()) or digest(file.read_bytes()) != artifact["sha256"]:
            raise ValueError("Fallo de integridad RAW")
    return receipt
