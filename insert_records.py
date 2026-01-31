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
# Customer 1:
customer1 = {
    "CustomerID": 1,
    "Name": "Abiodun Fadipe",
    "Email": "abbey@gmail.com",
    "Phone": "234-08134019345",
    "Address": "10 Iloromu St, Lagos"
}

if not customers_collection.find_one({"CustomerID": 1}):
    customer_result = customers_collection.insert_one(customer1)
    print(f"Inserted customer: {customer_result.inserted_id}")
else:
    print("Customer Abiodun Fadipe already exists.")

order1 = {
    "OrderID": 1001,
    "CustomerID": 1,
    "Product": "Laptop",
    "Quantity": 1,
    "Price": 1200,
    "Date": "2026-01-21"
}

if not orders_collection.find_one({"OrderID": 1001}):
    order_result = orders_collection.insert_one(order1)
    print(f"Inserted order: {order_result.inserted_id}")
else:
    print("Order for Abiodun Fadipe already exists.")

# ---------------------------
# Customer 2:
customer2 = {
    "CustomerID": 2,
    "Name": "Chinonso Okafor",
    "Email": "chinonso.okafor@example.com",
    "Phone": "234-08012345678",
    "Address": "25 Awolowo Road, Ikeja, Lagos"
}

if not customers_collection.find_one({"CustomerID": 2}):
    customer_result = customers_collection.insert_one(customer2)
    print(f"Inserted customer: {customer_result.inserted_id}")
else:
    print("Customer Chinonso Okafor already exists.")

order2 = {
    "OrderID": 1002,
    "CustomerID": 2,
    "Product": "Smartphone",
    "Quantity": 1,
    "Price": 350,
    "Date": "2026-01-22"
}

if not orders_collection.find_one({"OrderID": 1002}):
    order_result = orders_collection.insert_one(order2)
    print(f"Inserted order: {order_result.inserted_id}")
else:
    print("Order for Chinonso Okafor already exists.")

# ---------------------------
# Customer 3:
customer3 = {
    "CustomerID": 3,
    "Name": "Bello Sanusi",
    "Email": "bello@gmail.com",
    "Phone": "234-08012345678",
    "Address": "25 Awolowo Road, Ikeja, Lagos"
}

if not customers_collection.find_one({"CustomerID": 3}):
    customer_result = customers_collection.insert_one(customer3)
    print(f"Inserted customer: {customer_result.inserted_id}")
else:
    print("Customer Bello Sanusi already exists.")

order3 = {
    "OrderID": 1003,
    "CustomerID": 3,
    "Product": "Oriamo watch",
    "Quantity": 1,
    "Price": 3500,
    "Date": "2026-01-22"
}

if not orders_collection.find_one({"OrderID": 1003}):
    order_result = orders_collection.insert_one(order3)
    print(f"Inserted order: {order_result.inserted_id}")
else:
    print("Order for Bello Sanusi already exists.")