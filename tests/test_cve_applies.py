from cve4u.affected_product import AffectedProduct
from cve4u.cve import CVE, Applicability
from cve4u.software import Software
from cve4u.target_knowledge import TargetKnowledge
from cve4u.version import Version


def _make_cve(*products: Software) -> CVE:
    return CVE(
        id="CVE-2024-0001",
        description="Test vulnerability",
        affected=tuple(AffectedProduct(software=p) for p in products),
    )


def test_applies_to_returns_no_when_product_does_not_match() -> None:
    cve = _make_cve(Software(vendor="apache", product="http_server"))
    clue = TargetKnowledge(
        software=Software(vendor="nginx", product="nginx"),
        version=Version(text="1.24.0"),
    )
    assert cve.applies_to(clue) == Applicability.NO


def test_applies_to_returns_possible_when_product_unknown() -> None:
    cve = _make_cve(Software(vendor="apache", product="http_server"))
    clue = TargetKnowledge(software=None, version=Version(text="2.4.50"))
    assert cve.applies_to(clue) == Applicability.POSSIBLE


def test_applies_to_returns_possible_when_product_matches_without_version() -> None:
    software = Software(vendor="apache", product="http_server")
    cve = _make_cve(software)
    clue = TargetKnowledge(software=software, version=None)
    assert cve.applies_to(clue) == Applicability.POSSIBLE


def test_applies_to_returns_possible_when_product_matches_with_version() -> None:
    software = Software(vendor="apache", product="http_server")
    cve = _make_cve(software)
    clue = TargetKnowledge(software=software, version=Version(text="2.4.50"))
    assert cve.applies_to(clue) == Applicability.POSSIBLE
