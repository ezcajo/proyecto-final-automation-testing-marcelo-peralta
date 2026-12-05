"""Funciones auxiliares para cargar datos externos desde la carpeta data/."""

import json
from pathlib import Path

# Directorio base donde residen los archivos JSON con los datos de prueba
DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def load_json_data(filename):
    """Lee y devuelve el contenido de un archivo JSON ubicado en data/.

    Args:
        filename (str): Nombre del archivo JSON (por ejemplo, 'ui_users.json').

    Returns:
        dict | list: Estructura de datos deserializada desde el archivo JSON.
    """
    file_path = DATA_DIR / filename
    with file_path.open(encoding="utf-8") as file:
        return json.load(file)


def get_valid_ui_user():
    """Obtiene el primer usuario válido definido en data/ui_users.json.

    Returns:
        dict: Diccionario con las credenciales del usuario válido.

    Raises:
        ValueError: Si no existe ningún caso con expected_result == 'success'.
    """
    login_cases = load_json_data("ui_users.json")["login_cases"]
    for case in login_cases:
        if case.get("expected_result") == "success":
            return case
    raise ValueError("No se encontró un usuario válido en data/ui_users.json.")
