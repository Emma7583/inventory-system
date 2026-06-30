# Inventory & Supply Chain Management System

A web-based inventory and supply chain management dashboard built with Python Flask. Tracks stock levels, supplier performance, purchase orders, and reorder alerts across multiple warehouses.

## Features

### Inventory Tracking

- Real-time stock levels across 4 warehouse locations
- 36 products across 6 categories (Electronics, Stationery, Household Goods, Building Materials, Food & Beverages, Textiles)
- Automatic low stock and out-of-stock detection based on reorder levels
- Searchable product catalog by name, SKU, or category

### Supply Chain Visibility

- Supplier database with lead times and reliability scores
- Purchase order tracking with status (Pending, Shipped, Delivered)
- Supplier performance comparison

### Analytics Dashboard

- Inventory value breakdown by category
- 30-day stock movement trend (stock in vs stock out)
- Supplier reliability scoring chart
- Purchase order status distribution

### Reorder Management

- Automatic flagging of products below reorder level
- Linked supplier and lead time information for fast reordering decisions

## How to Run

1. Install Python 3 on your computer
1. Install Flask:
   pip install flask
1. Navigate to this folder in your terminal
1. Run the application:
   python app.py
1. Open your browser and go to:
   <http://127.0.0.1:5000>

## Technologies Used

- Python 3
- Flask (web framework)
- SQLite3 (database)
- HTML5 and CSS3
- JavaScript
- Chart.js (data visualization)

## Database Schema

- suppliers - supplier contact info, lead time, and reliability score
- products - SKU, category, pricing, stock levels, reorder thresholds, warehouse location
- stock_movements - historical record of stock in/out/return transactions
- purchase_orders - orders placed with suppliers and their delivery status

## Information Systems Context

This project demonstrates core Information Systems concepts including database normalization, multi-table relational design, supply chain data flows, and decision support through automated reorder alerts. It reflects how enterprise systems support inventory and procurement decision-making in real organizations.

## Author

Emmanuel Owusu Adu
Computer Science Graduate | Researcher in Health Informatics, Information Systems, and Information Science
<https://www.linkedin.com/in/emmanuel-owusu-adu-037084341>