#Challenge A: Crash Proof Price Scraper

import json

scraped_items = ["1499.00", "899.50", "Free", "2499.00"]

for item in scraped_items:
    try:
        price = float(item)
        print(f"Valid Price recorded: {price}")
    except ValueError:
        print(f"Skiped Invalid Price: {item}")

#Challenge B: Safe Config File Loader

try:
    with open("missing_config.json", "r") as f:
        config = json.load(f)
except FileNotFoundError:
    print(f"Error: Config file not found! LOading default settings instead...")
    config = {"browser": "Edge", "timeout": 10}
print(f"Running tests on {config['browser']} with {config['timeout']}s timeout")

