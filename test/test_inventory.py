from selenium.webdriver.common.by import By
import pytest


@pytest.fixture
def driver_logged(login_in_driver):
    return login_in_driver


def test_inventory_title(driver_logged):
    # Validar que el titulo de la pagina sea correcto
    titulo = driver_logged.title
    assert titulo == "Swag Labs", "El titulo de la pagina a la que se accede no es correcto"


def test_productos_visibles(driver_logged):
    # Verificar que haya al menos un producto visible
    productos = driver_logged.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0, "No hay productos visibles en el inventario"


def test_ui_elements(driver_logged):
    # Validar que el menu y el filtro esten presentes
    menu = driver_logged.find_element(By.ID, "react-burger-menu-btn")
    filtro = driver_logged.find_element(By.CLASS_NAME, "product_sort_container")

    assert menu.is_displayed(), "El icono del menu no está presente en la pagina"
    assert filtro.is_displayed(), "El filtro del catalogo no está presente en la pagina"


def test_primer_producto_nombre_y_precio(driver_logged):
    # Listar nombre y precio del primer producto - criterio minimo de la consigna
    nombre = driver_logged.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text
    precio = driver_logged.find_elements(By.CLASS_NAME, "inventory_item_price")[0].text

    assert nombre != "", "El nombre del primer producto esta vacio"
    assert precio != "", "El precio del primer producto esta vacio"

    print(f"\nPrimer producto: {nombre} — {precio}")
