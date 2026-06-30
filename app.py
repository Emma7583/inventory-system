# ============================================
# INVENTORY & SUPPLY CHAIN MANAGEMENT SYSTEM
# Building Real Information Systems Projects
# By Emmanuel Owusu Adu
# ============================================

from flask import Flask, render_template, jsonify, request
import sqlite3
from datetime import datetime, timedelta
import random

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("inventory.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_database():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS suppliers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            contact_person TEXT,
            phone TEXT,
            email TEXT,
            lead_time_days INTEGER NOT NULL,
            reliability_score REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_price REAL NOT NULL,
            quantity_in_stock INTEGER NOT NULL,
            reorder_level INTEGER NOT NULL,
            reorder_quantity INTEGER NOT NULL,
            warehouse_location TEXT NOT NULL,
            supplier_id INTEGER NOT NULL,
            FOREIGN KEY (supplier_id) REFERENCES suppliers (id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_movements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            movement_type TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            reference TEXT,
            movement_date TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS purchase_orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            supplier_id INTEGER NOT NULL,
            quantity_ordered INTEGER NOT NULL,
            unit_cost REAL NOT NULL,
            status TEXT DEFAULT 'Pending',
            order_date TEXT NOT NULL,
            expected_delivery TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products (id),
            FOREIGN KEY (supplier_id) REFERENCES suppliers (id)
        )
    """)

    conn.commit()
    seed_data(cursor, conn)
    conn.close()


def seed_data(cursor, conn):
    cursor.execute("SELECT COUNT(*) FROM suppliers")
    if cursor.fetchone()[0] > 0:
        return

    suppliers = [
        ("Accra Trade Suppliers Ltd", "Kwame Asante", "0244123456", "sales@accratradesuppliers.com", 5, 4.5),
        ("Kumasi Wholesale Group", "Ama Boateng", "0277234567", "info@kumasiwholesale.com", 7, 4.2),
        ("Tema Port Distributors", "Yaw Mensah", "0208345678", "orders@temaport.com", 3, 4.8),
        ("Northern Regional Supplies", "Fatima Alhassan", "0244456789", "contact@northernsupplies.com", 10, 3.9),
        ("Takoradi Import Export", "Joseph Owusu", "0277567890", "sales@takoradiimport.com", 6, 4.4),
    ]

    cursor.executemany("""
        INSERT INTO suppliers (name, contact_person, phone, email, lead_time_days, reliability_score)
        VALUES (?, ?, ?, ?, ?, ?)
    """, suppliers)
    conn.commit()

    categories = ["Electronics", "Stationery", "Household Goods", "Building Materials", "Food & Beverages", "Textiles"]
    warehouses = ["Warehouse A - Accra", "Warehouse B - Kumasi", "Warehouse C - Tema", "Warehouse D - Takoradi"]

    product_names = {
        "Electronics": ["LED Bulb 12W", "USB Charger Cable", "Power Bank 10000mAh", "Bluetooth Speaker", "Extension Socket", "Phone Screen Protector"],
        "Stationery": ["A4 Paper Ream", "Ballpoint Pens (Box)", "Exercise Books", "Stapler", "File Folders", "Whiteboard Markers"],
        "Household Goods": ["Plastic Buckets", "Cleaning Detergent", "Bath Towels", "Kitchen Utensil Set", "Storage Containers", "Mosquito Nets"],
        "Building Materials": ["Cement Bags (50kg)", "Roofing Nails", "PVC Pipes", "Paint Buckets (5L)", "Wood Planks", "Steel Rods"],
        "Food & Beverages": ["Rice Bags (25kg)", "Cooking Oil (5L)", "Canned Tomatoes", "Bottled Water Crates", "Sugar Bags (50kg)", "Tea Bags (Box)"],
        "Textiles": ["Cotton Fabric Rolls", "School Uniforms", "Bed Sheets", "Ankara Prints", "Work Overalls", "Curtains"],
    }

    products = []
    sku_counter = 1000

    for category in categories:
        for name in product_names[category]:
            sku_counter += 1
            unit_price = round(random.uniform(5, 250), 2)
            quantity = random.randint(0, 500)
            reorder_level = random.randint(20, 80)
            reorder_quantity = random.randint(100, 300)
            warehouse = random.choice(warehouses)
            supplier_id = random.randint(1, 5)

            products.append((
                f"SKU-{sku_counter}", name, category, unit_price,
                quantity, reorder_level, reorder_quantity, warehouse, supplier_id
            ))

    cursor.executemany("""
        INSERT INTO products (sku, name, category, unit_price, quantity_in_stock, reorder_level, reorder_quantity, warehouse_location, supplier_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, products)
    conn.commit()

    cursor.execute("SELECT id FROM products")
    product_ids = [row["id"] for row in cursor.fetchall()]

    movements = []
    movement_types = ["Stock In", "Stock Out", "Stock In", "Stock Out", "Stock Out", "Return"]
    start_date = datetime.now() - timedelta(days=60)

    for _ in range(300):
        product_id = random.choice(product_ids)
        movement_type = random.choice(movement_types)
        quantity = random.randint(5, 100)
        movement_date = (start_date + timedelta(days=random.randint(0, 60))).strftime("%Y-%m-%d")
        reference = f"REF-{random.randint(1000,9999)}"
        movements.append((product_id, movement_type, quantity, reference, movement_date))

    cursor.executemany("""
        INSERT INTO stock_movements (product_id, movement_type, quantity, reference, movement_date)
        VALUES (?, ?, ?, ?, ?)
    """, movements)
    conn.commit()

    cursor.execute("""
        SELECT id, supplier_id, unit_price FROM products WHERE quantity_in_stock < reorder_level
    """)
    low_stock = cursor.fetchall()

    orders = []
    statuses = ["Pending", "Shipped", "Delivered"]
    for row in low_stock:
        order_date = (datetime.now() - timedelta(days=random.randint(0, 10))).strftime("%Y-%m-%d")
        expected = (datetime.now() + timedelta(days=random.randint(2, 10))).strftime("%Y-%m-%d")
        orders.append((
            row["id"], row["supplier_id"], random.randint(100, 300),
            row["unit_price"] * 0.7, random.choice(statuses), order_date, expected
        ))

    cursor.executemany("""
        INSERT INTO purchase_orders (product_id, supplier_id, quantity_ordered, unit_cost, status, order_date, expected_delivery)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, orders)
    conn.commit()


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/summary")
def get_summary():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) as total FROM products")
    total_products = cursor.fetchone()["total"]

    cursor.execute("SELECT SUM(quantity_in_stock * unit_price) as total FROM products")
    total_value = cursor.fetchone()["total"] or 0

    cursor.execute("SELECT COUNT(*) as total FROM products WHERE quantity_in_stock < reorder_level")
    low_stock = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) as total FROM products WHERE quantity_in_stock = 0")
    out_of_stock = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) as total FROM suppliers")
    total_suppliers = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) as total FROM purchase_orders WHERE status != 'Delivered'")
    pending_orders = cursor.fetchone()["total"]

    conn.close()
    return jsonify({
        "total_products": total_products,
        "total_value": round(total_value, 2),
        "low_stock": low_stock,
        "out_of_stock": out_of_stock,
        "total_suppliers": total_suppliers,
        "pending_orders": pending_orders
    })


@app.route("/api/stock-by-category")
def stock_by_category():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT category, SUM(quantity_in_stock) as total_qty, SUM(quantity_in_stock * unit_price) as total_value
        FROM products
        GROUP BY category
        ORDER BY total_value DESC
    """)
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(data)


@app.route("/api/low-stock-products")
def low_stock_products():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.*, s.name as supplier_name, s.lead_time_days
        FROM products p
        JOIN suppliers s ON p.supplier_id = s.id
        WHERE p.quantity_in_stock < p.reorder_level
        ORDER BY p.quantity_in_stock ASC
    """)
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(data)


@app.route("/api/stock-movements-trend")
def stock_movements_trend():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT movement_date, movement_type, SUM(quantity) as total_qty
        FROM stock_movements
        GROUP BY movement_date, movement_type
        ORDER BY movement_date
    """)
    rows = cursor.fetchall()
    conn.close()

    result = {}
    for row in rows:
        date = row["movement_date"]
        if date not in result:
            result[date] = {"Stock In": 0, "Stock Out": 0, "Return": 0}
        result[date][row["movement_type"]] = result[date].get(row["movement_type"], 0) + row["total_qty"]

    sorted_dates = sorted(result.keys())[-30:]
    return jsonify({
        "dates": sorted_dates,
        "stock_in": [result[d]["Stock In"] for d in sorted_dates],
        "stock_out": [result[d]["Stock Out"] for d in sorted_dates],
    })


@app.route("/api/supplier-performance")
def supplier_performance():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.name, s.lead_time_days, s.reliability_score,
               COUNT(po.id) as total_orders,
               SUM(CASE WHEN po.status = 'Delivered' THEN 1 ELSE 0 END) as delivered_orders
        FROM suppliers s
        LEFT JOIN purchase_orders po ON s.id = po.supplier_id
        GROUP BY s.id
    """)
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(data)


@app.route("/api/purchase-orders")
def purchase_orders():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT po.*, p.name as product_name, p.sku, s.name as supplier_name
        FROM purchase_orders po
        JOIN products p ON po.product_id = p.id
        JOIN suppliers s ON po.supplier_id = s.id
        ORDER BY po.order_date DESC
    """)
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(data)


@app.route("/api/products")
def all_products():
    search = request.args.get("q", "")
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.*, s.name as supplier_name
        FROM products p
        JOIN suppliers s ON p.supplier_id = s.id
        WHERE p.name LIKE ? OR p.sku LIKE ? OR p.category LIKE ?
        ORDER BY p.name
    """, (f"%{search}%", f"%{search}%", f"%{search}%"))
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(data)


if __name__ == "__main__":
    create_database()
    print("Inventory & Supply Chain Management System starting...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    app.run(debug=True)
