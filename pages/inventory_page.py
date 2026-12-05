"""Page Object correspondiente al catálogo de productos (inventario) de SauceDemo."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Representa la pantalla principal de productos luego de iniciar sesión."""

    URL_FRAGMENT = "inventory.html"

    INVENTORY_CONTAINER = (By.CSS_SELECTOR, '[data-test="inventory-container"]')
    CART_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def is_loaded(self):
        """Comprueba que la página de inventario haya cargado correctamente."""
        url_ok = self.wait_for_url_contains(self.URL_FRAGMENT)
        if not url_ok:
            return False
        self.find_visible(self.INVENTORY_CONTAINER)
        self.logger.info("Página de inventario cargada correctamente")
        return True

    def add_product_to_cart(self, product_id):
        """Agrega al carrito el producto identificado por su sufijo data-test.

        Args:
            product_id (str): Identificador del producto, ej. 'sauce-labs-backpack'.
        """
        button_locator = (
            By.CSS_SELECTOR,
            f'[data-test="add-to-cart-{product_id}"]',
        )
        self.logger.info("Agregando producto '%s' al carrito", product_id)
        self.click(button_locator)

    def get_cart_count(self):
        """Devuelve el texto numérico del contador visible en el ícono del carrito."""
        count = self.get_text(self.CART_BADGE)
        self.logger.info("Cantidad actual en el carrito: %s", count)
        return count
