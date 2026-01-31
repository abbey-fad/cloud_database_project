import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get MongoDB URI
connection_string = os.getenv("MONGO_URI")
# Connect to MongoDB Atlas
client = MongoClient(connection_string)
db = client['shop_db']  # Access your database

print("Connected to MongoDB Atlas!")