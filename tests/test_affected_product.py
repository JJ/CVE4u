from cve4u.affected_product import AffectedProduct
from cve4u.software import Software
from cve4u.status import Status


def test_affected_product_default_status_is_unknown() -> None:
    product = AffectedProduct(software=Software(vendor="TOTOLINK", product="A720R"))

    assert product.versions == ()
    assert product.default_status is Status.UNKNOWN
