"""Configuración centralizada del sistema de logging para las pruebas."""

import logging
from pathlib import Path

# Ruta absoluta al archivo de log en la raíz del proyecto (logs/automation.log)
LOG_FILE = Path(__file__).resolve().parents[1] / "logs" / "automation.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)


def get_logger(name):
    """Devuelve un logger configurado para escribir eventos detallados en archivo.

    Args:
        name (str): Nombre del módulo o clase que origina el registro.

    Returns:
        logging.Logger: Instancia configurada con nivel INFO y formato uniforme.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Evita duplicar manejadores si el logger se solicita más de una vez
    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
