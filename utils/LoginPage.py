from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login(driver):
    driver.get("https://www.saucedemo.com/")

    # Ingresar usuario
    driver.find_element(By.ID, "user-name").send_keys("standard_user")

    # Ingresar contraseña
    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    # Click en boton login
    driver.find_element(By.ID, "login-button").click()

    # Espera explícita: aguarda hasta que la URL contenga /inventory.html
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )
