import pytest
from pydantic import ValidationError

from cve4u.status import Status
from cve4u.version_range import VersionRange


def test_version_range_requires_status() -> None:
    with pytest.raises(ValidationError):
        VersionRange()


def test_version_range_converts_status_text() -> None:
    version_range = VersionRange(status="affected")

    assert version_range.status is Status.AFFECTED


def test_version_range_rejects_invalid_status() -> None:
    with pytest.raises(ValidationError):
        VersionRange(status="broken")
