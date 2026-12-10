from cve4u.affected_product import AffectedProduct
from cve4u.cve import CVE
from cve4u.software import Software
from cve4u.status import Status
from cve4u.version import Version
from cve4u.version_range import VersionRange


def test_cve_with_affected_product() -> None:
    affected_product = AffectedProduct(
        software=Software(vendor="TOTOLINK", product="A720R"),
        versions=(VersionRange(end=Version(text="4.1.5"), status=Status.AFFECTED),),
    )

    cve = CVE(
        id="CVE-2026-82539",
        description="Example vulnerability in TOTOLINK A720R.",
        affected=(affected_product,),
    )

    assert cve.affected == (affected_product,)
