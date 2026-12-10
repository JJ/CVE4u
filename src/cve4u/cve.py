from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field

from cve4u.cvss_score import CvssScore
from cve4u.software import Software
from cve4u.target_knowledge import TargetKnowledge


class Applicability(StrEnum):
    APPLIES = "applies"
    POSSIBLE = "possible"
    NO = "no"


class CVE(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^CVE-[0-9]{4}-[0-9]{4,19}$")
    title: str | None = None
    description: str
    affected: tuple[Software, ...]
    cvss_scores: tuple[CvssScore, ...] = ()

    def applies_to(self, clue: TargetKnowledge) -> Applicability:
        """Determine whether this CVE applies to the player's target clue."""
        if clue.software is None:
            return Applicability.POSSIBLE
        if clue.software not in self.affected:
            return Applicability.NO
        # Version range matching requires Version comparison (#136) and
        # affected version ranges on CVE.
        return Applicability.POSSIBLE
