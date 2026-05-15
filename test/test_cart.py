from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_cart(login_in_driver):
    driver = login_in_driver

    # Agregar el primer producto al carrito
    driver.find_elements(By.CLASS_NAME, "btn_inventory")[0].click()

    # Espera explícita: aguarda que aparezca el badge del carrito
    contador_cart = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )

    # Verificar que el contador sea 1
    assert contador_cart.text == "1", "La cantidad de productos no se agregaron correctamente"

    # Obtener nombre del primer producto antes de ir al carrito
    product_name = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text

    # Navegar al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Obtener el nombre del producto en el carrito
    cart_item = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name"))
    )

    # Verificar que el producto en el carrito coincide con el agregado
    assert cart_item.text == product_name, "El producto agregado no coincide"
