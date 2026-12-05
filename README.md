# Proyecto Final de Automatización QA

Framework de automatización de pruebas desarrollado en **Python** con **pytest**, **Selenium WebDriver** y **Requests**, aplicando el patrón de diseño **Page Object Model (POM)**. Incluye pruebas automatizadas de interfaz web (UI) y de servicios REST (API), carga de datos externos en JSON, captura automática de pantallas ante fallos, generación de reportes HTML autocontenidos, registro detallado de logs e integración continua con GitHub Actions.

## Propósito del proyecto

El objetivo del proyecto es consolidar un framework mantenible, modular y reproducible que permita validar automáticamente:

- **Interfaz web (UI)** sobre [SauceDemo](https://www.saucedemo.com/): inicio de sesión positivo y negativo, agregado de productos al carrito, verificación del contenido del carrito, validación de campos obligatorios y flujo completo de compra.
- **API REST** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/): operaciones `GET`, `POST`, `DELETE` y manejo de respuestas de error `404`.

## Tecnologías utilizadas

- **Python** (3.11+ / 3.14 en CI)
- **pytest** como framework de ejecución y aserciones
- **Selenium WebDriver** (con Selenium Manager para la gestión automática de ChromeDriver)
- **Requests** para pruebas de endpoints HTTP
- **pytest-html** para reportes visuales autocontenidos
- **Git** y **GitHub** para control de versiones
- **GitHub Actions** para integración continua (CI/CD)

## Estructura del proyecto

```text
proyecto-final-automation-testing-marcelo-peralta/
├── .github/
│   └── workflows/
│       └── ci.yml                  # Flujo de integración continua en GitHub Actions
├── .gitignore
├── conftest.py                     # Fixtures de navegador/sesión y hook de capturas ante fallos
├── pytest.ini                      # Configuración general de pytest y reporte HTML
├── requirements.txt                # Dependencias del proyecto
├── README.md
├── data/
│   ├── api_payloads.json           # Datos de entrada para pruebas de API
│   ├── ui_checkout.json            # Datos de producto y cliente para pruebas de UI
│   └── ui_users.json               # Casos parametrizados de credenciales para login
├── logs/                           # Se genera automáticamente durante la ejecución
├── pages/
│   ├── __init__.py
│   ├── base_page.py                # Clase base con esperas explícitas y logging común
│   ├── cart_page.py
│   ├── checkout_complete_page.py
│   ├── checkout_overview_page.py
│   ├── checkout_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── reports/                        # Se genera automáticamente al ejecutar pytest
│   └── screens/                    # Capturas PNG tomadas ante fallos de UI
├── tests/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── test_posts.py
│   └── ui/
│       ├── __init__.py
│       ├── test_cart.py
│       ├── test_cart_contents.py
│       ├── test_checkout_success.py
│       ├── test_checkout_validation.py
│       └── test_login.py
└── utils/
    ├── __init__.py
    ├── data_loader.py              # Lectura centralizada de archivos JSON
    └── logger.py                   # Configuración centralizada de logs en archivo
```

## Requisitos previos

- **Python** instalado y accesible desde la terminal.
- **Google Chrome** instalado para ejecutar las pruebas de interfaz.
- **Conexión a Internet** para acceder a SauceDemo y JSONPlaceholder.
- **Git** instalado para gestionar versiones y subir cambios a GitHub.

## Cómo instalar las dependencias

Desde la carpeta raíz del proyecto, creá un entorno virtual e instalá las dependencias:

### En Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### En Linux / macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

### Ejecutar toda la suite (UI + API)

```powershell
.\.venv\Scripts\python.exe -m pytest
```

### Ejecutar únicamente las pruebas de interfaz (UI)

```powershell
.\.venv\Scripts\python.exe -m pytest tests/ui
```

### Ejecutar únicamente las pruebas de API

```powershell
.\.venv\Scripts\python.exe -m pytest tests/api
```

*(En Linux/macOS, reemplazá `.\.venv\Scripts\python.exe` por `.venv/bin/python`.)*

## Pruebas implementadas

La suite ejecuta **10 casos de prueba independientes** (6 de UI y 4 de API):

### Pruebas de UI (SauceDemo)
1. `test_login[inicio_sesion_valido]` — Inicio de sesión exitoso con usuario válido (parametrizado desde `data/ui_users.json`).
2. `test_login[credenciales_invalidas]` — Escenario negativo con credenciales incorrectas y validación del mensaje de error.
3. `test_add_backpack_to_cart` — Agregado de un producto al carrito y verificación del contador.
4. `test_backpack_is_displayed_in_cart` — Verificación de que el producto agregado figura dentro del carrito.
5. `test_checkout_requires_first_name` — Escenario negativo que valida el error obligatorio al omitir el nombre en el checkout.
6. `test_complete_purchase` — Flujo completo de compra de extremo a extremo hasta la confirmación final.

### Pruebas de API (JSONPlaceholder)
1. `test_get_post` — Consulta `GET /posts/1` con validación de estado `200`, campos y tipos de datos.
2. `test_create_post` — Envío `POST /posts` con payload desde `data/api_payloads.json` y validación de estado `201`.
3. `test_delete_post` — Eliminación simulada `DELETE /posts/1` con validación de estado `200` y respuesta `{}`.
4. `test_unknown_route_returns_404` — Escenario negativo que verifica el código HTTP `404` ante un recurso inexistente.

> Nota: JSONPlaceholder es una API de pruebas que simula las operaciones `POST` y `DELETE` sin persistir los cambios en servidor.

## Reportes, capturas y logs

Al finalizar cada ejecución se generan automáticamente los siguientes archivos:

- **Reporte HTML**: `reports/reporte.html`
- **Capturas de pantalla ante fallos UI**: `reports/screens/<fecha_hora>_<nombre_test>.png`
- **Registro de logs**: `logs/automation.log`

### Cómo interpretar los reportes generados

Abrí `reports/reporte.html` en cualquier navegador web. El reporte es autocontenido (no depende de archivos externos para visualizar imágenes) y muestra:

- **Resumen superior**: total de pruebas ejecutadas, cantidad de pruebas pasadas, falladas, omitidas y duración total.
- **Estado por prueba**:
  - **Passed**: todas las verificaciones (`assert`) se cumplieron correctamente.
  - **Failed**: falló una aserción o se produjo una excepción. Al expandir el detalle de la fila se visualizan el mensaje de error y el *traceback*.
- **Duración**: tiempo exacto que tomó cada caso de prueba.
- **Capturas embebidas**: si falló una prueba de UI, la captura tomada automáticamente en el momento del fallo aparece adjunta dentro del detalle de ese caso.
- **Logs de depuración**: el archivo `logs/automation.log` registra cronológicamente cada acción ejecutada (navegación, acciones de página, peticiones HTTP, códigos de estado y capturas guardadas) con marca de tiempo, nivel y módulo.

## Integración continua (GitHub Actions)

El flujo definido en `.github/workflows/ci.yml` ejecuta automáticamente toda la suite de pruebas en Ubuntu con Chrome en modo *headless*:

- Ante cada `push` a `main` o a ramas `feature/**`.
- Ante cada `pull_request` hacia `main`.
- De forma manual desde la pestaña **Actions** (`workflow_dispatch`).

Al terminar la ejecución (incluso si alguna prueba falla), el workflow guarda como artefacto descargable (`evidencias-pruebas`) el reporte HTML, las capturas generadas y el archivo `logs/automation.log`.
