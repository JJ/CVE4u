from cve4u.affected_product import AffectedProduct
from cve4u.applicability import Applicability, applies_to
from cve4u.cve import CVE
from cve4u.software import Software
from cve4u.status import Status
from cve4u.target_knowledge import TargetKnowledge
from cve4u.version import Version
from cve4u.version_range import VersionRange


def _make_cve(*affected: AffectedProduct) -> CVE:
    return CVE(
        id="CVE-2024-0001",
        description="Test vulnerability",
        affected=affected,
    )


def test_applies_to_returns_no_when_product_does_not_match() -> None:
    cve = _make_cve(
        AffectedProduct(software=Software(vendor="apache", product="http_server"))
    )
    clue = TargetKnowledge(
        software=Software(vendor="nginx", product="nginx"),
        version=Version(text="1.24.0"),
    )
    assert applies_to(cve, clue) == Applicability.NO


def test_applies_to_returns_possible_when_product_unknown() -> None:
    cve = _make_cve(
        AffectedProduct(software=Software(vendor="apache", product="http_server"))
    )
    clue = TargetKnowledge(software=None, version=Version(text="2.4.50"))
    assert applies_to(cve, clue) == Applicability.POSSIBLE


def test_applies_to_returns_possible_when_product_matches_without_version() -> None:
    software = Software(vendor="apache", product="http_server")
    cve = _make_cve(AffectedProduct(software=software))
    clue = TargetKnowledge(software=software, version=None)
    assert applies_to(cve, clue) == Applicability.POSSIBLE


def test_applies_to_returns_possible_when_product_matches_with_version() -> None:
    software = Software(vendor="apache", product="http_server")
    cve = _make_cve(AffectedProduct(software=software))
    clue = TargetKnowledge(software=software, version=Version(text="2.4.50"))
    assert applies_to(cve, clue) == Applicability.POSSIBLE


def test_applies_to_matches_product_by_alias_and_case() -> None:
    cve = _make_cve(
        AffectedProduct(
            software=Software(vendor="Apache", product="HTTP_Server"),
            aliases=("httpd",),
        )
    )
    clue = TargetKnowledge(
        software=Software(vendor="apache", product="httpd"),
        version=Version(text="2.4.50"),
    )
    assert applies_to(cve, clue) == Applicability.POSSIBLE


def test_applies_to_returns_no_when_unaffected_without_ranges() -> None:
    software = Software(vendor="apache", product="http_server")
    cve = _make_cve(
        AffectedProduct(software=software, default_status=Status.UNAFFECTED)
    )
    clue = TargetKnowledge(software=software, version=Version(text="2.4.50"))
    assert applies_to(cve, clue) == Applicability.NO


def test_applies_to_returns_possible_when_unaffected_with_ranges() -> None:
    software = Software(vendor="apache", product="http_server")
    cve = _make_cve(
        AffectedProduct(
            software=software,
            default_status=Status.UNAFFECTED,
            versions=(VersionRange(status=Status.AFFECTED),),
        )
    )
    clue = TargetKnowledge(software=software, version=Version(text="2.4.50"))
    assert applies_to(cve, clue) == Applicability.POSSIBLE


def test_applies_to_returns_no_when_cve_has_no_affected_products() -> None:
    cve = _make_cve()
    clue = TargetKnowledge(software=None, version=Version(text="2.4.50"))
    assert applies_to(cve, clue) == Applicability.NO


def test_applies_to_returns_no_when_matching_unaffected_and_other_affected() -> None:
    target = Software(vendor="apache", product="http_server")
    other = Software(vendor="nginx", product="nginx")
    cve = _make_cve(
        AffectedProduct(software=target, default_status=Status.UNAFFECTED),
        AffectedProduct(software=other, default_status=Status.AFFECTED),
    )
    clue = TargetKnowledge(software=target, version=Version(text="2.4.50"))
    assert applies_to(cve, clue) == Applicability.NO


def test_applies_to_returns_no_when_unaffected_with_only_unaffected_ranges() -> None:
    software = Software(vendor="apache", product="http_server")
    cve = _make_cve(
        AffectedProduct(
            software=software,
            default_status=Status.UNAFFECTED,
            versions=(VersionRange(status=Status.UNAFFECTED),),
        )
    )
    clue = TargetKnowledge(software=software, version=Version(text="2.4.50"))
    assert applies_to(cve, clue) == Applicability.NO
