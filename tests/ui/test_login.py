"""Pruebas parametrizadas de inicio de sesión en SauceDemo."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_json_data
from utils.logger import get_logger

logger = get_logger(__name__)

# Se cargan los casos de prueba (exitoso y negativo) desde el archivo JSON externo
LOGIN_CASES = load_json_data("ui_users.json")["login_cases"]


@pytest.mark.parametrize(
    "login_case",
    LOGIN_CASES,
    ids=[case["id"] for case in LOGIN_CASES],
)
def test_login(login_case, driver):
    """Verifica el inicio de sesión con credenciales válidas e inválidas."""
    logger.info("Ejecutando caso de login: %s", login_case["id"])

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(login_case["username"], login_case["password"])

    if login_case["expected_result"] == "success":
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_loaded(), "Se esperaba ingresar a la página de inventario."
    else:
        error_message = login_page.get_error_message()
        assert login_case["expected_message"] in error_message
