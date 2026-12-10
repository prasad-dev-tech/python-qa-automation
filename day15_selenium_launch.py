from importlib import import_module

try:
    webdriver = import_module("selenium.webdriver")
except ModuleNotFoundError as exc:
    if exc.name and exc.name.startswith("selenium"):
        raise SystemExit("Selenium is not installed. Run: python -m pip install selenium") from exc
    raise
import time

driver = webdriver.Edge()
driver.maximize_window()

driver.get("https://saucedemo.com")
time.sleep(15)

expected_title = "Swag Labs"
actual_title = driver.title

print(f"Page Title: {actual_title}")
print(f"Current URL: {driver.current_url}")

if actual_title == expected_title:
    print(f"SELENIUM TEST PASSED: Title matches 'Swag Labs'!")
else:
    print(f"SELENIUM TEST FAILED:Expected '{expected_title}', got '{actual_title}'")

driver.quit()