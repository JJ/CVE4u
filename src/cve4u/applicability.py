from enum import StrEnum

from cve4u.cve import CVE
from cve4u.product_matching import matches_software
from cve4u.status import Status
from cve4u.target_knowledge import TargetKnowledge


class Applicability(StrEnum):
    APPLIES = "applies"
    POSSIBLE = "possible"
    NO = "no"


def applies_to(cve: CVE, clue: TargetKnowledge) -> Applicability:
    """Determine whether a CVE applies to the player's target clue."""
    if not cve.affected:
        return Applicability.NO

    if clue.software is None:
        return Applicability.POSSIBLE

    matching = [
        item for item in cve.affected if matches_software(item, clue.software)
    ]
    if not matching:
        return Applicability.NO

    if all(
        item.default_status == Status.UNAFFECTED
        and all(r.status == Status.UNAFFECTED for r in item.versions)
        for item in matching
    ):
        return Applicability.NO

    # Version range matching requires Version comparison (#136).
    return Applicability.POSSIBLE
