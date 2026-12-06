# Restaurant Order Management System

## Project Overview
The Restaurant Order Management System is a desktop-based application developed using Python, Tkinter and SQLite.

It helps restaurant staff manage food items, customers, orders and billing efficiently.

This project now includes a **Role-Based Login System** - Admin, Staff and Customer have different access.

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

6. **Login System (NEW)**
   - Role-Based Access Control
   - Admin - Can access all modules (Dashboard, Food Menu, Customers, Orders, Billing)
   - Staff - Can access all modules except Customers (Dashboard, Food Menu, Orders, Billing)
   - Customer - Can access only Dashboard, Food Menu and Orders

## Login Credentials

| Role | Username | Password |
| :--- | :--- | :--- |
| Admin | admin | admin123 |
| Staff | staff | staff123 |
| Customer | customer | customer123 |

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