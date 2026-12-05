"""Prueba de extremo a extremo (E2E) del flujo completo de compra en SauceDemo."""

from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utils.data_loader import load_json_data
from utils.logger import get_logger

logger = get_logger(__name__)
CHECKOUT_DATA = load_json_data("ui_checkout.json")


def test_complete_purchase(logged_in_driver):
    """Recorre el flujo completo desde el inventario hasta la confirmación del pedido."""
    product = CHECKOUT_DATA["product"]
    customer = CHECKOUT_DATA["valid_customer"]
    expected_confirmation = CHECKOUT_DATA["expected_confirmation_message"]

    logger.info("Inicio del flujo completo de compra para '%s'", product["name"])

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

    overview_page = CheckoutOverviewPage(logged_in_driver)
    assert product["name"] in overview_page.get_product_names()
    overview_page.finish_order()

    complete_page = CheckoutCompletePage(logged_in_driver)
    confirmation_message = complete_page.get_confirmation_message()

    assert confirmation_message == expected_confirmation
    logger.info("Flujo completo de compra finalizado exitosamente")
