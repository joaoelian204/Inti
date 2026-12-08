from pathlib import Path

from inti_pipeline.catalog_service import CatalogService

ROWS = [
    {
        "career": "INGENIERIA EN SOFTWARE",
        "institution": "UNIVERSIDAD DE PRUEBA",
        "province": "MANABÍ",
        "modality": "PRESENCIAL",
        "level": "TERCER NIVEL O PREGRADO",
        "status": "VIGENTE",
    }
]


def service(monkeypatch) -> CatalogService:
    catalog = CatalogService(Path())
    monkeypatch.setattr(catalog, "records", lambda _: ROWS)
    return catalog


def test_filters_ignore_accents_and_case(monkeypatch):
    catalog = service(monkeypatch)
    assert catalog.careers(province="MANABI") == ROWS
    assert catalog.careers(province="manabí") == ROWS
    assert catalog.careers(province="PICHINCHA") == []


def test_query_ignores_accents_and_combines_with_filters(monkeypatch):
    catalog = service(monkeypatch)
    assert catalog.careers("software", province="MANABI") == ROWS
    assert catalog.careers("software", province="PICHINCHA") == []
