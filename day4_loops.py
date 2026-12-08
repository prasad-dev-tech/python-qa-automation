#Challenge A: Test Execution Summary Report

test_results = ["PASS", "PASS", "FAIL", "PASS", "SKIP", "FAIL", "PASS", "SKIP"]
pass_count = 0 
fail_count = 0
skip_count = 0
for result in test_results:
    if result == "PASS":
        pass_count +=1
    elif result == "FAIL":
        fail_count +=1
    elif result == "SKIP":
        skip_count +=1
print(f"Test Execution Summary Report: Total Tests: {len(test_results)}, Passed: {pass_count}, Failed: {fail_count}, Skipped: {skip_count} ")




#Challenge B: Price Filter Validation ( E- Commerce Search)

scraped_prices = [ 1499, 1899, 2499, 999,599, 1999]
max_budget = 2200
for price in scraped_prices:
    if price > max_budget:
        print(f"Price Filter Validation Test Failed: Price {price} exceeds the maximum budget of {max_budget} ")
    else:
        print(f"OK: Price {price} is within the budget of {max_budget}")

#Bonus Challenge: Build Verification

if fail_count == 0:
    print("BUILD PASSED")
else:
    print("BUILD FAILED")
