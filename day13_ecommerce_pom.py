#Capstone Mini Project (Multi Page E-commerce Automation Framework!)

class BasePage:

    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    def navigate(self, path):
        print(f"[NAVIGATE]{self.base_url}/{path.lstrip('/')}")

    def click(self, locator):
        print(f"[CLICK]{locator}")

    def type_text(self, locator, text):
        print(f"[TYPE] '{text}' into {locator}")

class LoginPage(BasePage):

    def __init__(self, base_url):
        super().__init__(base_url)
        self.user_input = "#user-name"
        self.pass_input = "#password"
        self.login_btn = "#login-button"

    def login(self, username, password):
        self.navigate("/login")
        self.type_text(self.user_input, username)
        self.type_text(self.pass_input, password)
        self.click(self.login_btn)


class CartPage(BasePage):

    def __init__(self, base_url):
        super().__init__(base_url)
        self.add_backpack_btn = "#add-to-cart-sauce-labs-backpack"
        self.cart_icon = ".shopping_cart_link"
        self.checkout_btn = "#checkout"

    def start_checkout(self):
        self.click(self.add_backpack_btn)
        self.click(self.cart_icon)
        self.click(self.checkout_btn)
        return "Checkout Started"

if __name__ == "__main__":
    url = "https://saucedemo.com"

    login_page = LoginPage(url)
    login_page.login("standard_user", "secret_sauce")
    cart_page = CartPage(url)
    status = cart_page.start_checkout()

if status == "Checkout Started":
    print("E2E Test PASSED: User logged in and started checkout!")
else:
    print("E2E TEST FAILED")