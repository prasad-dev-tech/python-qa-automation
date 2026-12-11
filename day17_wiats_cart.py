#Smart Waits (WebdriverWait & ExpectedCodintions) + Adding an item to cart

from importlib import import_module

try:
    webdriver = import_module("selenium.webdriver")
except ModuleNotFoundError as exc:
    if exc.na and exc.name.startwith("selenium"):
        raise SystemExit("selenium is not installed. Run: python -m pip install selenium") from exc
    raise

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Edge()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://saucedemo.com")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()

    add_btn = wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack")))
    add_btn.click()

    cart_badge = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    actual_count = cart_badge.text

    if actual_count == "1":
        print("CART TEXT PASSED: 1 item succefully added to cart!")
    else:
        print(f"CART TEST FAILED: Expected '1', got '{actual_count}'")

finally:
    driver.quit()
