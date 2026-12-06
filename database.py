
import sqlite3

# Database connection
DB_NAME = "restaurant.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # 1. Customers Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    # 2. Food Menu Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS food_menu (
            food_id INTEGER PRIMARY KEY AUTOINCREMENT,
            food_name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL CHECK(price >= 0)
        )
    """)

    # 3. Orders Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            order_date TEXT DEFAULT CURRENT_TIMESTAMP,
            total_amount REAL DEFAULT 0,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY(customer_id)
            REFERENCES customers(customer_id)
        )
    """)

    # 4. Order Items Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            food_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL CHECK(quantity > 0),
            subtotal REAL NOT NULL,
            FOREIGN KEY(order_id) REFERENCES orders(order_id),
            FOREIGN KEY(food_id) REFERENCES food_menu(food_id)
        )
    """)

    # Sample Food Items
    cursor.execute("SELECT COUNT(*) FROM food_menu")
    count = cursor.fetchone()[0]

    if count == 0:
        food_items = [
            ("Burger", "Fast Food", 120),
            ("Pizza", "Fast Food", 250),
            ("French Fries", "Snacks", 100),
            ("Sandwich", "Snacks", 90),
            ("Cold Coffee", "Beverages", 110),
            ("Pasta", "Italian", 180),
            ("Paneer Tikka", "Indian", 220),
            ("Veg Biryani", "Indian", 160)
        ]

        cursor.executemany("""
            INSERT INTO food_menu
            (food_name, category, price)
            VALUES (?, ?, ?)
        """, food_items)

    conn.commit()
    conn.close()

    print("Database created successfully!")
    print("All four tables are ready!")
    print("Sample food items inserted!")


if __name__ == "__main__":
    create_tables()
