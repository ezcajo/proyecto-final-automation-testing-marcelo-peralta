"""Prueba negativa de validación de campos obligatorios en el checkout."""

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utils.data_loader import load_json_data
from utils.logger import get_logger

logger = get_logger(__name__)
CHECKOUT_DATA = load_json_data("ui_checkout.json")


def test_checkout_requires_first_name(logged_in_driver):
    """Comprueba que el checkout muestre error cuando se omite el nombre del cliente."""
    product = CHECKOUT_DATA["product"]
    customer = CHECKOUT_DATA["missing_first_name_customer"]
    logger.info("Inicio de prueba negativa: validación de nombre obligatorio en checkout")

    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product_to_cart(product["id"])

    cart_page = CartPage(logged_in_driver)
    cart_page.open_cart()
    cart_page.click_checkout()

    checkout_page = CheckoutPage(logged_in_driver)
    checkout_page.fill_customer_info(
        customer["first_name"],
        customer["last_name"],
        customer["postal_code"],
    )
    checkout_page.continue_to_overview()

    error_message = checkout_page.get_error_message()
    assert customer["expected_error"] in error_message
