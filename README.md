# Ôn tập Trắc nghiệm Động cơ Xăng 1 — 400 câu

Ứng dụng ôn tập trắc nghiệm Động cơ Xăng 1, gồm 400 câu thuộc 6 chương.
Giao diện và logic bài thi được giữ trong `index.html`; Streamlit dùng để
đóng gói và triển khai ứng dụng thành website.

## Chạy trên máy tính

Yêu cầu Python 3.9 trở lên.

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Đưa lên GitHub và Streamlit Community Cloud

1. Giải nén ZIP.
2. Tạo repository mới trên GitHub và tải toàn bộ nội dung thư mục lên.
3. Mở https://share.streamlit.io/ và đăng nhập bằng GitHub.
4. Chọn **New app**, chọn repository, branch và file chính `app.py`.
5. Nhấn **Deploy**.

## Sử dụng trên điện thoại

Mở URL Streamlit sau khi triển khai bằng trình duyệt điện thoại.
Trang HTML có viewport và CSS responsive; nên kiểm tra thao tác, bảng câu hỏi
và vùng nội dung trên cả Android lẫn iPhone sau khi deploy.

## Lưu ý kỹ thuật

- Ngân hàng 400 câu đã được nhúng trực tiếp trong `index.html`.
- Bài làm và lịch sử hiện được xử lý phía trình duyệt theo logic của bản HTML.
- Dữ liệu lưu trong `localStorage` có thể phụ thuộc trình duyệt/phiên truy cập;
  không coi đây là đồng bộ tài khoản hoặc sao lưu đám mây.
- Không có API key hay thông tin bí mật nào cần đưa lên GitHub.
- Đáp án là đáp án tham khảo theo nội dung ứng dụng, không thay thế đáp án
  chính thức của giảng viên.
