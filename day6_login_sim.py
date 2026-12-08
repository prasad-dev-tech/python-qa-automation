# Simulated database of registered users.

valid_users = {
    "admin": "admin@123",
    "prasad_qa": "python2026",
    "tester1": "prass123",
}

# List of test cases to execute.
test_cases = [
    {"test_id": "TC_01", "username": " prasad_qa ", "password": "python2026", "expected": "PASS"},
    {"test_id": "TC_02", "username": "admin", "password": "wrongassword", "expected": "FAIL"},
    {"test_id": "TC_03", "username": "unknow_user", "password": "prass123", "expected": "FAIL"},
    {"test_id": "TC_04", "username": "tester1", "password": "prass123", "expected": "PASS"},
]

passed_tests = 0
failed_tests = 0

for tc in test_cases:
    test_id = tc["test_id"]
    username = tc["username"].strip()
    password = tc["password"]
    expected = tc["expected"]

    actual = "PASS" if username in valid_users and valid_users[username] == password else "FAIL"
    if actual == expected:
        passed_tests += 1
        result = "PASS"
    else:
        failed_tests += 1
        result = "FAIL"

    print(f"{test_id}: {result} (expected={expected}, actual={actual})")

print(f"\nSummary: {passed_tests} passed, {failed_tests} failed")