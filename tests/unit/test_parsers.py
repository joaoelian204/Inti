from io import BytesIO

import pytest
from inti_pipeline.definitions import HEADERS
from inti_pipeline.offer import parse_offer
from inti_pipeline.reess import parse_number, parse_period, parse_reess
from inti_pipeline.validate import validate
from openpyxl import Workbook


def workbook(headers=HEADERS, status="VIGENTE"):
    book = Workbook()
    sheet = book.active
    sheet.title = "OFERTA"
    sheet.append(["Fuente sintética de prueba; corte al 05 de febrero de 2025."])
    sheet.append(list(headers))
    sheet.append(
        [
            "IES DE PRUEBA",
            "UNIVERSIDAD",
            "PÚBLICA",
            "SOFTWARE DE PRUEBA",
            "CIENCIAS",
            "TERCER NIVEL O PREGRADO",
            "PRESENCIAL",
            "PICHINCHA",
            "QUITO",
            status,
        ]
    )
    buffer = BytesIO()
    book.save(buffer)
    return buffer.getvalue()


def test_original_names_and_evidence_survive_transformation():
    rows, period = parse_offer(workbook())
    assert rows[0]["career"] == "SOFTWARE DE PRUEBA"
    assert rows[0]["source_row"] == 3
    assert period == "2025-02-05"
    assert validate("senescyt_oferta_ies", rows)["passed"]


def test_changed_schema_is_rejected():
    with pytest.raises(ValueError):
        parse_offer(workbook(headers=(*HEADERS[:-1], "OTRO")))


def test_new_status_requires_review():
    rows, _ = parse_offer(workbook(status="DESCONOCIDO"))
    with pytest.raises(ValueError, match="dominio"):
        validate("senescyt_oferta_ies", rows)


def test_duplicates_are_not_silently_removed():
    rows, _ = parse_offer(workbook())
    with pytest.raises(ValueError, match="Duplicados"):
        validate("senescyt_oferta_ies", rows + rows)


@pytest.mark.parametrize(
    ("original", "expected"), [("3’391.324", 3391324), ("842,5", 842.5), ("2.608’777.366", 2608777366)]
)
def test_official_numeric_separators(original, expected):
    assert parse_number(original) == expected


@pytest.mark.parametrize("invalid", ["", "-", "s/d", "NaN", "-2"])
def test_missing_or_invalid_number_is_not_zero(invalid):
    with pytest.raises(ValueError):
        parse_number(invalid)


def test_monthly_period_and_missing_table():
    assert parse_period("Mar – 2026") == "2026-03"
    with pytest.raises(ValueError):
        parse_reess(b"<html>Error de origen</html>")
