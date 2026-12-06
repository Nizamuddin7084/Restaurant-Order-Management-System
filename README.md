# Restaurant Order Management System

## Project Overview
The Restaurant Order Management System is a desktop-based application developed using Python, Tkinter and SQLite.

It helps restaurant staff manage food items, customers, orders and billing efficiently.

## Technologies Used
- Python 3.11
- Tkinter (GUI)
- SQLite (Database)
- SQL

## Features

1. **Dashboard**
   - Total Orders
   - Total Customers
   - Total Food Items
   - Total Sales

2. **Food Menu Management**
   - Add Food Items
   - Update Food Items
   - Delete Food Items
   - Search Food Items

3. **Customer Management**
   - Add Customers
   - Update Customer Details
   - Delete Customers
   - Search Customers

4. **Order Management**
   - Select Customers
   - Select Food Items
   - Add Items to Cart
   - Calculate Order Total
   - Place Orders

5. **Billing Management**
   - Generate Invoice
   - Calculate GST (5%)
   - Display Grand Total
   - Save Invoice as Text File

## Project Structure

```text
Restaurant-Order-Management-System/
│
├── main.py
├── database.py
├── menu.py
├── customers.py
├── order.py
├── billing.py
├── .gitignore
└── README.md
```

## How to Run the Project

1. Install Python 3.11.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

The SQLite database and required tables are created automatically when the application starts.

## Database

This project uses SQLite to store:
- Customer Information
- Food Menu Details
- Order Records
- Order Items

## Developed By

**Nizamuddin Ansari**

MCA Student

## Project Type
Academic Project – Restaurant Order Management System