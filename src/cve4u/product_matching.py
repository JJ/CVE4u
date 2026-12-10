from cve4u.affected_product import AffectedProduct
from cve4u.cve import CVE
from cve4u.software import Software


def _normalize(text: str) -> str:
    return " ".join(text.casefold().split())


def _normalize_alias(text: str) -> str:
    return _normalize(text.replace("_", " "))


def matches_software(affected_product: AffectedProduct, software: Software) -> bool:
    vendor = _normalize(software.vendor)
    if not vendor or vendor != _normalize(affected_product.software.vendor):
        return False

    product = _normalize(software.product)
    if not product:
        return False
    if product == _normalize(affected_product.software.product):
        return True

    alias_name = _normalize_alias(software.product)
    return bool(alias_name) and any(
        alias_name == _normalize_alias(alias) for alias in affected_product.aliases
    )


def matches_product(cve: CVE, software: Software) -> bool:
    return any(matches_software(product, software) for product in cve.affected)
