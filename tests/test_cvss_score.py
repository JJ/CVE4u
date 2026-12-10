import pytest
from cve4u.privileges_required import PrivilegesRequired

from cve4u.cvss_score import CvssScore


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
    assert score.privileges_required() == privileges


def test_no_privileges_from_vector() -> None:
    score = CvssScore(version="2.0", score=8.3, vector="AV:N/AC:L/Au:M/C:C/I:C/A:C")
    assert score.privileges_required() is None
