import pytest
from inti_core.quality import Precision, suppression_reasons
from inti_pipeline.http import OfficialClient


def test_small_sample_is_suppressed_even_if_estimate_looks_precise():
    assert "Muestra insuficiente" in suppression_reasons(Precision(5, 1000, 1, True, True), 30, 0.15)


def test_survey_design_and_weights_are_required():
    reasons = suppression_reasons(Precision(500, 1000, 10, False, False), 30, 0.15)
    assert "Faltan ponderación o diseño muestral" in reasons


def test_nonfinite_or_imprecise_estimates_are_suppressed():
    assert suppression_reasons(Precision(500, float("nan"), 1, True, True), 30, 0.15)
    assert suppression_reasons(Precision(500, 10, 5, True, True), 30, 0.15)


@pytest.mark.parametrize(
    "url", ["http://www.ecuadorencifras.gob.ec/", "https://127.0.0.1/private", "file:///etc/passwd"]
)
def test_http_client_rejects_untrusted_or_insecure_targets(url):
    with pytest.raises(ValueError):
        OfficialClient().get(url)
