# 📌 Retail Inventory Management System

This project demonstrates how to build a real-world retail management system using Python and Supabase/Postgres.
It simulates actual retail operations like managing products, customers, orders, payments, and generating reports.

## 🚀 Features

### 👕 Product Management
- Add new products with SKU, price, stock, and category
- Update, list, and view products
- Check low-stock products and restock

### 👥 Customer Management
- Add, update, delete, and list customers
- Search customers by email or city

### 🛒 Order Management
- Create orders with multiple items
- Show order details
- Cancel orders (restores stock and refunds payment)
- Complete orders (marks as completed and processes payment)

### 💳 Payment Management
- Process payments via Cash, Card, or UPI
- Refund payments for cancelled orders
- Handles datetime serialization for JSON output

### 📊 Reporting
- Top-selling products
- Total revenue last month
- Orders per customer
- Frequent customers based on order count

### 🗄 Supabase/Postgres Database
- Persistent relational data storage for products, customers, orders, payments

### 🖥 Command-Line Interface (CLI)
- Fully menu-driven CLI for easy interaction

# 🛠 How to Run

'''yaml
clone_repo: 
  git clone https://github.com/AnveshAnnepaga/Retail-Inventory-Management-System.git
  cd Retail-Inventory-Management-System

create_virtual_environment: |
  python -m venv venv
  # On macOS/Linux
  source venv/bin/activate
  # On Windows
  venv\Scripts\activate

install_dependencies: 
  pip install -r requirements.txt

set_env_variables: 
  Create a .env file in the project root
  Add your Supabase credentials as per .env.example

run_application: 
  python -m src.cli.main

