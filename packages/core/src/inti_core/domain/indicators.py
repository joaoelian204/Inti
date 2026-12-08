from dataclasses import dataclass
from enum import StrEnum


class PublicationStatus(StrEnum):
    DRAFT = "draft"
    EXPERIMENTAL = "experimental"
    VALIDATED = "validated"
    PUBLISHED = "published"
    SUPPRESSED = "suppressed"


@dataclass(frozen=True, slots=True)
class Indicator:
    indicator_id: str
    name: str
    description: str
    question: str
    formula: str
    unit: str
    population_reference: str
    unit_of_analysis: str
    source_ids: tuple[str, ...]
    publication_status: PublicationStatus
    territorial_coverage: str
    limitations: tuple[str, ...]
    allowed_interpretation: str
    forbidden_interpretation: str
    version: str

    def publication_blockers(self, source_blockers: dict[str, tuple[str, ...]]) -> tuple[str, ...]:
        blockers: list[str] = []
        if self.publication_status is not PublicationStatus.PUBLISHED:
            blockers.append(f"indicador no publicado: {self.publication_status.value}")
        for source_id in self.source_ids:
            blockers.extend(
                f"{source_id}: {blocker}" for blocker in source_blockers.get(source_id, ("fuente no registrada",))
            )
        return tuple(blockers)
