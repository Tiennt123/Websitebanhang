# BÁO CÁO THỰC TẬP TỐT NGHIỆP

Đồ án môn Thực tập Tốt nghiệp – Xây dựng website bán điện thoại tích hợp chatbot AI hỗ trợ khách hàng.

Giao diện thân thiện, dễ sử dụng, chức năng đầy đủ.

## Chức năng **Cơ bản**

- Trang chủ hiển thị đẹp, các sản phẩm được chia theo nhiều tiêu chí: nổi bật, mới, khuyến mãi, giá rẻ, ...
- Tìm kiếm/lọc/sắp xếp sản phẩm theo hãng, giá, tên, khuyến mãi, đánh giá, số sao, ...
- Đăng ký, đăng nhập tài khoản người dùng.
- Quản lý giỏ hàng, xem lịch sử mua hàng.
- Trang chi tiết sản phẩm, giao diện **gợi ý sản phẩm tương tự**.
- Chatbot AI hỗ trợ tư vấn chọn điện thoại, giới thiệu sản phẩm, giải đáp thắc mắc cho khách hàng.

## Chức năng **ADMIN**

- **Thống kê** số lượng sản phẩm bán ra, doanh thu theo từng hãng điện thoại.
- Quản lý **sản phẩm**: tìm kiếm, lọc, thêm, sửa, xoá sản phẩm.
- Quản lý **đơn hàng**: tìm kiếm, lọc, duyệt đơn, huỷ đơn hàng.
- Quản lý **khách hàng**: tìm kiếm, lọc, thêm, xoá, khoá tài khoản khách hàng.

## Hướng dẫn sử dụng

### Bước 1: Cài đặt thư viện cần thiết

Mở terminal (cmd) và gõ lệnh:

```bash
py -m pip install -r requirements.txt
```

### Bước 2: Khởi động chatbot AI

Chạy file `botchat.py` bằng lệnh:

```bash
py botchat.py
```

(Chờ dòng `Running on http://127.0.0.1:5000` xuất hiện là chatbot đã khởi động thành công.)

### Bước 3: Truy cập website

- Mở file `index.html` bằng trình duyệt web để vào giao diện website bán điện thoại.
- Người dùng có thể đăng ký, đăng nhập để mua hàng và quản lý đơn hàng.

- Để đăng nhập tài khoản quản trị viên:
  - **Tài khoản:** `admin`
  - **Mật khẩu:** `3120221057`

- Sau khi đăng nhập bằng tài khoản quản trị viên, giao diện sẽ tự động chuyển sang chế độ quản trị.

## Lưu ý

- Website sử dụng HTML, CSS, JavaScript và LocalStorage để lưu trữ dữ liệu.
- Không sử dụng server hoặc cơ sở dữ liệu online.
- Phải khởi động chatbot (`botchat.py`) trước thì chức năng tư vấn AI mới hoạt động được.
