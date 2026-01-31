import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get MongoDB URI
connection_string = os.getenv("MONGO_URI")
client = MongoClient(connection_string)
db = client['shop_db']

# Collections
customers_collection = db['customers']
orders_collection = db['orders']

# ---------------------------
# 1. Print all customers
print("All Customers:")
for customer in customers_collection.find():
    print(customer)

# ---------------------------
# 2. Print all orders
print("\nAll Orders:")
for order in orders_collection.find():
    print(order)

# ---------------------------
# 3. Search orders for a specific customer by name
customer_name = "Abiodun Fadipe"

# Step 1: Find customer ID
customer = customers_collection.find_one({"Name": customer_name})
if customer:
    customer_id = customer["CustomerID"]

    # Step 2: Find orders using CustomerID
    print(f"\nOrders for {customer_name}:")
    for order in orders_collection.find({"CustomerID": customer_id}):
        print(order)
else:
    print(f"No customer found with name {customer_name}")
