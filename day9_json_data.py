#Challenge A: Create & Save a Test COnfig File

import json

test_config = {
    "base_url": "https://demo-store.com",
    "browser": "Edge",
    "timeout_seconds": 10,
    "users":[
        {"username": "admin", "role": "client"},
        {"username": "prasad_qa", "role": "tester"}
    ]
}

with open("test_config.json","w") as f:
    json.dump(test_config, f, indent=4) 

#challenge B: Read & Validate the json file

with open("test_config.json", "r") as f:
    config = json.load(f)
    print("Target URL:", config["base_url"])
    print("Browser:", config["browser"])

for user in config["users"]:
    print(f"Testing user: {user['username']} | Role: {user['role']}")