# Overview

This software project is a **Cloud-Based Customer Relationship Manager (CRM)** built to practice integrating Python applications with a cloud database. The goal of this project is to demonstrate how to manage customer and order data stored in the cloud while performing all CRUD (Create, Read, Update, Delete) operations programmatically.

The program uses Python scripts to:
- Connect to a MongoDB Atlas cloud database.
- Insert customer and order records into collections.
- Query and retrieve data from the database.
- Update customer and order information.
- Delete test or duplicate records as needed.

Orders are linked to customers via the `CustomerID` field, demonstrating relationships between collections. This project helps further my understanding of cloud databases, Python programming, and database management in a real-world context.

[Software Demo Video] https://youtu.be/53IoJ0uHOU8

# Cloud Database

This project uses **MongoDB Atlas**, a cloud-based NoSQL database. MongoDB stores data in flexible JSON-like documents, allowing for scalable and efficient storage.

The database created is named **`shop_db`**, which contains the following collections:

1. **customers**  
   Fields:
   - CustomerID (int)
   - Name (string)
   - Email (string)
   - Phone (string)
   - Address (string)

2. **orders**  
   Fields:
   - OrderID (int)
   - CustomerID (int) – references a customer in the `customers` collection
   - Product / Item (string)
   - Quantity (int)
   - Price (float)
   - Date (string)

Each order references a customer via `CustomerID`, allowing queries to retrieve all orders for a given customer. These collections demonstrate the ability to manage **related data** and perform operations across multiple collections in a cloud environment.

# Development Environment

- **IDE / Code Editor:** Visual Studio Code  
- **Programming Language:** Python 3.x  
- **Python Libraries:** 
  - `pymongo` for MongoDB integration
- **Cloud Database:** MongoDB Atlas

# Useful Websites

- [MongoDB Official Documentation](https://docs.mongodb.com/) – Official MongoDB guides for setup and CRUD operations  
- [PyMongo Documentation](https://pymongo.readthedocs.io/) – Python driver for MongoDB  
- [MongoDB Atlas Quick Start](https://www.mongodb.com/docs/atlas/getting-started/) – Instructions for creating a cluster and database  
- [Stack Overflow](https://stackoverflow.com/) – Troubleshooting errors and programming questions  

# Future Work

- Add **user authentication** to secure access to the CRM.  
- Implement **real-time updates / notifications** when data changes.  
- Expand the software to include **reporting and analytics features** for customer and order data.  
- Improve the user interface by creating a **GUI dashboard** for interacting with the database.  
- Implement **data validation** to ensure unique CustomerIDs, valid emails, and proper input formats.
