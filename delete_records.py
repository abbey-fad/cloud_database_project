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
# Customers to delete (CustomerID)
customers_to_delete = [99, 3]

for customer_id in customers_to_delete:
    result = customers_collection.delete_one({"CustomerID": customer_id})
    print(f"Deleted {result.deleted_count} customer(s) with ID {customer_id}")

# ---------------------------
# Orders to delete (OrderID)
orders_to_delete = [9999, 1003]

for order_id in orders_to_delete:
    result = orders_collection.delete_one({"OrderID": order_id})
    print(f"Deleted {result.deleted_count} order(s) with ID {order_id}")
