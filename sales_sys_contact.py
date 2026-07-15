def CREATE(cr, db):
        
    cr.execute("CREATE DATABASE IF NOT EXISTS sales_sys")
    
    cr.execute("USE sales_sys")

    # 1. إنشاء جدول الزبائن بكافة الحقول المطلوبة
    cr.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INT AUTO_INCREMENT PRIMARY KEY,
            customer_name VARCHAR(150) NOT NULL,
            total_debt DECIMAL(10, 2) DEFAULT 0.00,
            total_paid DECIMAL(10, 2) DEFAULT 0.00,
            total_remaining DECIMAL(10, 2) DEFAULT 0.00,
            date_created DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 2. إنشاء جدول المنتجات مع تحديد اسم المنتج كحقل فريد (UNIQUE) وإضافة سعر البيع ووقت الإنشاء
    cr.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT AUTO_INCREMENT PRIMARY KEY, 
            name_product VARCHAR(100) NOT NULL UNIQUE, 
            price_product DECIMAL(10, 2) NOT NULL, 
            selling_price DECIMAL(10, 2) DEFAULT 0.00,
            quantity_product INT NOT NULL,
            date_created DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 3. إنشاء جدول الفواتير الآجلة مع ربطه بالزبائن وإضافة حقول الدفع المتبقي والمدفوع
    cr.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INT AUTO_INCREMENT PRIMARY KEY, 
            customer_id INT,
            name_product VARCHAR(100) NOT NULL,
            date_invoice DATETIME DEFAULT CURRENT_TIMESTAMP,
            price_product DECIMAL(10, 2) NOT NULL,
            purchased_quantity INT NOT NULL,
            total_invoice DECIMAL(10, 2) DEFAULT 0.00,
            FOREIGN KEY (customer_id) REFERENCES customers(id) ON UPDATE CASCADE ON DELETE CASCADE
        )
    """)

    # 4. إنشاء جدول المبيعات (bills) مع إضافة عمود وقت الإنشاء تلقائياً
    cr.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name_product VARCHAR(100) NOT NULL,
            quantity DECIMAL(10, 2) NOT NULL, 
            price DECIMAL(10, 2) NOT NULL, 
            total DECIMAL(10, 2) NOT NULL,
            pyment_method ENUM('cash', 'card', 'debit', 'transfer'),
            date_created DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    db.commit()