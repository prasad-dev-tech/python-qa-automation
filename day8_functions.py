#Challenge A: Reusable Price Cleaner Function

def parse_price(raw_price):
    cleaned = raw_price.strip().replace("₹", "").replace(",", "")
    return float(cleaned)

p1 = parse_price(" ₹ 1599.00 ")
p2 = parse_price("₹599")
p3 = parse_price(" ₹25,999.50")
total = p1 + p2 + p3
print(f"Total Price:  {total} | Test Passed: {total == 28197.5}")

#Challenge B: Reusable AI Status Validator Function

def validate_api(endpoint, status_code, response_time):
    if status_code == 200 and response_time < 500:
        return "PASS"
    else:
        return "FAIL"

print("/login:", validate_api("/login", 200, 320))
print("/checkout:", validate_api("/checkout", 200, 750))
print("/profile:", validate_api("/profile", 500, 120))
