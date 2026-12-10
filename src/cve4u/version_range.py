from pydantic import BaseModel, ConfigDict, Field

from cve4u.status import Status
from cve4u.version import Version


class VersionRange(BaseModel):
    model_config = ConfigDict(frozen=True)

    start: Version | None = None
    end: Version | None = None
    start_included: bool = True
    end_included: bool = False
    status: Status
    version_type: str | None = Field(default=None, min_length=1, max_length=128)
