from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Edge()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://saucedemo.com")
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[data-test='username']" ))).send_keys("standard_user")
    driver.find_element(By.CSS_SELECTOR, "input[placeholder='Password']").send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR, "#login-button").click()

    product_xpath = "//div[text()='Sauce Labs Bolt T-Shirt']"
    wait.until(EC.element_to_be_clickable((By.XPATH, product_xpath))).click()

    add_btn_xpath = "//button[@id='add-to-cart']"
    wait.until(EC.element_to_be_clickable((By.XPATH, add_btn_xpath))).click()

    badge = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "span.shopping_cart_badge")))

    if badge.text == "1":
        print("XPATH & CSS TEST PASSED: Bolt T-Shirt added using/ costom locatoers!")
    else:   
        print(f"XPATH & CSS TEST FAILED: Expected '1' , got '{badge.text}'")

finally:
    driver.quit()