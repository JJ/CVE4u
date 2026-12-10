from typing import Final

from pydantic import BaseModel, ConfigDict, Field

from cve4u.cvss_score import CvssScore
from cve4u.priviledges_required import PrivilegesRequired
from cve4u.software import Software

PR_VERSIONS: Final = ("4.0", "3.1", "3.0")


class CVE(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^CVE-[0-9]{4}-[0-9]{4,19}$")
    title: str | None = None
    description: str
    affected: tuple[Software, ...]
    cvss_scores: tuple[CvssScore, ...] = ()

    def privileges_required(self) -> PrivilegesRequired | None:
        for version in PR_VERSIONS:
            for score in self.cvss_scores:
                if score.version == version:
                    privileges = score.privileges_required()
                    if privileges is not None:
                        return privileges
        return None
