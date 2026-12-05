"""Configuración global de fixtures y hooks de pytest para el framework."""

from base64 import b64encode
from datetime import datetime
import os
from pathlib import Path
import re

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import get_valid_ui_user
from utils.logger import get_logger

logger = get_logger(__name__)


@pytest.fixture
def driver():
    """Prepara una instancia limpia de Chrome para cada prueba de UI y la cierra al finalizar."""
    options = Options()

    # En entornos de integración continua se ejecuta Chrome en modo headless
    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    logger.info("Iniciando instancia de Google Chrome (CI=%s)", os.getenv("CI") == "true")
    browser = webdriver.Chrome(options=options)

    if os.getenv("CI") != "true":
        browser.maximize_window()

    yield browser

    logger.info("Cerrando instancia de Google Chrome")
    browser.quit()


@pytest.fixture
def logged_in_driver(driver):
    """Devuelve el navegador ya autenticado con el usuario válido definido en data/ui_users.json."""
    user = get_valid_ui_user()
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(user["username"], user["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded(), "No se pudo cargar el inventario tras iniciar sesión."

    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura automáticamente una pantalla y la adjunta al reporte HTML cuando falla un test UI."""
    outcome = yield
    report = outcome.get_result()

    # Solo se captura pantalla si falló la preparación (setup) o la ejecución (call)
    if report.when not in ("setup", "call") or not report.failed:
        return

    # Recupera el navegador si la prueba solicitó alguno de los fixtures de UI
    funcargs = getattr(item, "funcargs", {})
    browser = funcargs.get("driver") or funcargs.get("logged_in_driver")
    if browser is None:
        return

    screenshots_dir = Path(__file__).resolve().parent / "reports" / "screens"
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    safe_test_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.name)
    screenshot_path = screenshots_dir / f"{timestamp}_{safe_test_name}.png"

    extras = getattr(report, "extras", [])

    try:
        png_bytes = browser.get_screenshot_as_png()
        screenshot_path.write_bytes(png_bytes)
        logger.warning("Captura guardada por fallo en '%s': %s", item.name, screenshot_path)

        # Incrusta la imagen en Base64 para que sea visible en reportes autocontenidos
        encoded_png = b64encode(png_bytes).decode("ascii")
        extras.append(pytest_html.extras.png(encoded_png, name=screenshot_path.name))
    except Exception as error:
        logger.error("No se pudo guardar la captura para '%s': %s", item.name, error)
        extras.append(
            pytest_html.extras.text(
                f"No se pudo guardar la captura: {error}",
                name="Error de captura",
            )
        )

    report.extras = extras
