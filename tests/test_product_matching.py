import pytest

from cve4u.affected_product import AffectedProduct
from cve4u.cve import CVE
from cve4u.product_matching import matches_product, matches_software
from cve4u.software import Software


@pytest.fixture
def affected_product() -> AffectedProduct:
    return AffectedProduct(
        software=Software(vendor="TOTOLINK", product="A720R"),
        aliases=("a720r_firmware",),
    )


@pytest.mark.parametrize(
    ("vendor", "product"),
    [
        ("TOTOLINK", "A720R"),
        ("TOTOLINK", "a720r_firmware"),
        ("TOTOLINK", "A720R_FIRMWARE"),
        ("  totolink  ", "  a720r  "),
        ("TOTOLINK", "A720R   firmware"),
    ],
)
def test_matches_software_name_variants(
    affected_product: AffectedProduct, vendor: str, product: str
) -> None:
    assert matches_software(affected_product, Software(vendor=vendor, product=product))


@pytest.mark.parametrize(
    ("vendor", "product"),
    [
        ("TOTOLINK", "A720"),
        ("TOTOLINK", "A720R2"),
        ("Other", "A720R"),
        ("Other", "a720r_firmware"),
        (" ", "A720R"),
        ("TOTOLINK", "TOTOLINK A720R"),
        ("TOTOLINK", "TOTOLINK a720r_firmware"),
        ("TOTOLINK", ""),
        ("TOTOLINK", "  "),
    ],
)
def test_rejects_nonmatching_software(
    affected_product: AffectedProduct, vendor: str, product: str
) -> None:
    clue = Software(vendor=vendor, product=product)
    assert not matches_software(affected_product, clue)


@pytest.mark.parametrize(
    ("name", "expected"),
    [("A720R", True), ("a720r_firmware", False)],
)
def test_matches_product_without_aliases(name: str, expected: bool) -> None:
    product = AffectedProduct(software=Software(vendor="TOTOLINK", product="A720R"))
    clue = Software(vendor="TOTOLINK", product=name)
    assert matches_software(product, clue) is expected


@pytest.mark.parametrize("name", ["router_firmware", "router_os"])
def test_matches_multiple_aliases(name: str) -> None:
    product = AffectedProduct(
        software=Software(vendor="Example", product="Router"),
        aliases=("router_firmware", "router_os"),
    )

    assert matches_software(product, Software(vendor="Example", product=name))


@pytest.mark.parametrize("name", ["TOTOLINK", "_", "  "])
def test_ignores_blank_aliases(name: str) -> None:
    product = AffectedProduct(
        software=Software(vendor="TOTOLINK", product="A720R"),
        aliases=("", " ", "_"),
    )
    clue = Software(vendor="TOTOLINK", product=name)
    assert not matches_software(product, clue)


def test_canonical_name_keeps_underscores() -> None:
    product = AffectedProduct(
        software=Software(vendor="Example", product="Router_Core"),
    )
    clue = Software(vendor="Example", product="Router Core")
    assert not matches_software(product, clue)


@pytest.mark.parametrize(
    ("vendor", "name", "expected"),
    [
        ("TOTOLINK", "A720R", True),
        ("TOTOLINK", "a720r_firmware", True),
        ("TOTOLINK", "A720R2", False),
        ("Other", "A720R", False),
    ],
)
def test_cve_matches_affected_product(
    affected_product: AffectedProduct, vendor: str, name: str, expected: bool
) -> None:
    cve = CVE(
        id="CVE-2026-82539",
        description="Example vulnerability in TOTOLINK A720R.",
        affected=(
            AffectedProduct(software=Software(vendor="Example", product="Other")),
            affected_product,
        ),
    )

    assert matches_product(cve, Software(vendor=vendor, product=name)) is expected


def test_cve_without_affected_products() -> None:
    cve = CVE(
        id="CVE-2026-82539",
        description="Example description.",
        affected=(),
    )

    assert not matches_product(cve, Software(vendor="TOTOLINK", product="A720R"))
