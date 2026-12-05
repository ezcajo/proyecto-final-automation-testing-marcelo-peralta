"""Prueba de visualización del producto agregado dentro del carrito de compras."""

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from utils.data_loader import load_json_data
from utils.logger import get_logger

logger = get_logger(__name__)
CHECKOUT_DATA = load_json_data("ui_checkout.json")


def test_backpack_is_displayed_in_cart(logged_in_driver):
    """Verifica que el producto agregado aparezca listado al abrir el carrito."""
    product = CHECKOUT_DATA["product"]
    logger.info("Inicio de prueba: verificar '%s' dentro del carrito", product["name"])

    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart(product["id"])

    cart_page = CartPage(logged_in_driver)
    cart_page.open_cart()
    product_names = cart_page.get_product_names()

    assert product["name"] in product_names
