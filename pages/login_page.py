"""Page Object correspondiente a la pantalla de inicio de sesión de SauceDemo."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Representa el formulario de autenticación de SauceDemo."""

    URL = "https://www.saucedemo.com/"

    USERNAME_FIELD = (By.CSS_SELECTOR, '[data-test="username"]')
    PASSWORD_FIELD = (By.CSS_SELECTOR, '[data-test="password"]')
    LOGIN_BUTTON = (By.CSS_SELECTOR, '[data-test="login-button"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def open(self):
        """Abre la página principal de inicio de sesión."""
        self.open_url(self.URL)

    def login(self, username, password):
        """Completa usuario y contraseña y envía el formulario de login."""
        self.logger.info("Iniciando sesión con el usuario '%s'", username)
        self.type_text(self.USERNAME_FIELD, username)
        self.type_text(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        """Devuelve el mensaje de error mostrado ante credenciales inválidas."""
        message = self.get_text(self.ERROR_MESSAGE)
        self.logger.info("Mensaje de error de login obtenido: %s", message)
        return message
