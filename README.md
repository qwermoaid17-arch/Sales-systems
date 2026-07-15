
```markdown
# 🛒 Advanced Sales Management System

Welcome to the **Advanced Sales Management System** repository! This is a complete, robust, and integrated software system built using **Python** and **MySQL** database to manage sales operations, products, invoices, customer debts, and extract accurate, advanced financial reports and statistics.

This project exceeds **2100 lines of code** of clean, organized, and well-structured code, with a high focus on error handling and input data validation to ensure 100% system stability during operation.

---

## 🚀 Key Features

* **📦 Inventory & Product Management:**
  * Add new products with price, selling price, and available quantity.
  * Dynamically update product details (Name, Price, Selling Price, Quantity).
  * Smart alert system for low-stock products (quantity less than or equal to 5 units).

* **🧾 Invoice & Sales Management:**
  * Record sales invoices with support for multiple payment methods (Cash, Card, Debt, Bank Transfer).
  * Automatically calculate totals and values based on quantities sold and product prices.

* **👥 Customer & Debt Management:**
  * Register customer data and track their accounts.
  * Automatically link deferred (credit) invoices to the debts and customers tables.
  * Precise query system to view the remaining debt for each customer.

* **📊 Advanced Statistics & Reporting System:**
  * Calculate total and net profits for custom periods (All, Today, This Week, This Month).
  * Display best-selling products sorted in descending order.
  * Peak-time analysis (Most Active Times) to identify the most active hours and days for sales based on historical invoice data.

---

## 🛠️ Installation & Setup

### 1. Prerequisites
* **Python 3.x** environment.
* **MySQL Server** (You can use XAMPP or MySQL Workbench).

### 2. Dependencies
You need to install the MySQL connector for Python using the following command:
```bash
pip install mysql-connector-python
```

### 3. Database Setup
Create a new MySQL database and use the following tables to build the schema:
* `products` (id, name_product, quantity_product, price_product, purchasing_price, date_created)
* `bills` (id, name_product, quantity, price, total, pyment_method, date_created)
* `customers` (id, customer_name, customer_phone, debt_limit)
* `invoices` (id, customer_id, name_product, price_product, date_invoice, purchased_quantity, total_invoice)

---

## 📁 Project Structure

* `sales_sys_func.py`: The core file containing all logical functions, input validation processes (such as `check_4` and `check_5`), complex SQL queries, and table JOINs.
* `main.py`: (The main file to run the command-line interface to control the system).

---

## 🔮 Future Roadmap

By God's will (إن شاء الله), we aim to develop this system in the future to include:
1. Converting the command-line interface into a Graphical User Interface (GUI) using Tkinter or PyQt, God willing (بإذن الله).
2. Building a RESTful API to connect the system with web and mobile applications, God willing (بإذن الله).
3. Supporting advanced visual reports and charts, by God's will (إن شاء الله).

---

### 👨‍💻 Developed by:
**Moayad Alkormaje** - A  Backend Developer .
```
