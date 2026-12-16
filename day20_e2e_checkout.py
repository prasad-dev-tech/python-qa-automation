from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Edge()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

try:
    driver.get("https://saucedemo.com")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()

    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link" ))).click()
    wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

    wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys("Prasad")
    driver.find_element(By.ID, "last-name").send_keys("QA")
    driver.find_element(By.ID, "postal-code").send_keys("560037")
    driver.find_element(By.ID, "continue").click()

    total_text = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "summary_total_label"))).text
    print(f"Total Summary {total_text}")
    wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()

    confirmation_msg = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))).text

    if confirmation_msg == "Thasnk you for your order!":
        print(f"WEEK 3 CAPSTONE PASSED: Full E2E Checkout verified successfully!")
    else:
        print(f"WEEK 3 CPASTONE FAILED: Unexpected message '{confirmation_msg}'")

finally:
    driver.quit()
