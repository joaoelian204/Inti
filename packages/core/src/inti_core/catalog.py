import tomllib
from dataclasses import dataclass
from pathlib import Path

from inti_core.domain.indicators import Indicator, PublicationStatus
from inti_core.domain.sources import Permission, Source, VerificationStage


@dataclass(frozen=True, slots=True)
class Registry:
    sources: tuple[Source, ...]
    indicators: tuple[Indicator, ...]

    def source(self, source_id: str) -> Source:
        for source in self.sources:
            if source.source_id == source_id:
                return source
        raise KeyError(source_id)


def load_registry(project_root: Path) -> Registry:
    sources = _load_sources(project_root / "config" / "data_sources.toml")
    indicators = _load_indicators(project_root / "config" / "indicators")
    source_ids = [source.source_id for source in sources]
    indicator_ids = [indicator.indicator_id for indicator in indicators]
    if len(source_ids) != len(set(source_ids)) or len(indicator_ids) != len(set(indicator_ids)):
        raise ValueError("Identificadores duplicados")
    for indicator in indicators:
        if not set(indicator.source_ids) <= set(source_ids):
            raise ValueError("Ficha con fuente desconocida")
    return Registry(sources=sources, indicators=indicators)


def _load_sources(path: Path) -> tuple[Source, ...]:
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    return tuple(
        Source(
            source_id=item["source_id"],
            institution=item["institution"],
            product=item["product"],
            official_url=item["official_url"],
            access_method=item["access_method"],
            format=item.get("format", "unknown"),
            verification_stage=VerificationStage(item["verification_stage"]),
            license_status=item["license_status"],
            raw_retention=Permission(item["raw_retention"]),
            redistribution=Permission(item["redistribution"]),
            coverage_start=item.get("coverage_start"),
            coverage_end=item.get("coverage_end"),
            notes=tuple(item.get("notes", [])),
        )
        for item in data["sources"]
    )


def _load_indicators(directory: Path) -> tuple[Indicator, ...]:
    indicators: list[Indicator] = []
    for path in sorted(directory.glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        indicators.append(
            Indicator(
                indicator_id=data["indicator_id"],
                name=data["name"],
                description=data["description"],
                question=data["question"],
                formula=data["formula"],
                unit=data["unit"],
                population_reference=data["population_reference"],
                unit_of_analysis=data["unit_of_analysis"],
                source_ids=tuple(data["source_ids"]),
                publication_status=PublicationStatus(data["publication_status"]),
                territorial_coverage=data["territorial_coverage"],
                limitations=tuple(data["limitations"]),
                allowed_interpretation=data["allowed_interpretation"],
                forbidden_interpretation=data["forbidden_interpretation"],
                version=data["version"],
            )
        )
    return tuple(indicators)
