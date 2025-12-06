from flask import Flask, request, jsonify
import requests
from flask_cors import CORS
import json
from database import DatabaseManager
import hashlib
import uuid
from datetime import datetime

app = Flask(__name__)
CORS(app)

# ===== CẤU HÌNH =====
API_KEY = "AIzaSyCfjU2q7flG3hiza2MBKXg4SPtaNrMfi80"
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"
headers = {"Content-Type": "application/json"}

# Khởi tạo database
db = DatabaseManager(host="localhost", user="root", password="", database="abcstore")

# ===== HELPERS =====
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def get_db_connection():
    """Lấy kết nối database"""
    if not db.connection or not db.connection.is_connected():
        db.connect()
    return db

# ===== CHATBOT API =====
abcstore_info = """
Tài liệu học cho Chatbot về ABCstore

1. Giới thiệu chung về ABCstore
ABCstore là một cửa hàng chuyên kinh doanh các dòng điện thoại di động của nhiều hãng khác nhau.

2. Thông tin cửa hàng
• Tên cửa hàng: ABCstore
• Chủ sử hữu: Nguyễn Hồng Tiên 
• Địa chỉ: K91, Nguyễn Đình Tứ, Hòa An, Cẩm Lệ, Đà Nẵng
• Số điện thoại: 0397911600
• Facebook: Tien Nguyen

3. Dịch vụ chính
Cung cấp các sản phẩm điện thoại chính hãng, bảo hành toàn quốc, tư vấn lựa chọn điện thoại phù hợp.

4. Cam kết
- Sản phẩm chính hãng, chất lượng cao.
- Giao hàng nhanh chóng và an toàn.
- Bảo hành chính hãng, hỗ trợ sửa chữa nhanh.
- Đổi trả hàng trong vòng 7 ngày nếu có lỗi từ nhà sản xuất.
"""

@app.route('/api/chatbot', methods=['POST'])
def chatbot():
    """API Chatbot AI"""
    try:
        data = request.json
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'Không có tin nhắn'}), 400
        
        payload = {
            "contents": [{
                "parts": [{
                    "text": f"{abcstore_info}\n\nCâu hỏi từ khách hàng: {user_message}"
                }]
            }]
        }
        
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            bot_response = result['candidates'][0]['content']['parts'][0]['text']
            return jsonify({'response': bot_response})
        else:
            return jsonify({'error': 'Lỗi gọi API Gemini'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== USERS API =====
@app.route('/api/users/register', methods=['POST'])
def register_user():
    """Đăng ký tài khoản"""
    try:
        data = request.json
        db_conn = get_db_connection()
        
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        fullname = data.get('fullname', '').strip()
        email = data.get('email', '').strip()
        phone = data.get('phone', '').strip()
        address = data.get('address', '').strip()
        
        if not username or not password:
            return jsonify({'error': 'Username và password không được trống'}), 400
        
        # Kiểm tra user đã tồn tại
        if db_conn.get_user(username):
            return jsonify({'error': 'Username đã tồn tại'}), 400
        
        # Thêm user
        hashed_password = hash_password(password)
        if db_conn.add_user(username, hashed_password, fullname, email, phone, address):
            return jsonify({'success': 'Đăng ký thành công'}), 201
        else:
            return jsonify({'error': 'Lỗi đăng ký'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/login', methods=['POST'])
def login_user():
    """Đăng nhập"""
    try:
        data = request.json
        db_conn = get_db_connection()
        
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        user = db_conn.get_user(username)
        if not user:
            return jsonify({'error': 'Sai tên đăng nhập hoặc mật khẩu'}), 401
        
        hashed_password = hash_password(password)
        if user['password'] != hashed_password:
            return jsonify({'error': 'Sai tên đăng nhập hoặc mật khẩu'}), 401
        
        return jsonify({
            'success': 'Đăng nhập thành công',
            'user': {
                'id': user['id'],
                'username': user['username'],
                'fullname': user['fullname'],
                'email': user['email'],
                'is_admin': user['is_admin']
            }
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user_info(user_id):
    """Lấy thông tin user"""
    try:
        db_conn = get_db_connection()
        cursor = db_conn.connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        
        if not user:
            return jsonify({'error': 'Không tìm thấy user'}), 404
        
        return jsonify(user), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user_info(user_id):
    """Cập nhật thông tin user"""
    try:
        data = request.json
        db_conn = get_db_connection()
        
        if db_conn.update_user(user_id, **data):
            return jsonify({'success': 'Cập nhật thành công'}), 200
        else:
            return jsonify({'error': 'Lỗi cập nhật'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== PRODUCTS API =====
@app.route('/api/products', methods=['GET'])
def get_products():
    """Lấy danh sách sản phẩm"""
    try:
        db_conn = get_db_connection()
        products = db_conn.get_all_products()
        return jsonify(products), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products/<product_id>', methods=['GET'])
def get_product_detail(product_id):
    """Lấy chi tiết sản phẩm"""
    try:
        db_conn = get_db_connection()
        product = db_conn.get_product(product_id)
        
        if not product:
            return jsonify({'error': 'Không tìm thấy sản phẩm'}), 404
        
        # Lấy đánh giá
        reviews = db_conn.get_product_reviews(product_id)
        rating_info = db_conn.get_product_average_rating(product_id)
        
        product['reviews'] = reviews
        product['rating_info'] = rating_info
        
        return jsonify(product), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products/company/<company>', methods=['GET'])
def get_products_by_company(company):
    """Lấy sản phẩm theo hãng"""
    try:
        db_conn = get_db_connection()
        products = db_conn.get_products_by_company(company)
        return jsonify(products), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products', methods=['POST'])
def add_product_admin():
    """Thêm sản phẩm (admin)"""
    try:
        data = request.json
        db_conn = get_db_connection()
        
        product_id = data.get('id') or str(uuid.uuid4())
        
        if db_conn.add_product(
            product_id,
            data.get('name'),
            data.get('company'),
            data.get('price'),
            data.get('old_price'),
            data.get('image'),
            data.get('description'),
            json.dumps(data.get('specs', {})),
            data.get('type'),
            data.get('warranty')
        ):
            return jsonify({'success': 'Thêm sản phẩm thành công', 'id': product_id}), 201
        else:
            return jsonify({'error': 'Lỗi thêm sản phẩm'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products/<product_id>', methods=['PUT'])
def update_product_admin(product_id):
    """Cập nhật sản phẩm (admin)"""
    try:
        data = request.json
        db_conn = get_db_connection()
        
        if db_conn.update_product(product_id, **data):
            return jsonify({'success': 'Cập nhật sản phẩm thành công'}), 200
        else:
            return jsonify({'error': 'Lỗi cập nhật'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products/<product_id>', methods=['DELETE'])
def delete_product_admin(product_id):
    """Xoá sản phẩm (admin)"""
    try:
        db_conn = get_db_connection()
        
        if db_conn.delete_product(product_id):
            return jsonify({'success': 'Xoá sản phẩm thành công'}), 200
        else:
            return jsonify({'error': 'Lỗi xoá'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== ORDERS API =====
@app.route('/api/orders', methods=['POST'])
def create_order():
    """Tạo đơn hàng"""
    try:
        data = request.json
        db_conn = get_db_connection()
        
        order_id = str(uuid.uuid4())[:13]
        user_id = data.get('user_id')
        items = data.get('items', [])
        total_price = data.get('total_price', 0)
        
        if db_conn.add_order(
            order_id,
            user_id,
            'Đang chờ xử lý',
            data.get('receiver_name'),
            data.get('receiver_phone'),
            data.get('receiver_address'),
            data.get('receiver_email'),
            data.get('payment_method'),
            total_price,
            items
        ):
            return jsonify({'success': 'Tạo đơn hàng thành công', 'order_id': order_id}), 201
        else:
            return jsonify({'error': 'Lỗi tạo đơn hàng'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/<user_id>', methods=['GET'])
def get_user_orders(user_id):
    """Lấy đơn hàng của user"""
    try:
        db_conn = get_db_connection()
        orders = db_conn.get_user_orders(user_id)
        return jsonify(orders), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/all', methods=['GET'])
def get_all_orders_admin():
    """Lấy tất cả đơn hàng (admin)"""
    try:
        db_conn = get_db_connection()
        orders = db_conn.get_all_orders()
        return jsonify(orders), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/<order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    """Cập nhật trạng thái đơn hàng"""
    try:
        data = request.json
        db_conn = get_db_connection()
        status = data.get('status')
        
        if db_conn.update_order_status(order_id, status):
            return jsonify({'success': 'Cập nhật trạng thái thành công'}), 200
        else:
            return jsonify({'error': 'Lỗi cập nhật'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/<order_id>', methods=['DELETE'])
def delete_order_admin(order_id):
    """Xoá đơn hàng (admin)"""
    try:
        db_conn = get_db_connection()
        
        if db_conn.delete_order(order_id):
            return jsonify({'success': 'Xoá đơn hàng thành công'}), 200
        else:
            return jsonify({'error': 'Lỗi xoá'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== REVIEWS API =====
@app.route('/api/reviews', methods=['POST'])
def add_review():
    """Thêm đánh giá"""
    try:
        data = request.json
        db_conn = get_db_connection()
        
        if db_conn.add_review(
            data.get('product_id'),
            data.get('user_id'),
            data.get('rating'),
            data.get('comment')
        ):
            return jsonify({'success': 'Thêm đánh giá thành công'}), 201
        else:
            return jsonify({'error': 'Lỗi thêm đánh giá'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reviews/product/<product_id>', methods=['GET'])
def get_reviews(product_id):
    """Lấy đánh giá sản phẩm"""
    try:
        db_conn = get_db_connection()
        reviews = db_conn.get_product_reviews(product_id)
        return jsonify(reviews), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== HELPER ROUTES =====
@app.route('/api/health', methods=['GET'])
def health_check():
    """Kiểm tra trạng thái server"""
    try:
        db_conn = get_db_connection()
        return jsonify({'status': 'OK', 'database': 'Connected' if db_conn.connection.is_connected() else 'Disconnected'}), 200
    except:
        return jsonify({'status': 'OK', 'database': 'Error'}), 200

if __name__ == '__main__':
    # Kết nối database
    if db.connect():
        db.create_tables()
        print("✓ Database đã sẵn sàng")
    else:
        print("✗ Không thể kết nối database")
    
    print("🚀 Server running on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
