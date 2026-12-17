from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_valid_login():
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 10)
    try:
        driver.get("https://saucedemo.com")
        wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        header_text = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
        assert "inventory.html" in driver.current_url
        assert header_text == "Products", f"Expected 'Products', got '{header_text}'"
    finally:
        driver.quit()

def test_invalid_login_error():
    driver = webdriver.Edge()
    wait =WebDriverWait(driver, 10)
    try:
        driver.get("https://saucedemo.com")
        wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("locked_out_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

        error_msg = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))).text
        assert "locked out" in error_msg.lower(), f"Unexpected error text: {error_msg}"

    finally:
        driver.quit()
        