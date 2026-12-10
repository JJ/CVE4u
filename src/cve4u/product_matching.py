from cve4u.affected_product import AffectedProduct
from cve4u.cve import CVE


def _normalize(text: str) -> str:
    return " ".join(text.casefold().split())


def matches_name(affected_product: AffectedProduct, name: str) -> bool:
    query = _normalize(name)
    if not query:
        return False

    software = affected_product.software
    vendor = _normalize(software.vendor)
    candidates = map(_normalize, (software.product, *affected_product.aliases))
    return any(
        query in (candidate, f"{vendor} {candidate}".strip())
        for candidate in filter(None, candidates)
    )


def matches_product(cve: CVE, name: str) -> bool:
    return any(matches_name(product, name) for product in cve.affected)
