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


def test_version_range_has_no_version_type_by_default() -> None:
    version_range = VersionRange(status=Status.AFFECTED)

    assert version_range.version_type is None


@pytest.mark.parametrize("version_type", ["semver", "git", "original_commit_for_fix"])
def test_version_range_stores_version_type(version_type: str) -> None:
    version_range = VersionRange(status=Status.AFFECTED, version_type=version_type)

    assert version_range.version_type == version_type


@pytest.mark.parametrize("version_type", ["", "x" * 129])
def test_version_range_rejects_version_type_out_of_length(version_type: str) -> None:
    with pytest.raises(ValidationError):
        VersionRange(status=Status.AFFECTED, version_type=version_type)
