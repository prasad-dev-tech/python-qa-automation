# Challege A

raw_price = " ₹1599.00 "
actual_price = float(raw_price.strip().replace("₹",""))
expected_price = 1599.0
if expected_price == actual_price:
     print("TEST PASSED: Price matches!")
else:
    print(f"TEST FAILED: Expected {expected_price}, but got {actual_price}")

#Challege B


raw_banner = " Order Confirmed Successfully! "
actual_text = raw_banner.strip().lower()
expected_text = "order confirmed successfully!"

if expected_text == actual_text:
    print( " TEST PASSED : Banner text matches!")
else:
    print(f" TEST FAILED: Expected {expected_text}, but got {actual_text}")
    