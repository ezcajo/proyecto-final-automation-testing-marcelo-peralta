"""Page Object correspondiente a la pantalla final de compra confirmada."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    """Representa la pantalla de confirmación que aparece al finalizar el pedido."""

    CONFIRMATION_MESSAGE = (By.CLASS_NAME, "complete-header")

    def get_confirmation_message(self):
        """Obtiene el mensaje principal de confirmación de compra."""
        message = self.get_text(self.CONFIRMATION_MESSAGE)
        self.logger.info("Mensaje de confirmación de compra: %s", message)
        return message
