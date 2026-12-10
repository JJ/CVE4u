from cve4u.affected_product import AffectedProduct
from cve4u.software import Software
from cve4u.status import Status
from cve4u.version import Version
from cve4u.version_range import VersionRange


def test_affected_product_default_status_is_unknown() -> None:
    product = AffectedProduct(software=Software(vendor="TOTOLINK", product="A720R"))

    assert product.versions == ()
    assert product.default_status is Status.UNKNOWN


def test_affected_product_keeps_unaffected_ranges() -> None:
    fixed_versions = VersionRange(start=Version(text="5.7"), status=Status.UNAFFECTED)

    product = AffectedProduct(
        software=Software(vendor="Linux", product="Linux"),
        versions=(fixed_versions,),
        default_status=Status.AFFECTED,
    )

    assert product.default_status is Status.AFFECTED
    assert product.versions == (fixed_versions,)
