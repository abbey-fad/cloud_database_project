import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get MongoDB URI
connection_string = os.getenv("MONGO_URI")
try:
    client = MongoClient(connection_string)
    db = client["shop_db"]
    print("✅ Connected to MongoDB Atlas successfully!\n")
except Exception as e:
    print(f"❌ Failed to connect to MongoDB Atlas: {e}")
    exit()

# ---------------------------
# Optional: check collections exist
print("Collections in the database:", db.list_collection_names())

# ---------------------------
# 2. Access collections
customers_collection = db["customers"]
orders_collection = db["orders"]

# ---------------------------
# 3. Verify Customers
print("All Customers:")
customers = list(customers_collection.find())
if customers:
    for c in customers:
        print(c)
else:
    print("❌ No customers found in the database.")
print("\n")

# ---------------------------
# 4. Verify Orders
print("All Orders:")
orders = list(orders_collection.find())
if orders:
    for o in orders:
        print(o)
else:
    print("❌ No orders found in the database.")
print("\n")

# ---------------------------
# 5. Verify Customer-Order relationships
print("Checking Customer-Order Links:")
for customer in customers:
    customer_id = customer["CustomerID"]
    customer_name = customer["Name"]
    linked_orders = list(orders_collection.find({"CustomerID": customer_id}))
    if linked_orders:
        print(f"✅ Customer '{customer_name}' (ID: {customer_id}) has the following orders:")
        for o in linked_orders:
            print(f"   - OrderID: {o['OrderID']}, Product: {o['Product']}, Quantity: {o['Quantity']}")
    else:
        print(f"⚠️ Customer '{customer_name}' (ID: {customer_id}) has NO orders linked.")
print("\n")

# ---------------------------
# 6. Optional: Summary
print(f"Total customers: {len(customers)}")
print(f"Total orders: {len(orders)}")
print("✅ Database integrity check completed.")
