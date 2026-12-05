"""Page Object correspondiente a la pantalla de resumen del pedido (Checkout Step Two)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutOverviewPage(BasePage):
    """Representa la pantalla previa a la confirmación donde se revisan los productos."""

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    FINISH_BUTTON = (By.ID, "finish")

    def get_product_names(self):
        """Devuelve una lista con los nombres de los productos incluidos en el resumen."""
        product_elements = self.find_all_visible(self.PRODUCT_NAMES)
        names = [element.text for element in product_elements]
        self.logger.info("Productos visibles en el resumen del pedido: %s", names)
        return names

    def finish_order(self):
        """Presiona el botón Finish para confirmar y finalizar la compra."""
        self.logger.info("Confirmando y finalizando el pedido")
        self.click(self.FINISH_BUTTON)
        self.wait_for_url_contains("checkout-complete.html")
