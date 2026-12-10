from typing import Final

from cve4u.cve import CVE
from cve4u.cvss_score import CvssScore
from cve4u.privileges_required import PrivilegesRequired

PR_VERSIONS: Final = ("4.0", "3.1", "3.0")


def privileges_from_score(score: CvssScore) -> PrivilegesRequired | None:
    for metric in score.vector.split("/"):
        if metric.startswith("PR:"):
            return PrivilegesRequired(metric.removeprefix("PR:"))
    return None


def privileges_required(cve: CVE) -> PrivilegesRequired | None:
    for version in PR_VERSIONS:
        for score in cve.cvss_scores:
            if score.version == version:
                privileges = privileges_from_score(score)
                if privileges is not None:
                    return privileges
    return None
