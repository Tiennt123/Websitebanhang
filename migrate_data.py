"""
Script để chuyển dữ liệu từ JSON cũ sang MySQL
Chạy: python migrate_data.py
"""

import json
import sys
sys.path.append('.')
from database import DatabaseManager

def migrate_products():
    """Chuyển dữ liệu sản phẩm từ products.js sang MySQL"""
    db = DatabaseManager()
    
    if not db.connect():
        print("✗ Không thể kết nối database")
        return
    
    try:
        # Đọc file products.js
        with open('data/products.js', 'r', encoding='utf-8') as f:
            content = f.read()
            # Loại bỏ "var list_products = " và các ký tự không cần
            content = content.replace('var list_products = ', '').strip()
            if content.endswith(';'):
                content = content[:-1]
            
            products = json.loads(content)
        
        print(f"📖 Đã đọc {len(products)} sản phẩm từ products.js")
        
        # Chuyển sang MySQL
        count = 0
        for product in products:
            db.add_product(
                product.get('ma', f"prod_{count}"),
                product.get('name', ''),
                product.get('company', ''),
                float(product.get('price', 0)) if product.get('price') else None,
                float(product.get('oldPrice', 0)) if product.get('oldPrice') else None,
                product.get('img', ''),
                product.get('description', ''),
                json.dumps(product.get('specs', {})),
                product.get('type', ''),
                product.get('warranty', '')
            )
            count += 1
        
        print(f"✓ Đã chuyển {count} sản phẩm vào MySQL")
    
    except Exception as e:
        print(f"✗ Lỗi migrate sản phẩm: {e}")
    
    finally:
        db.close()

def migrate_users():
    """Chuyển dữ liệu khách hàng"""
    db = DatabaseManager()
    
    if not db.connect():
        print("✗ Không thể kết nối database")
        return
    
    try:
        # Tạo vài tài khoản mẫu nếu cần
        print("✓ Tài khoản admin đã được tạo sẵn")
        print("  Username: admin")
        print("  Password: 3120221057")
    
    except Exception as e:
        print(f"✗ Lỗi migrate users: {e}")
    
    finally:
        db.close()

def migrate_orders():
    """Chuyển dữ liệu đơn hàng từ orders.json"""
    db = DatabaseManager()
    
    if not db.connect():
        print("✗ Không thể kết nối database")
        return
    
    try:
        # Đọc file orders.json
        with open('data/orders.json', 'r', encoding='utf-8') as f:
            orders = json.load(f)
        
        print(f"📖 Đã đọc {len(orders)} đơn hàng từ orders.json")
        
        # Chuyển sang MySQL
        count = 0
        for order in orders:
            items = []
            for sp in order.get('sp', []):
                items.append({
                    'product_id': sp.get('ma', ''),
                    'quantity': sp.get('soluong', 1),
                    'price': 0
                })
            
            db.add_order(
                order.get('_id', f"order_{count}"),
                None,  # user_id (chưa biết)
                order.get('tinhTrang', 'Đang chờ xử lý'),
                order.get('nguoinhan', {}).get('hoten', ''),
                order.get('nguoinhan', {}).get('sdt', ''),
                order.get('nguoinhan', {}).get('diachi', ''),
                order.get('nguoinhan', {}).get('email', ''),
                order.get('phuongthuc', ''),
                0,  # total_price (tính lại nếu cần)
                items
            )
            count += 1
        
        print(f"✓ Đã chuyển {count} đơn hàng vào MySQL")
    
    except FileNotFoundError:
        print("⚠️  File orders.json không tồn tại, bỏ qua")
    except Exception as e:
        print(f"✗ Lỗi migrate đơn hàng: {e}")
    
    finally:
        db.close()

def main():
    print("=" * 60)
    print("🔄 CHUYỂN DỮ LIỆU TỪ JSON SANG MYSQL")
    print("=" * 60)
    
    print("\n1️⃣  Chuyển sản phẩm...")
    migrate_products()
    
    print("\n2️⃣  Tạo tài khoản...")
    migrate_users()
    
    print("\n3️⃣  Chuyển đơn hàng...")
    migrate_orders()
    
    print("\n" + "=" * 60)
    print("✓ Hoàn tất migration!")
    print("=" * 60)

if __name__ == "__main__":
    main()
