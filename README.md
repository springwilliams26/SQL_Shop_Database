# SQLAlchemy Shop Database

## Overview

This project uses Python, SQLAlchemy, and SQLite to create a simple shop database.

The database contains:

- Users
- Products
- Orders

The project demonstrates creating tables, relationships, inserting data, querying data, updating records, and deleting records.

## Technologies Used

- Python
- SQLAlchemy
- SQLite

## Features

- Create User table
- Create Product table
- Create Order table
- Insert sample data
- Query users, products, and orders
- Update a product price
- Delete a user
- Query unshipped orders
- Count total orders per user

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install SQLAlchemy:

```powershell
pip install SQLAlchemy
```

## Run the Project

```powershell
python shop_database.py
```

## Important Note

This project inserts sample data each time it runs.

If you receive a duplicate email error, delete the `shop.db` file and run the script again.

## Author

Spring Williams
