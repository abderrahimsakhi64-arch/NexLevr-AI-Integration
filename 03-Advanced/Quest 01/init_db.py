
import sqlite3
from pathlib import Path


# Locate the database in the project folder
DB_PATH = Path(__file__).resolve().with_name("business.db")


# Connect to the database
connection = sqlite3.connect(DB_PATH)

try:
    cursor = connection.cursor()

    # Create the products table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL,
        description TEXT
    )
    """)

    # Check whether products already exist
    cursor.execute("SELECT COUNT(*) FROM products")
    product_count = cursor.fetchone()[0]

    if product_count == 0:

        # Sample products
        products = [
            ("Arduino Uno R3", "Microcontrollers", 150, 20, "Arduino development board"),
            ("ESP32", "Microcontrollers", 95, 15, "WiFi and Bluetooth development board"),
            ("Relay Module 5V", "Components", 35, 0, "5V single channel relay module"),
            ("HC-SR04 Sensor", "Sensors", 25, 30, "Ultrasonic distance sensor"),
            ("12V Power Supply", "Power Supplies", 80, 8, "12V DC power adapter")
        ]

        cursor.executemany("""
        INSERT INTO products (name, category, price, stock, description)
        VALUES (?, ?, ?, ?, ?)
        """, products)

        connection.commit()

        print("Database initialized successfully!")
        print("5 sample products inserted.")

    else:
        print("Database already contains products.")
        print("No duplicate products inserted.")

finally:
    connection.close()
