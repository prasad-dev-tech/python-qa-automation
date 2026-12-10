from selenium import webdriver
from selenium.webdriver.common.by import By

import time

driver = webdriver.Edge()
driver.maximize_window()

try:
    driver.get("https://saucedemo.com")
    time.sleep(5)

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    header_text = driver.find_element(By.CLASS_NAME, "title") .text

    if "inventory.html" in driver.current_url and header_text == "Products":
        print(f"LOGIN TEST PASSED:Landed on ' {header_text}' page!")
    else:
        print(f"LOGIN TEST FAILED: Current URL is {driver.current_url}")

finally:
    driver.quit()