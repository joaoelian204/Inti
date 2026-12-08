import hashlib
from io import BytesIO
from pathlib import Path
from typing import Any, Literal

import httpx


class IntiClient:
    def __init__(
        self, base_url: str = "http://127.0.0.1:8010", timeout: float = 30, transport: httpx.BaseTransport | None = None
    ) -> None:
        self._client = httpx.Client(base_url=base_url.rstrip("/"), timeout=timeout, transport=transport)

    def _get(self, path: str, **params: Any) -> Any:
        response = self._client.get(path, params=params)
        response.raise_for_status()
        return response.json()

    def sources(self) -> list[dict[str, Any]]:
        return self._get("/v1/sources", limit=100)["items"]

    def datasets(self) -> list[dict[str, Any]]:
        return self._get("/v1/datasets", limit=100)["items"]

    def indicators(self) -> list[dict[str, Any]]:
        return self._get("/v1/indicators", limit=100)["items"]

    def careers(self, query: str = "", **filters: Any) -> dict[str, Any]:
        return self._get("/v1/careers", q=query, **filters)

    def series(self, indicator_id: str = "") -> list[dict[str, Any]]:
        return self._get("/v1/series", indicator_id=indicator_id, limit=100)["items"]

    def download(self, dataset_id: str, format: Literal["parquet", "csv", "json"] = "parquet") -> bytes:
        if not dataset_id.replace("_", "").isalnum():
            raise ValueError("Identificador inválido")
        metadata = self._get(f"/v1/datasets/{dataset_id}")
        response = self._client.get(f"/v1/datasets/{dataset_id}/download/{format}")
        response.raise_for_status()
        if hashlib.sha256(response.content).hexdigest() != metadata["hashes"][format]:
            raise ValueError("Checksum del dataset incorrecto")
        return response.content

    def to_polars(self, dataset_id: str):
        import polars as pl

        return pl.read_parquet(BytesIO(self.download(dataset_id)))

    def to_pandas(self, dataset_id: str):
        return self.to_polars(dataset_id).to_pandas()

    def export(self, dataset_id: str, path: Path, format: Literal["parquet", "csv", "json"] = "parquet") -> None:
        content = self.download(dataset_id, format)
        with path.open("xb") as target:
            target.write(content)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "IntiClient":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
