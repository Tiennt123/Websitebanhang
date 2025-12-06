# 🎯 Hướng Dẫn Thiết Lập MySQL trong XAMPP

## 📋 Bước 1: Cài Đặt XAMPP

1. Tải XAMPP từ: https://www.apachefriends.org/
2. Chọn phiên bản MySQL 8.0+
3. Cài đặt theo hướng dẫn mặc định

## 🚀 Bước 2: Khởi Động XAMPP

1. Mở **XAMPP Control Panel**
2. Nhấn **Start** cho Apache
3. Nhấn **Start** cho MySQL
4. Chờ vài giây, sẽ thấy:
   - Apache: **Green** ✓
   - MySQL: **Green** ✓

## 🔧 Bước 3: Tạo Database

### Cách 1: Dùng phpMyAdmin (Dễ nhất)

1. Mở trình duyệt → http://localhost/phpmyadmin/
2. Đăng nhập (username: `root`, password: để trống)
3. Click **"New"** ở bên trái
4. Nhập tên database: `abcstore`
5. Chọn **Collation**: `utf8mb4_unicode_ci`
6. Click **Create** ✓

### Cách 2: Chạy file SQL

1. Mở phpMyAdmin → Chọn database `abcstore`
2. Click tab **SQL**
3. Dán nội dung từ file `setup_database.sql`
4. Click **Go** ✓

Hoặc từ Terminal:
```bash
mysql -u root -p abcstore < setup_database.sql
```

## 🐍 Bước 4: Cài Đặt Python

1. Mở Terminal (PowerShell hoặc CMD)
2. Cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

## ▶️ Bước 5: Khởi Động Flask Server

1. Mở Terminal trong thư mục dự án
2. Chạy lệnh:

```bash
python botchat_mysql.py
```

3. Chờ xuất hiện:
```
✓ Kết nối MySQL thành công
✓ Tạo bảng dữ liệu thành công
✓ Database đã sẵn sàng
🚀 Server running on http://127.0.0.1:5000
```

## 🌐 Bước 6: Truy Cập Website

1. Mở file `index.html` bằng trình duyệt
2. Website sẽ gọi API từ Flask Server
3. Dữ liệu sẽ được lưu vào MySQL

## 📊 Bước 7: Kiểm Tra Dữ Liệu

### Trong phpMyAdmin:

1. Mở http://localhost/phpmyadmin/
2. Click vào database `abcstore`
3. Xem các bảng:
   - `users` - Tài khoản người dùng
   - `products` - Sản phẩm
   - `orders` - Đơn hàng
   - `reviews` - Đánh giá

### Test API từ Terminal:

```bash
# Lấy danh sách sản phẩm
curl http://localhost:5000/api/products

# Kiểm tra trạng thái server
curl http://localhost:5000/api/health
```

## 🔐 Tài Khoản Admin Mặc Định

- **Username**: `admin`
- **Password**: `3120221057`

## ⚠️ Lỗi Thường Gặp

### 1. "Can't connect to MySQL server"
- ✓ Kiểm tra MySQL đã start trong XAMPP
- ✓ Kiểm tra username/password trong `botchat_mysql.py` (mặc định `root` + trống)

### 2. "Database 'abcstore' doesn't exist"
- ✓ Tạo database `abcstore` trong phpMyAdmin
- ✓ Hoặc chạy file `setup_database.sql`

### 3. "No module named 'mysql'"
- ✓ Chạy: `pip install mysql-connector-python`

### 4. "Địa chỉ đã được sử dụng (Port 5000)"
- ✓ Đổi port trong `botchat_mysql.py`: `app.run(port=5001)`

## 📝 Cấu Hình MySQL trong Python

Tệp `botchat_mysql.py` sử dụng cấu hình mặc định:

```python
db = DatabaseManager(
    host="localhost",      # Địa chỉ MySQL
    user="root",           # Username
    password="",           # Password (để trống nếu không có)
    database="abcstore"    # Tên database
)
```

Nếu bạn đặt mật khẩu cho MySQL, thay đổi:
```python
password="your_password"
```

## 🔄 Cập Nhật Dữ Liệu Cũ (LocalStorage → MySQL)

Nếu muốn chuyển dữ liệu từ tệp JSON cũ sang MySQL:

1. Chạy script `migrate_data.py`:
```bash
python migrate_data.py
```
2. Hoặc nhập lại dữ liệu từ `data/products.js` vào database bằng phpMyAdmin

---

**Chúc bạn thành công! 🎉**

Nếu có vấn đề, kiểm tra:
- XAMPP Control Panel có chạy không?
- MySQL có hiển thị **Green**?
- Có lỗi gì trong Terminal của Flask?
- ✅ Hỗ trợ nhiều user đồng thời
- ✅ Gửi email tự động khi đặt hàng

Nếu có thắc mắc hay lỗi, vui lòng liên hệ!
