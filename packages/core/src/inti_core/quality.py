import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Precision:
    sample_size: int
    estimate: float
    standard_error: float
    weighted: bool
    design_accounted: bool


def suppression_reasons(precision: Precision, minimum_sample: int, maximum_cv: float) -> tuple[str, ...]:
    reasons = []
    if minimum_sample < 1 or maximum_cv <= 0:
        raise ValueError("Umbrales inválidos")
    if not precision.weighted or not precision.design_accounted:
        reasons.append("Faltan ponderación o diseño muestral")
    if precision.sample_size < minimum_sample:
        reasons.append("Muestra insuficiente")
    if not all(math.isfinite(x) for x in (precision.estimate, precision.standard_error)):
        reasons.append("Estimación o error no finito")
    elif precision.standard_error < 0 or precision.estimate <= 0:
        reasons.append("Precisión no evaluable")
    elif precision.standard_error / abs(precision.estimate) > maximum_cv:
        reasons.append("Coeficiente de variación excesivo")
    return tuple(reasons)
