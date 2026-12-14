# Handling Dropdown & Multiple Elements (Select & find_elements)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Edge()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.saucedemo.com")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()

    dropdown_element = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "product_sort_container")))
    sort_dropdown = Select(dropdown_element)
    sort_dropdown.select_by_visible_text("Price (low to high)")
    
    price_elements = driver.find_elements(By.CLASS_NAME, "inventory_item_price" )

    prices = []
    for elem in price_elements:
        clean_price = float(elem.text.replace("$", ""))
        prices.append(clean_price)

    print("Sorted Prices Fopund:", prices)

    if prices[0] <= prices[-1] and len(prices) == 6:
        print(f"SORT TEST PASSED: Lowest price ${prices[0]} is before highest price ${prices[-1]}!")
    else:
        print("SORT TEST FAILED: Prices are not sorted properly!")

finally:
    driver.quit()
    