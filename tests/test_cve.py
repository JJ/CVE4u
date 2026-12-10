from cve4u.affected_product import AffectedProduct
from cve4u.cve import CVE
from cve4u.cvss_score import CvssScore
from cve4u.privileges_required import PrivilegesRequired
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


def test_cve_takes_privileges_from_the_newest_score() -> None:
    cvss_2_0 = CvssScore(version="2.0", score=8.3, vector="AV:N/AC:L/Au:M/C:C/I:C/A:C")
    cvss_3_1_low = CvssScore(
        version="3.1", score=9.1, vector="CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H"
    )
    cvss_4_0_high = CvssScore(
        version="4.0", score=9.4, vector="CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N"
    )

    cve = CVE(
        id="CVE-2026-82539",
        description="Example vulnerability in TOTOLINK A720R.",
        affected=(),
        cvss_scores=(cvss_2_0, cvss_3_1_low, cvss_4_0_high),
    )

    assert cve.privileges_required() == PrivilegesRequired.HIGH
