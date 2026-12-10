#Challenge A: Createthe parent BasePage Class

class BasePage:
    def __init__(self, base_url):
        self.base_url = base_url

    def navigate(self, path):
        print(f"Navigating to {self.base_url}{path}")

    def type_text(self, locator, text):
        print(f"Typing '{text}' into {locator}")

    def click(self, locator):
        print(f"Clicking {locator}")

#Challenge B: Create the Child LOginPage(BasePage) Class & Run It

class LoginPage(BasePage):
    def __init__(self, base_url):
        super().__init__(base_url)
        self.username_input = "#username"
        self.password_input = "#password"
        self.login_btn = "#login-button"

    def login_as(self, username, password):
        self.navigate("/login")
        self.type_text(self.username_input, username)
        self.type_text(self.password_input, password)
        self.click(self.login_btn)

        login = LoginPage("https://saucedemo.com")
        login.login_as("standard_user", "secret_sauce")