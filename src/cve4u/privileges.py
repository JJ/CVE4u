from typing import Final

from cve4u.cve import CVE
from cve4u.cvss_score import CvssScore
from cve4u.privileges_required import PrivilegesRequired

STRICTNESS: Final = (
    PrivilegesRequired.NONE,
    PrivilegesRequired.LOW,
    PrivilegesRequired.HIGH,
)


def privileges_from_score(score: CvssScore) -> PrivilegesRequired | None:
    for metric in score.vector.split("/"):
        if metric.startswith("PR:"):
            return PrivilegesRequired(metric.removeprefix("PR:"))
    return None


def privileges_required(cve: CVE) -> PrivilegesRequired | None:
    found = [privileges_from_score(score) for score in cve.cvss_scores]
    known = [privileges for privileges in found if privileges is not None]
    return max(known, key=STRICTNESS.index, default=None)
