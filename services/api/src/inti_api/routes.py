from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import FileResponse
from inti_pipeline.catalog_service import CatalogService
from inti_pipeline.definitions import REESS_ID
from inti_pipeline.releases import artifact_path

Limit = Annotated[int, Query(ge=1, le=100)]
Offset = Annotated[int, Query(ge=0, le=1000000)]
Search = Annotated[str, Query(max_length=150)]


def page(items: list[dict[str, Any]], limit: int, offset: int) -> dict[str, Any]:
    return {"items": items[offset : offset + limit], "total": len(items), "limit": limit, "offset": offset}


def create_router(service: CatalogService) -> APIRouter:
    router = APIRouter(prefix="/v1")

    @router.get("/sources")
    def sources(limit: Limit = 25, offset: Offset = 0) -> dict[str, Any]:
        return page(service.sources(), limit, offset)

    @router.get("/sources/{source_id}")
    def source(source_id: str) -> dict[str, Any]:
        return _find(service.sources(), "source_id", source_id)

    @router.get("/datasets")
    def datasets(limit: Limit = 25, offset: Offset = 0) -> dict[str, Any]:
        return page(service.datasets(), limit, offset)

    @router.get("/datasets/{dataset_id}")
    def dataset(dataset_id: str) -> dict[str, Any]:
        return _find(service.datasets(), "dataset_id", dataset_id)

    @router.get("/datasets/{dataset_id}/download/{format}")
    def download(dataset_id: str, format: Literal["csv", "json", "parquet"]) -> FileResponse:
        item = dataset(dataset_id)
        path = artifact_path(service.root, item, format)
        return FileResponse(
            path,
            filename=f"{dataset_id}-{item['version']}.{format}",
            headers={"X-Checksum-SHA256": item["hashes"][format], "X-Data-License": item["license"]},
        )

    @router.get("/careers/facets")
    def facets() -> dict[str, list[str]]:
        return service.facets()

    @router.get("/careers")
    def careers(
        q: Search = "",
        province: Search = "",
        modality: Search = "",
        level: Search = "",
        status: Search = "",
        limit: Limit = 25,
        offset: Offset = 0,
    ) -> dict[str, Any]:
        return page(service.careers(q, province=province, modality=modality, level=level, status=status), limit, offset)

    @router.get("/careers/{record_id}")
    def career(record_id: str) -> dict[str, Any]:
        return _find(service.careers(), "record_id", record_id)

    @router.get("/institutions")
    def institutions(limit: Limit = 25, offset: Offset = 0) -> dict[str, Any]:
        return page(service.institutions(), limit, offset)

    @router.get("/territories")
    def territories(limit: Limit = 25, offset: Offset = 0) -> dict[str, Any]:
        return page(service.territories(), limit, offset)

    @router.get("/series")
    def series(indicator_id: Search = "", limit: Limit = 25, offset: Offset = 0) -> dict[str, Any]:
        items = [row for row in service.records(REESS_ID) if not indicator_id or row["indicator_id"] == indicator_id]
        return page(items, limit, offset)

    @router.get("/indicators")
    def indicators(limit: Limit = 25, offset: Offset = 0) -> dict[str, Any]:
        unique = {
            row["indicator_id"]: {
                "indicator_id": row["indicator_id"],
                "name": row["name"],
                "unit": row["unit"],
                "methodology_id": REESS_ID,
                "kind": "official_transcription",
            }
            for row in service.records(REESS_ID)
        }
        return page(list(unique.values()), limit, offset)

    @router.get("/methodologies")
    def methodologies(limit: Limit = 25, offset: Offset = 0) -> dict[str, Any]:
        return page(service.datasets(), limit, offset)

    @router.get("/methodologies/{methodology_id}")
    def methodology(methodology_id: str) -> dict[str, Any]:
        return dataset(methodology_id)

    return router


def _find(items: list[dict[str, Any]], key: str, value: str) -> dict[str, Any]:
    item = next((item for item in items if item[key] == value), None)
    if item is None:
        raise HTTPException(404, "Recurso no disponible en este perfil")
    return item
