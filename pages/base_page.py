"""Clase base para los Page Objects con esperas explícitas y logging."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import get_logger


class BasePage:
    """Encapsula acciones comunes de Selenium con esperas explícitas."""

    DEFAULT_TIMEOUT = 10

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        """Inicializa la página con la instancia del navegador y el tiempo de espera."""
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.logger = get_logger(self.__class__.__name__)

    def open_url(self, url):
        """Navega hacia la URL especificada."""
        self.logger.info("Navegando a %s", url)
        self.driver.get(url)

    def find_visible(self, locator):
        """Espera a que un elemento sea visible en pantalla y lo devuelve."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all_visible(self, locator):
        """Espera a que todos los elementos coincidentes sean visibles y los devuelve."""
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click(self, locator):
        """Espera a que un elemento sea clickeable y ejecuta el clic."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        """Limpia un campo visible y escribe el texto indicado."""
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Espera a que el elemento sea visible y devuelve su texto."""
        return self.find_visible(locator).text

    def wait_for_url_contains(self, fragment):
        """Espera hasta que la URL actual contenga el fragmento esperado.

        Returns:
            bool: True si la URL contiene el fragmento antes del timeout; False en caso contrario.
        """
        try:
            return self.wait.until(EC.url_contains(fragment))
        except TimeoutException:
            return False
