from utils.LoginPage import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def test_login_ok(driver):
    # Navegar a la pagina de login
    driver.get("https://www.saucedemo.com/")

    # Ingresar credenciales validas
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Espera explícita: criterio mínimo de la consigna
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )

    # Validar redirección al inventario
    assert "/inventory.html" in driver.current_url, "No se redirigió al inventario"

    # Validar título de la página
    assert "Swag Labs" in driver.title, "El titulo de la pagina no es correcto"


def test_login_invalid_password(driver):
    # Navegar a la pagina de login
    driver.get("https://www.saucedemo.com/")

    # Ingresar credenciales inválidas
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("123456")
    driver.find_element(By.ID, "login-button").click()

    # Esperar que aparezca el mensaje de error
    error_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )

    assert "Epic sadface: Username and password do not match any user in this service" in error_element.text
