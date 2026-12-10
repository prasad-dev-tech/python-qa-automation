#Challenge A: Build LoginPage Class

class LoginPage:
    def __init__(self, base_url):
        self.url = base_url + "/login"
        self.username_locator = "user_name"
        self.password_locator = "password"
        self.login_btn_locator = "#login-button"

    def open(self):
        print(f"Opening URL: {self.url}")

    def login(self, username, password):
        print(f"Tying '{username}' into {self.username_locator}")
        print(f"Typing '******' into {self.password_locator}")
        print(f"Clicking {self.login_btn_locator}")

#Challenge B: Create Objects & Run a Simulateed Test

login_page = LoginPage("https://saucedemo.com")
login_page.open()
login_page.login("standard_user", "secrete_sauce")
                               
    
        