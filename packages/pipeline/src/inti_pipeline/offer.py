import json
import re
from io import BytesIO
from pathlib import Path
from typing import Any

from openpyxl import load_workbook
from pypdf import PdfReader

from inti_pipeline.definitions import FIELDS, HEADERS
from inti_pipeline.storage import digest

MONTHS = {
    "enero": "01",
    "febrero": "02",
    "marzo": "03",
    "abril": "04",
    "mayo": "05",
    "junio": "06",
    "julio": "07",
    "agosto": "08",
    "septiembre": "09",
    "octubre": "10",
    "noviembre": "11",
    "diciembre": "12",
}


def parse_offer(content: bytes) -> tuple[list[dict[str, Any]], str]:
    book = load_workbook(BytesIO(content), read_only=True, data_only=True)
    try:
        sheet = book["OFERTA"]
        rows = iter(enumerate(sheet.iter_rows(values_only=True), 1))
        preamble = []
        for number, row in rows:
            if tuple(row) == HEADERS:
                break
            preamble.append(" ".join(str(v) for v in row if v is not None))
            if number > 30:
                raise ValueError("Esquema de oferta no reconocido")
        else:
            raise ValueError("Cabecera de oferta ausente")
        match = re.search(r"corte al (\d{1,2}) de (\w+) de (\d{4})", " ".join(preamble), re.I)
        if not match or match[2].lower() not in MONTHS:
            raise ValueError("Fecha de corte no identificada")
        period = f"{match[3]}-{MONTHS[match[2].lower()]}-{int(match[1]):02d}"
        result = []
        for number, row in rows:
            if not any(value is not None for value in row):
                continue
            if len(row) != len(HEADERS) or any(not isinstance(value, str) or not value.strip() for value in row):
                raise ValueError(f"Fila {number}: contrato de texto completo incumplido")
            record = dict(zip(FIELDS, row, strict=True))
            record.update(
                record_id=digest(json.dumps(row, ensure_ascii=False).encode())[:20], source_row=number, period=period
            )
            result.append(record)
        if not result:
            raise ValueError("Oferta vacía")
        return result, period
    finally:
        book.close()


def inspect_documents(root: Path, receipt: dict[str, Any]) -> dict[str, str]:
    texts = {}
    for artifact in receipt["artifacts"]:
        if artifact["path"].endswith(".pdf"):
            reader = PdfReader(root / artifact["path"])
            texts[artifact["name"]] = "\n".join(page.extract_text() or "" for page in reader.pages)
    if len(texts) != 2 or not any(all(field in text for field in HEADERS) for text in texts.values()):
        raise ValueError("Diccionario PDF no confirma las columnas de oferta")
    if not any("CC-BY-4.0" in text for text in texts.values()):
        raise ValueError("Perfil de metadatos cambió; revisar licencia")
    return texts
