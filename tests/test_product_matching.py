import pytest

from cve4u.affected_product import AffectedProduct
from cve4u.cve import CVE
from cve4u.product_matching import matches_name, matches_product
from cve4u.software import Software


@pytest.fixture
def affected_product() -> AffectedProduct:
    return AffectedProduct(
        software=Software(vendor="TOTOLINK", product="A720R"),
        aliases=("a720r_firmware",),
    )


@pytest.fixture
def product_without_aliases() -> AffectedProduct:
    return AffectedProduct(software=Software(vendor="TOTOLINK", product="A720R"))


@pytest.mark.parametrize(
    "name",
    [
        "A720R",
        "TOTOLINK A720R",
        "a720r_firmware",
        "A720R_FIRMWARE",
        "  totolink   a720r  ",
        "TOTOLINK a720r_firmware",
    ],
)
def test_matches_product_names(affected_product: AffectedProduct, name: str) -> None:
    assert matches_name(affected_product, name)


@pytest.mark.parametrize(
    "name", ["A720", "A720R2", "Other A720R", "TOTOLINK", "", "  "]
)
def test_rejects_unrelated_names(affected_product: AffectedProduct, name: str) -> None:
    assert not matches_name(affected_product, name)


def test_aliases_default_to_empty(product_without_aliases: AffectedProduct) -> None:
    assert product_without_aliases.aliases == ()


@pytest.mark.parametrize(
    ("name", "expected"),
    [("A720R", True), ("TOTOLINK A720R", True), ("a720r_firmware", False)],
)
def test_matches_product_without_aliases(
    product_without_aliases: AffectedProduct, name: str, expected: bool
) -> None:
    assert matches_name(product_without_aliases, name) is expected


@pytest.mark.parametrize("name", ["router_firmware", "router_os"])
def test_matches_multiple_aliases(name: str) -> None:
    product = AffectedProduct(
        software=Software(vendor="Example", product="Router"),
        aliases=("router_firmware", "router_os"),
    )

    assert matches_name(product, name)


def test_ignores_blank_aliases() -> None:
    product = AffectedProduct(
        software=Software(vendor="TOTOLINK", product="A720R"),
        aliases=("", " "),
    )

    assert not matches_name(product, "TOTOLINK")


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("A720R", True),
        ("TOTOLINK A720R", True),
        ("a720r_firmware", True),
        ("A720R2", False),
    ],
)
def test_cve_matches_affected_product(
    affected_product: AffectedProduct, name: str, expected: bool
) -> None:
    cve = CVE(
        id="CVE-2026-82539",
        description="Example vulnerability in TOTOLINK A720R.",
        affected=(
            AffectedProduct(software=Software(vendor="Example", product="Other")),
            affected_product,
        ),
    )

    assert matches_product(cve, name) is expected


def test_cve_without_affected_products() -> None:
    cve = CVE(
        id="CVE-2026-82539",
        description="Example description.",
        affected=(),
    )

    assert not matches_product(cve, "A720R")
