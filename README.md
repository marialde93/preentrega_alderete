# Proyecto de Automatizacion QA - Maria Lujan Alderete

## Descripcion

Proyecto de automatizacion de pruebas funcionales realizado con Python, Selenium WebDriver y Pytest.

El objetivo es automatizar casos de prueba sobre la aplicacion web [SauceDemo](https://www.saucedemo.com), cubriendo login, navegacion del catalogo e interaccion con el carrito de compras.

## Tecnologias usadas

- Python 3.x
- Selenium WebDriver
- Pytest
- Pytest HTML
- Git

## Estructura del proyecto

```
pre-entrega-automation-testing-alderete/
├── test/
│   ├── test_login.py        # Tests de autenticacion
│   ├── test_inventory.py    # Tests de catalogo/inventario
│   └── test_cart.py         # Tests del carrito de compras
├── utils/
│   └── LoginPage.py         # Funcion auxiliar de login con espera explicita
├── reports/                 # Reportes HTML generados
├── conftest.py              # Fixtures compartidos (driver, login_in_driver)
├── pytest.ini
├── requirements.txt
└── README.md
```

## Instalacion

```bash
git clone https://github.com/marialde93/preentrega_alderete
cd preentrega_alderete
```

## Instalacion de dependencias

```bash
pip install -r requirements.txt
```

## Como ejecutar las pruebas

Ejecutar todos los tests y generar reporte HTML:

```bash
pytest -v --html=reports/reporte.html --self-contained-html
```

Ejecutar un archivo especifico:

```bash
pytest test/test_login.py -v
pytest test/test_inventory.py -v
pytest test/test_cart.py -v
```

## Funcionamiento de las pruebas

### Test Login (`test/test_login.py`)
- **test_login_ok** — Navega a saucedemo.com, ingresa credenciales validas y verifica redireccion a `/inventory.html` con espera explicita
- **test_login_invalid_password** — Verifica que aparezca el mensaje de error con credenciales incorrectas

### Test Inventario (`test/test_inventory.py`)
- **test_inventory_title** — Verifica que el titulo de la pagina sea "Swag Labs"
- **test_productos_visibles** — Comprueba que haya al menos un producto visible
- **test_ui_elements** — Valida que el menu y el filtro de productos esten presentes
- **test_primer_producto_nombre_y_precio** — Lista el nombre y precio del primer producto del catalogo

### Test Carrito (`test/test_cart.py`)
- **test_cart** — Agrega el primer producto al carrito, verifica con espera explicita que el contador sea 1, navega al carrito y comprueba que el producto coincida

## Notas

- Los tests usan esperas explicitas (`WebDriverWait`) para mayor estabilidad
- Cada test es independiente; la falla de uno no afecta a los demas
- El driver se inicializa en modo incognito para evitar cache entre ejecuciones
