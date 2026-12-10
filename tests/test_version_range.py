import pytest
from pydantic import ValidationError

from cve4u.status import Status
from cve4u.version_range import VersionRange


def test_version_range_requires_status() -> None:
    with pytest.raises(ValidationError):
        VersionRange()


@pytest.mark.parametrize(
    ("text", "status"),
    [
        ("affected", Status.AFFECTED),
        ("unaffected", Status.UNAFFECTED),
        ("unknown", Status.UNKNOWN),
    ],
)
def test_version_range_converts_status_text(text: str, status: Status) -> None:
    version_range = VersionRange(status=text)

    assert version_range.status is status


def test_version_range_rejects_invalid_status() -> None:
    with pytest.raises(ValidationError):
        VersionRange(status="broken")
