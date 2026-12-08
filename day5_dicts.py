#Chan=llenge A: User Profile API Respinse Verification

api_response = {
    "user_id": 16,
    "user_name": "prasad",
    "role": "admin",
    "is_active": True
}

if api_response.get("is_active") == True and api_response.get("role") == "admin":   
    print("USER API TEST PASSED: Admin access Verified! ")
else:
    print(" USER API TEST FAILED! ")

if api_response.get("email") is None:
    print("USER API TEST FAILED")
else:
    print(" 'email' field is missing from API response")


#Challenge B: Product Inventory Stock Check (Looping Over Dictionaries)

inventory = {
    "Laptop": 12,
    "Mouse": 3,
    "Keyboard": 5,
    "Monitor":0
}

for product, stock in inventory.items():
    if stock == 0:
        print(f"OUT OF STOCK ALERT: {product} needs restocking!")
    else:
        print(f"IN STOCK: {product} ({stock} Units available) ")
