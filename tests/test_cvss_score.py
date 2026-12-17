import pytest
from pydantic import ValidationError

from cve4u.cvss_score import CvssScore

VALID_VECTOR = "CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:H/A:H/E:P/RL:X/RC:R"


def test_accepts_a_valid_vector() -> None:
    score = CvssScore(version="3.1", score=9.1, vector=VALID_VECTOR)

    assert score.vector == VALID_VECTOR


def test_rejects_a_text_that_is_not_a_vector() -> None:
    with pytest.raises(ValidationError):
        CvssScore(version="3.1", score=9.1, vector="not a vector")


def test_rejects_a_vector_with_an_unknown_value() -> None:
    vector = VALID_VECTOR.replace("PR:H", "PR:X")

    with pytest.raises(ValidationError):
        CvssScore(version="3.1", score=9.1, vector=vector)
