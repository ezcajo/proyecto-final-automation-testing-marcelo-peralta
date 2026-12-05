"""Page Object correspondiente al formulario de datos del cliente en el checkout."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Representa el primer paso del checkout donde se cargan los datos del comprador."""

    FIRST_NAME_FIELD = (By.ID, "first-name")
    LAST_NAME_FIELD = (By.ID, "last-name")
    POSTAL_CODE_FIELD = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def fill_customer_info(self, first_name, last_name, postal_code):
        """Completa los campos de nombre, apellido y código postal del formulario."""
        self.logger.info("Completando información del cliente en el checkout")
        self.type_text(self.FIRST_NAME_FIELD, first_name)
        self.type_text(self.LAST_NAME_FIELD, last_name)
        self.type_text(self.POSTAL_CODE_FIELD, postal_code)

    def continue_to_overview(self):
        """Presiona el botón Continue para avanzar a la pantalla de resumen."""
        self.logger.info("Avanzando a la pantalla de resumen del pedido")
        self.click(self.CONTINUE_BUTTON)

    def get_error_message(self):
        """Devuelve el mensaje de validación cuando falta algún dato obligatorio."""
        message = self.get_text(self.ERROR_MESSAGE)
        self.logger.info("Mensaje de validación en checkout: %s", message)
        return message
