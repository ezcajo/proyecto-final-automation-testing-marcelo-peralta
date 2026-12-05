"""Page Object correspondiente a la pantalla del carrito de compras."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    """Representa el carrito de compras y la navegación hacia el checkout."""

    CART_ICON = (By.CSS_SELECTOR, ".shopping_cart_link")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def open_cart(self):
        """Abre el carrito desde el encabezado y espera a que cargue el botón Checkout."""
        self.logger.info("Abriendo el carrito de compras")
        self.click(self.CART_ICON)
        self.find_visible(self.CHECKOUT_BUTTON)

    def get_product_names(self):
        """Devuelve una lista con los nombres de todos los productos en el carrito."""
        product_elements = self.find_all_visible(self.PRODUCT_NAMES)
        names = [element.text for element in product_elements]
        self.logger.info("Productos visibles en el carrito: %s", names)
        return names

    def click_checkout(self):
        """Presiona el botón Checkout y espera la navegación al primer paso."""
        self.logger.info("Iniciando el proceso de checkout")
        self.click(self.CHECKOUT_BUTTON)
        self.wait_for_url_contains("checkout-step-one.html")
