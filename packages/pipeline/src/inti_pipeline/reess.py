import re
from decimal import Decimal
from typing import Any

from bs4 import BeautifulSoup

from inti_pipeline.definitions import METRICS

MONTHS = {
    "Ene": "01",
    "Feb": "02",
    "Mar": "03",
    "Abr": "04",
    "May": "05",
    "Jun": "06",
    "Jul": "07",
    "Ago": "08",
    "Sep": "09",
    "Oct": "10",
    "Nov": "11",
    "Dic": "12",
}


def parse_period(label: str) -> str:
    match = re.fullmatch(r"([A-Za-z]{3})\s*[–—-]\s*(\d{4})", label.strip())
    if not match or match[1].title() not in MONTHS:
        raise ValueError(f"Periodo no reconocido: {label}")
    return f"{match[2]}-{MONTHS[match[1].title()]}"


def parse_number(value: str) -> float:
    cleaned = value.replace("’", "").replace("'", "").replace(".", "").replace(",", ".").strip()
    if not re.fullmatch(r"\d+(\.\d+)?", cleaned):
        raise ValueError(f"Valor no numérico o ausente: {value}")
    return float(Decimal(cleaned))


def parse_reess(content: bytes) -> list[dict[str, Any]]:
    soup = BeautifulSoup(content, "html.parser")
    tables = [
        t for t in soup.find_all("table") if "Empleo registrado" in t.get_text() and "Indicadores" in t.get_text()
    ]
    if len(tables) != 1:
        raise ValueError("Tabla resumen REESS ausente o ambigua")
    rows = [
        [cell.get_text(" ", strip=True) for cell in tr.find_all(["td", "th"], recursive=False)]
        for tr in tables[0].find_all("tr")
    ]
    header_index = next((i for i, row in enumerate(rows) if row and row[0] == "Indicadores"), None)
    if header_index is None:
        raise ValueError("Cabecera REESS ausente")
    periods = [parse_period(value) for value in rows[header_index][1:]]
    if len(set(periods)) != len(periods):
        raise ValueError("Periodos REESS duplicados")
    records = []
    found = set()
    for row in rows[header_index + 1 :]:
        if not row:
            continue
        label = row[0].replace("*", "").strip()
        if label not in METRICS:
            continue
        if label in found or len(row) != len(periods) + 1:
            raise ValueError("Estructura REESS modificada")
        found.add(label)
        metric, name, unit = METRICS[label]
        for period, original in zip(periods, row[1:], strict=True):
            records.append(
                {
                    "indicator_id": metric,
                    "name": name,
                    "period": period,
                    "value": parse_number(original),
                    "unit": unit,
                    "territory": "Ecuador",
                    "original_value": original,
                    "evidence_label": row[0],
                }
            )
    if found != set(METRICS):
        raise ValueError("Indicadores esperados ausentes")
    return records
