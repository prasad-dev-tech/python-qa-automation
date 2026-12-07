#Challenge A

status_code = 200
#response_time_ms = 300
#response_time_ms = 450
response_time_ms = 600

if status_code == 200 and response_time_ms < 500:
    print(" The request was successfull and the response time is acceptable.")
elif status_code != 200:
    print(f" The request failed with stsatus code {status_code}. ")
elif response_time_ms >=500:
    print(f" The requerst was successfull but the response time is too high: {response_time_ms}")

#$Challege B: E-commerce Coupon Validator

coupon_code = "SAVE30"
#cart_total = 800
cart_total =1500
is_guest_user = False

if coupon_code == "SAVE30" and cart_total >= 1000 and not is_guest_user:
    final_price = cart_total * 0.70
    print(f"Coupon applied successfully! You saved 30% on your Purchase . Final_price: {final_price}")
else:
    print("COUPON INVALID: Check cart total or login status to apply the coupon.")