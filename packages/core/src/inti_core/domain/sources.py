from dataclasses import dataclass
from enum import StrEnum


class VerificationStage(StrEnum):
    IDENTIFIED = "identified"
    DOWNLOADED = "downloaded"
    INSPECTED = "inspected"
    VALIDATED = "validated"
    PUBLISHED = "published"
    DISCONTINUED = "discontinued"


class Permission(StrEnum):
    ALLOWED = "allowed"
    METADATA_ONLY = "metadata_only"
    PROHIBITED = "prohibited"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class Source:
    source_id: str
    institution: str
    product: str
    official_url: str
    access_method: str
    format: str
    verification_stage: VerificationStage
    license_status: str
    raw_retention: Permission
    redistribution: Permission
    coverage_start: str | None
    coverage_end: str | None
    notes: tuple[str, ...]

    @property
    def may_retain_raw(self) -> bool:
        return self.raw_retention is Permission.ALLOWED

    @property
    def may_redistribute(self) -> bool:
        return self.redistribution is Permission.ALLOWED

    def publication_blockers(self) -> tuple[str, ...]:
        blockers: list[str] = []
        if self.verification_stage is not VerificationStage.PUBLISHED:
            blockers.append(f"verificación incompleta: {self.verification_stage.value}")
        if self.license_status != "approved":
            blockers.append(f"licencia no aprobada: {self.license_status}")
        if not self.may_redistribute:
            blockers.append(f"redistribución no permitida: {self.redistribution.value}")
        return tuple(blockers)
