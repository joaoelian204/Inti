import json
from io import BytesIO
from pathlib import Path

from bs4 import BeautifulSoup
from inti_core import load_registry
from inti_pipeline.http import OfficialClient
from inti_pipeline.storage import retain
from openpyxl import load_workbook
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
SLUGS = {
    "senescyt_oferta_ies": "base-de-datos-de-oferta-academica-de-ies",
    "senescyt_matricula_uep": "base-de-datos-de-matricula-de-uep-ano-2021",
}


def inspect() -> None:
    client = OfficialClient()
    registry = load_registry(ROOT)
    for source_id, slug in SLUGS.items():
        may_retain = registry.source(source_id).may_retain_raw
        payload = client.get(f"https://www.datosabiertos.gob.ec/api/3/action/package_show?id={slug}")
        package = json.loads(payload)["result"]
        if (
            package["license_id"] != "cc-nc"
            or package["license_url"].removeprefix("http:").removeprefix("https:")
            != "//creativecommons.org/licenses/by-nc/2.0/"
        ):
            raise ValueError("Cambio de licencia requiere revisión")
        if may_retain:
            retain(ROOT, source_id, payload, ".json")
        else:
            print("Retención RAW no autorizada; inspección solo en memoria", flush=True)
        print(source_id, package["license_url"], flush=True)
        for resource in package["resources"]:
            url = resource["url"]
            if "cloud-pro" in url:
                print("Recurso externo pendiente", url, flush=True)
                continue
            content = client.get(url)
            extension = "." + resource["format"].lower()
            if may_retain:
                path = retain(ROOT, source_id, content, extension)
                print(path.name, len(content), flush=True)
            else:
                print("Recurso inspeccionado sin retención", resource["name"], len(content), flush=True)
            if extension == ".pdf":
                print("\n".join(page.extract_text() for page in PdfReader(BytesIO(content)).pages), flush=True)
            if extension == ".xlsx":
                book = load_workbook(BytesIO(content), read_only=True, data_only=True)
                for sheet in book:
                    print("SHEET", sheet.title, sheet.max_row, sheet.max_column, flush=True)
                    for row in list(sheet.iter_rows(values_only=True))[:6]:
                        print(row, flush=True)
                book.close()
    url = "https://www.ecuadorencifras.gob.ec/registro-empleo-seguridad-social/"
    content = client.get(url)
    soup = BeautifulSoup(content, "html.parser")
    if not soup.find("a", href=lambda value: value and "creativecommons.org/licenses/by/4.0" in value):
        raise ValueError("No se encuentra licencia CC BY 4.0 de INEC")
    if registry.source("inec_reess").may_retain_raw:
        retain(ROOT, "inec_reess", content, ".html")
    for table in soup.find_all("table"):
        if "Empleo registrado" in table.get_text():
            print(table.get_text(" | ", strip=True), flush=True)


if __name__ == "__main__":
    inspect()
