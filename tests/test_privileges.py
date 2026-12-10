import pytest

from cve4u.cve import CVE
from cve4u.cvss_score import CvssScore
from cve4u.privileges import privileges_from_score, privileges_required
from cve4u.privileges_required import PrivilegesRequired

CVSS_2_0 = CvssScore(version="2.0", score=8.3, vector="AV:N/AC:L/Au:M/C:C/I:C/A:C")


def make_cve(*scores: CvssScore) -> CVE:
    return CVE(
        id="CVE-2026-82539",
        description="Example vulnerability in TOTOLINK A720R.",
        affected=(),
        cvss_scores=scores,
    )


@pytest.mark.parametrize(
    ("vector", "privileges"),
    [
        ("CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", PrivilegesRequired.NONE),
        ("CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H", PrivilegesRequired.LOW),
        ("CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:U/C:H/I:H/A:H", PrivilegesRequired.HIGH),
    ],
)
def test_privileges_from_vector(vector: str, privileges: PrivilegesRequired) -> None:
    score = CvssScore(version="3.1", score=9.8, vector=vector)
    assert privileges_from_score(score) == privileges


def test_cvss_2_vector_has_no_privileges() -> None:
    assert privileges_from_score(CVSS_2_0) is None


def test_unknown_pr_value_is_rejected() -> None:
    score = CvssScore(version="3.1", score=9.8, vector="CVSS:3.1/AV:N/PR:X")
    with pytest.raises(ValueError):
        privileges_from_score(score)


def test_cve_takes_privileges_from_the_newest_score() -> None:
    cvss_3_1_low = CvssScore(
        version="3.1", score=9.1, vector="CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H"
    )
    cvss_4_0_high = CvssScore(
        version="4.0", score=9.4, vector="CVSS:4.0/AV:N/AC:L/AT:N/PR:H/UI:N"
    )
    cve = make_cve(CVSS_2_0, cvss_3_1_low, cvss_4_0_high)
    assert privileges_required(cve) == PrivilegesRequired.HIGH


@pytest.mark.parametrize("scores", [(), (CVSS_2_0,)])
def test_cve_without_pr_has_unknown_privileges(scores: tuple[CvssScore, ...]) -> None:
    assert privileges_required(make_cve(*scores)) is None
