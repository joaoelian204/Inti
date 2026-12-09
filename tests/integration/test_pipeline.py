import json
import shutil

import pytest
from fastapi.testclient import TestClient
from inti_api.app import create_app
from inti_pipeline.extract import load_receipt
from inti_pipeline.http import OfficialClient
from inti_pipeline.releases import manifests
from inti_pipeline.reporting import update_readme
from inti_pipeline.runner import run_source
from inti_sdk import IntiClient

from tests.conftest import PROJECT_ROOT

SYNTHETIC_HTML = b"""
<html><a href="https://creativecommons.org/licenses/by/4.0/">License</a>
<table><tr><td>Indicadores</td><td>Mar - 2026</td></tr>
<tr><td>Empleo registrado</td><td>1.000</td></tr>
<tr><td>Plazas de empleo registrado</td><td>1.200</td></tr>
<tr><td>Masa Salarial (USD) *</td><td>120.000</td></tr>
<tr><td>Salario promedio (USD)*</td><td>100,0</td></tr></table></html>
"""


@pytest.fixture
def project(tmp_path, monkeypatch):
    shutil.copytree(PROJECT_ROOT / "config", tmp_path / "config")
    (tmp_path / "inti.toml").write_text('[project]\nname="test"\n')
    (tmp_path / "uv.lock").write_text("test-lock")
    monkeypatch.setattr(OfficialClient, "get", lambda self, url: SYNTHETIC_HTML)
    return tmp_path


def test_pipeline_reproducible_and_artifacts_have_hashes(project):
    first = run_source(project, "inec_reess")
    second = run_source(project, "inec_reess", offline=True)
    assert first["status"] == second["status"] == "success"
    assert first["version"] == second["version"]
    assert len(list((project / "data/gold/inec_reess").iterdir())) == 1
    item = manifests(project)[0]
    assert item["row_count"] == 4
    assert item["status"] == "published"
    assert item["public_eligible"] is True
    assert set(item["hashes"]) == {"json", "csv", "parquet"}


def test_failed_refresh_preserves_previous_release(project, monkeypatch):
    assert run_source(project, "inec_reess")["status"] == "success"
    before = (project / "data/gold/catalog.json").read_bytes()
    monkeypatch.setattr(OfficialClient, "get", lambda self, url: SYNTHETIC_HTML.replace(b"1.000", b"s/d"))
    failure = run_source(project, "inec_reess")
    assert failure["status"] == "failed"
    assert (project / "data/gold/catalog.json").read_bytes() == before
    assert list((project / "data/runs").glob("*.json"))


def test_corrupted_raw_and_gold_fail_closed(project):
    run_source(project, "inec_reess")
    receipt = load_receipt(project, "inec_reess")
    (project / receipt["artifacts"][0]["path"]).write_bytes(b"altered")
    assert run_source(project, "inec_reess", offline=True)["status"] == "failed"
    item = manifests(project)[0]
    path = project / "data/gold/inec_reess" / item["version"] / "data.json"
    path.write_text("[]")
    with TestClient(create_app(project)) as client:
        assert client.get("/v1/series").status_code == 503


def test_readonly_api_pagination_download_and_sdk(project):
    run_source(project, "inec_reess")
    with TestClient(create_app(project)) as client:
        assert client.get("/v1/series?limit=2&offset=1").json()["total"] == 4
        assert len(client.get("/v1/series?limit=2&offset=1").json()["items"]) == 2
        assert client.get("/v1/series?limit=101").status_code == 422
        assert client.get("/v1/series?offset=-1").status_code == 422
        assert client.post("/v1/series").status_code == 405
        assert client.get("/v1/datasets/missing").status_code == 404
        for format in ("csv", "json", "parquet"):
            response = client.get(f"/v1/datasets/inec_reess/download/{format}")
            assert response.status_code == 200
            assert response.headers["x-checksum-sha256"]
        with IntiClient(transport=client._transport, base_url="http://testserver") as sdk:
            assert len(sdk.series()) == 4
            assert sdk.to_polars("inec_reess").height == 4


def test_report_updates_coverage_and_verified_data(project):
    run_source(project, "inec_reess")
    (project / "README.md").write_text(
        "# Prueba\n\n"
        "<!-- inti-status:start -->\n<!-- inti-status:end -->\n\n"
        "<!-- inti-summary:start -->\n<!-- inti-summary:end -->\n"
    )
    update_readme(project)
    text = (project / "README.md").read_text()
    assert "| ✅ | [Registro Estadístico de Empleo en la Seguridad Social]" in text
    assert "| 4 filas · 2026-03 |" in text
    assert "| 🔎 | [Base estadística de matrícula de UEP 2015-2023]" in text
    assert "Empleo registrado" in text
    assert "1.000" in text


def test_report_hides_figures_of_restricted_datasets(project):
    run_source(project, "inec_reess")
    path = project / "data/gold/catalog.json"
    items = json.loads(path.read_text())
    items[0]["public_eligible"] = False
    path.write_text(json.dumps(items))
    (project / "README.md").write_text(
        "<!-- inti-status:start -->\n<!-- inti-status:end -->\n<!-- inti-summary:start -->\n<!-- inti-summary:end -->\n"
    )
    update_readme(project)
    text = (project / "README.md").read_text()
    assert "| 🔒 | [Registro Estadístico de Empleo en la Seguridad Social]" in text
    assert "Release validado con **4 filas**" in text
    assert "1.000" not in text


def test_release_dictionary_documents_every_field(project):
    run_source(project, "inec_reess")
    dictionary = manifests(project)[0]["dictionary"]
    assert dictionary
    assert all(entry["description"] and entry["source_field"] for entry in dictionary)


def test_public_profile_excludes_unreviewed_license(project):
    run_source(project, "inec_reess")
    path = project / "data/gold/catalog.json"
    items = json.loads(path.read_text())
    items[0]["public_eligible"] = False
    path.write_text(json.dumps(items))
    with TestClient(create_app(project, public=True)) as client:
        assert client.get("/v1/datasets").json()["items"] == []
        assert client.get("/v1/series").json()["items"] == []
        assert client.get("/v1/datasets/inec_reess/download/json").status_code == 404
