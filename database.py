import mysql.connector
from mysql.connector import Error
import json
from datetime import datetime

class DatabaseManager:
    def __init__(self, host="localhost", user="root", password="", database="abcstore"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
    
    def connect(self):
        """Kết nối tới MySQL"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print(f"✓ Kết nối MySQL thành công")
            return True
        except Error as e:
            print(f"✗ Lỗi kết nối MySQL: {e}")
            return False
    
    def close(self):
        """Đóng kết nối"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✓ Đóng kết nối MySQL")
    
    def create_tables(self):
        """Tạo các bảng cần thiết"""
        try:
            cursor = self.connection.cursor()
            
            # Bảng khách hàng
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    fullname VARCHAR(100),
                    email VARCHAR(100),
                    phone VARCHAR(20),
                    address TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_admin BOOLEAN DEFAULT FALSE
                )
            """)
            
            # Bảng sản phẩm
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id VARCHAR(50) PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    company VARCHAR(50),
                    price DECIMAL(15, 2),
                    old_price DECIMAL(15, 2),
                    image VARCHAR(255),
                    description TEXT,
                    specs TEXT,
                    type VARCHAR(50),
                    warranty VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Bảng đơn hàng
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id VARCHAR(50) PRIMARY KEY,
                    user_id INT,
                    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    status VARCHAR(50),
                    receiver_name VARCHAR(100),
                    receiver_phone VARCHAR(20),
                    receiver_address TEXT,
                    receiver_email VARCHAR(100),
                    payment_method VARCHAR(50),
                    total_price DECIMAL(15, 2),
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)
            
            # Bảng chi tiết đơn hàng
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS order_items (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    order_id VARCHAR(50),
                    product_id VARCHAR(50),
                    quantity INT,
                    price DECIMAL(15, 2),
                    FOREIGN KEY (order_id) REFERENCES orders(id),
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            """)
            
            # Bảng đánh giá
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS reviews (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    product_id VARCHAR(50),
                    user_id INT,
                    rating INT,
                    comment TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products(id),
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)
            
            self.connection.commit()
            print("✓ Tạo bảng dữ liệu thành công")
            return True
        except Error as e:
            print(f"✗ Lỗi tạo bảng: {e}")
            return False
    
    # ===== USERS =====
    def add_user(self, username, password, fullname, email, phone, address):
        try:
            cursor = self.connection.cursor()
            cursor.execute("""
                INSERT INTO users (username, password, fullname, email, phone, address)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (username, password, fullname, email, phone, address))
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi thêm user: {e}")
            return False
    
    def get_user(self, username):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            return cursor.fetchone()
        except Error as e:
            print(f"Lỗi lấy user: {e}")
            return None
    
    def get_all_users(self):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users")
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy danh sách users: {e}")
            return []
    
    def update_user(self, user_id, fullname=None, email=None, phone=None, address=None):
        try:
            cursor = self.connection.cursor()
            updates = []
            params = []
            
            if fullname:
                updates.append("fullname = %s")
                params.append(fullname)
            if email:
                updates.append("email = %s")
                params.append(email)
            if phone:
                updates.append("phone = %s")
                params.append(phone)
            if address:
                updates.append("address = %s")
                params.append(address)
            
            if updates:
                params.append(user_id)
                query = f"UPDATE users SET {', '.join(updates)} WHERE id = %s"
                cursor.execute(query, tuple(params))
                self.connection.commit()
                return True
            return False
        except Error as e:
            print(f"Lỗi cập nhật user: {e}")
            return False
    
    def delete_user(self, user_id):
        try:
            cursor = self.connection.cursor()
            cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi xóa user: {e}")
            return False
    
    # ===== PRODUCTS =====
    def add_product(self, product_id, name, company, price, old_price, image, description, specs, product_type, warranty):
        try:
            cursor = self.connection.cursor()
            cursor.execute("""
                INSERT INTO products (id, name, company, price, old_price, image, description, specs, type, warranty)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (product_id, name, company, price, old_price, image, description, specs, product_type, warranty))
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi thêm sản phẩm: {e}")
            return False
    
    def get_product(self, product_id):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM products WHERE id = %s", (product_id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Lỗi lấy sản phẩm: {e}")
            return None
    
    def get_all_products(self):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM products")
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy danh sách sản phẩm: {e}")
            return []
    
    def get_products_by_company(self, company):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM products WHERE company = %s", (company,))
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy sản phẩm theo hãng: {e}")
            return []
    
    def update_product(self, product_id, **kwargs):
        try:
            cursor = self.connection.cursor()
            allowed_fields = ['name', 'price', 'old_price', 'image', 'description', 'specs', 'warranty']
            updates = []
            params = []
            
            for field, value in kwargs.items():
                if field in allowed_fields and value is not None:
                    updates.append(f"{field} = %s")
                    params.append(value)
            
            if updates:
                params.append(product_id)
                query = f"UPDATE products SET {', '.join(updates)} WHERE id = %s"
                cursor.execute(query, tuple(params))
                self.connection.commit()
                return True
            return False
        except Error as e:
            print(f"Lỗi cập nhật sản phẩm: {e}")
            return False
    
    def delete_product(self, product_id):
        try:
            cursor = self.connection.cursor()
            cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi xóa sản phẩm: {e}")
            return False
    
    # ===== ORDERS =====
    def add_order(self, order_id, user_id, status, receiver_name, receiver_phone, receiver_address, receiver_email, payment_method, total_price, items):
        try:
            cursor = self.connection.cursor()
            
            # Thêm đơn hàng
            cursor.execute("""
                INSERT INTO orders (id, user_id, status, receiver_name, receiver_phone, receiver_address, receiver_email, payment_method, total_price)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (order_id, user_id, status, receiver_name, receiver_phone, receiver_address, receiver_email, payment_method, total_price))
            
            # Thêm chi tiết đơn hàng
            for item in items:
                cursor.execute("""
                    INSERT INTO order_items (order_id, product_id, quantity, price)
                    VALUES (%s, %s, %s, %s)
                """, (order_id, item['product_id'], item['quantity'], item['price']))
            
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi thêm đơn hàng: {e}")
            return False
    
    def get_order(self, order_id):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT o.*, 
                       JSON_ARRAYAGG(JSON_OBJECT('product_id', oi.product_id, 'quantity', oi.quantity, 'price', oi.price)) as items
                FROM orders o
                LEFT JOIN order_items oi ON o.id = oi.order_id
                WHERE o.id = %s
                GROUP BY o.id
            """, (order_id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Lỗi lấy đơn hàng: {e}")
            return None
    
    def get_user_orders(self, user_id):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT o.*, 
                       JSON_ARRAYAGG(JSON_OBJECT('product_id', oi.product_id, 'quantity', oi.quantity, 'price', oi.price)) as items
                FROM orders o
                LEFT JOIN order_items oi ON o.id = oi.order_id
                WHERE o.user_id = %s
                GROUP BY o.id
                ORDER BY o.order_date DESC
            """, (user_id,))
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy đơn hàng của user: {e}")
            return []
    
    def get_all_orders(self):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT o.*, 
                       JSON_ARRAYAGG(JSON_OBJECT('product_id', oi.product_id, 'quantity', oi.quantity, 'price', oi.price)) as items
                FROM orders o
                LEFT JOIN order_items oi ON o.id = oi.order_id
                GROUP BY o.id
                ORDER BY o.order_date DESC
            """)
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy danh sách đơn hàng: {e}")
            return []
    
    def update_order_status(self, order_id, status):
        try:
            cursor = self.connection.cursor()
            cursor.execute("UPDATE orders SET status = %s WHERE id = %s", (status, order_id))
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi cập nhật trạng thái đơn hàng: {e}")
            return False
    
    def delete_order(self, order_id):
        try:
            cursor = self.connection.cursor()
            cursor.execute("DELETE FROM order_items WHERE order_id = %s", (order_id,))
            cursor.execute("DELETE FROM orders WHERE id = %s", (order_id,))
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi xóa đơn hàng: {e}")
            return False
    
    # ===== REVIEWS =====
    def add_review(self, product_id, user_id, rating, comment):
        try:
            cursor = self.connection.cursor()
            cursor.execute("""
                INSERT INTO reviews (product_id, user_id, rating, comment)
                VALUES (%s, %s, %s, %s)
            """, (product_id, user_id, rating, comment))
            self.connection.commit()
            return True
        except Error as e:
            print(f"Lỗi thêm đánh giá: {e}")
            return False
    
    def get_product_reviews(self, product_id):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT r.*, u.fullname, u.username
                FROM reviews r
                JOIN users u ON r.user_id = u.id
                WHERE r.product_id = %s
                ORDER BY r.created_at DESC
            """, (product_id,))
            return cursor.fetchall()
        except Error as e:
            print(f"Lỗi lấy đánh giá sản phẩm: {e}")
            return []
    
    def get_product_average_rating(self, product_id):
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT AVG(rating) as avg_rating, COUNT(*) as total_reviews
                FROM reviews
                WHERE product_id = %s
            """, (product_id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Lỗi lấy rating trung bình: {e}")
            return None
