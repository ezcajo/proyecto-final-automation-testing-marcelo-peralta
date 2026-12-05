"""Pruebas automatizadas de API REST sobre JSONPlaceholder usando Requests."""

import requests

from utils.data_loader import load_json_data
from utils.logger import get_logger

BASE_URL = "https://jsonplaceholder.typicode.com"
REQUEST_TIMEOUT = 10

# Se carga el cuerpo JSON externo para la prueba de creación (POST)
POST_DATA = load_json_data("api_payloads.json")["new_post"]
logger = get_logger(__name__)


def test_get_post():
    """Verifica la consulta GET /posts/1, su código HTTP 200 y la estructura del JSON."""
    logger.info("Enviando petición GET a /posts/1")
    response = requests.get(f"{BASE_URL}/posts/1", timeout=REQUEST_TIMEOUT)
    logger.info("GET /posts/1 respondió con estado %s", response.status_code)

    assert response.status_code == 200

    post = response.json()
    assert post["id"] == 1
    assert isinstance(post["userId"], int)
    assert isinstance(post["title"], str) and post["title"] != ""
    assert isinstance(post["body"], str) and post["body"] != ""


def test_create_post():
    """Verifica la creación simulada de un recurso con POST /posts y código HTTP 201."""
    logger.info("Enviando petición POST a /posts con datos externos")
    response = requests.post(
        f"{BASE_URL}/posts",
        json=POST_DATA,
        timeout=REQUEST_TIMEOUT,
    )
    logger.info("POST /posts respondió con estado %s", response.status_code)

    assert response.status_code == 201

    created_post = response.json()
    assert created_post["title"] == POST_DATA["title"]
    assert created_post["body"] == POST_DATA["body"]
    assert created_post["userId"] == POST_DATA["userId"]
    assert isinstance(created_post["id"], int)


def test_delete_post():
    """Verifica la eliminación simulada con DELETE /posts/1 y respuesta vacía."""
    logger.info("Enviando petición DELETE a /posts/1")
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=REQUEST_TIMEOUT)
    logger.info("DELETE /posts/1 respondió con estado %s", response.status_code)

    assert response.status_code == 200
    assert response.json() == {}


def test_unknown_route_returns_404():
    """Verifica el escenario negativo al consultar una ruta inexistente (HTTP 404)."""
    logger.info("Enviando petición GET a una ruta inexistente (/not-a-resource)")
    response = requests.get(f"{BASE_URL}/not-a-resource", timeout=REQUEST_TIMEOUT)
    logger.info("GET /not-a-resource respondió con estado %s", response.status_code)

    assert response.status_code == 404
