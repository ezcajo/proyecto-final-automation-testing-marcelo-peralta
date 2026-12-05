"""Prueba de agregado de un producto al carrito y actualización del contador."""

from pages.inventory_page import InventoryPage
from utils.data_loader import load_json_data
from utils.logger import get_logger

logger = get_logger(__name__)
CHECKOUT_DATA = load_json_data("ui_checkout.json")


def test_add_backpack_to_cart(logged_in_driver):
    """Comprueba que al agregar un producto al carrito el contador muestre '1'."""
    product = CHECKOUT_DATA["product"]
    logger.info("Inicio de prueba: agregar producto '%s' al carrito", product["name"])

    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart(product["id"])

    assert inventory_page.get_cart_count() == "1"
