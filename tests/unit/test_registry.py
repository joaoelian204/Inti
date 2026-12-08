from inti_core import Permission, VerificationStage, load_registry

from tests.conftest import PROJECT_ROOT


def test_registry_loads_documented_sources() -> None:
    registry = load_registry(PROJECT_ROOT)
    assert len(registry.sources) == 9
    assert len(registry.indicators) == 1
    assert registry.source("senescyt_oferta_ies").verification_stage is VerificationStage.VALIDATED
    assert registry.source("inec_reess").verification_stage is VerificationStage.PUBLISHED
    pending = {source.source_id for source in registry.sources} - {"senescyt_oferta_ies", "inec_reess"}
    assert all(registry.source(source_id).verification_stage is VerificationStage.IDENTIFIED for source_id in pending)


def test_registry_publication_decisions_match_documented_licenses() -> None:
    registry = load_registry(PROJECT_ROOT)
    assert registry.source("senescyt_oferta_ies").publication_blockers()
    assert registry.source("inec_reess").publication_blockers() == ()


def test_unresolved_permissions_block_raw_retention_and_redistribution() -> None:
    registry = load_registry(PROJECT_ROOT)
    source = registry.source("senescyt_matricula_uep")
    assert source.raw_retention is Permission.UNKNOWN
    assert source.redistribution is Permission.UNKNOWN
    assert not source.may_retain_raw
    assert not source.may_redistribute
    assert source.publication_blockers()


def test_indicator_preserves_software_denominations_limit() -> None:
    registry = load_registry(PROJECT_ROOT)
    indicator = registry.indicators[0]
    assert "No mezcla automáticamente" in indicator.limitations[2]
    assert indicator.publication_blockers(
        {"epn_rendicion_2023": registry.source("epn_rendicion_2023").publication_blockers()}
    )
