import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get MongoDB URI
connection_string = os.getenv("MONGO_URI")
client = MongoClient(connection_string)
db = client["shop_db"]

# Collections
customers_collection = db["customers"]
orders_collection = db["orders"]

# ---------------------------
# Update customer emails
customer_updates = {
    1: "abbey2@gmail.com",
    2: "chinonso@gmail.com"
}

for customer_id, new_email in customer_updates.items():
    result = customers_collection.update_one(
        {"CustomerID": customer_id},
        {"$set": {"Email": new_email}}
    )
    print(f"Updated {result.modified_count} customer(s) with ID {customer_id}")

# ---------------------------
# Update order quantities
order_updates = {
    1001: 2,
    1003: 3
}

for order_id, new_quantity in order_updates.items():
    result = orders_collection.update_one(
        {"OrderID": order_id},
        {"$set": {"Quantity": new_quantity}}
    )
    print(f"Updated {result.modified_count} order(s) with ID {order_id}")
