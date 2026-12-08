#Challege A: Navigating Menu Verification

actual_menu = [ "Home", "Products", "Pricing", "Contact"]
expected_menu = ["Home", "Products", "Pricing", "Contact"]

if actual_menu == expected_menu and len(actual_menu) == 4:
    print("Menu Test Passed: All menu items are matching and the length is correct.")
else:
    print(" MENU TEST FAILED")

if "Login" in actual_menu:
    print("Login menu item is present.")

actual_menu.append("Login")
print("Updated_menu:)",actual_menu)

#Challenge B: Shopping Cart Item Removal Check

cart_items = ["Laptop", "Mouse", "Keyboard", "Monitor"]
cart_items.remove("Monitor")
if "Monitor" not in cart_items and len(cart_items) == 3:
    print("CART TEST PASSED: Monitor has been successfully romoved from the cart.")
else:
    print("CART TEST FAILED: Monitor is still present in the cart or the Length is incorrect.")

    
