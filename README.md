# Gõ Việt 0.1.0 • Bản thử nghiệm miễn phí

Gõ Việt dành cho người dùng bàn phím US muốn soạn tiếng Việt theo kiểu Telex trên Linux. Tác giả letantai2099 giữ bản quyền. Bạn được chia sẻ miễn phí bản nguyên vẹn kèm tệp LICENSE.

![Cửa sổ Gõ Việt](app/goviet.png)

## Dùng trên SteamOS Desktop

Giải nén, mở Konsole trong thư mục GoViet và chạy `/usr/bin/python3 app/goviet.py`. Máy cần Python 3, PyGObject và GTK 3. Không cần sudo. Gõ `Tooi gox tieengs Vieetj 123` để nhận “Tôi gõ tiếng Việt 123”. Nhấn Ctrl + Space để chuyển chế độ. Dùng nút Sao chép tất cả rồi dán bằng Ctrl + V trước khi đóng cửa sổ. Ứng dụng không tự lưu văn bản.

Bản dự kiến cho Discover chỉ chuyển chữ trong cửa sổ riêng. Không yêu cầu quyền đọc thư mục cá nhân hoặc kết nối mạng.

## Gõ trực tiếp qua IBus trên máy chủ

Phần thử nghiệm riêng này không nằm trong Flatpak. Nếu đã có Gõ Việt trực tiếp đang chạy thì không cần chạy thêm. Trên máy có IBus, GTK 3 và PyGObject, chạy `bash ibus/start` trong Konsole. Lệnh sẽ khởi động IBus nếu cần và chọn bộ gõ Gõ Việt. Giữ cửa sổ Konsole mở. Ứng dụng nhận văn bản phải hỗ trợ và sử dụng IBus. Có thể cần mở lại ứng dụng với GTK_IM_MODULE=ibus hoặc QT_IM_MODULE=ibus. Không dùng đồng thời hai bộ gõ Telex. Dùng Ctrl + Space để bật/tắt và Esc để giữ nguyên từ đang soạn. Chuyển về bàn phím thường khi nhập mật khẩu. Để dừng, chọn lại bộ gõ cũ rồi nhấn Ctrl + C trong Konsole. Không có dịch vụ tự khởi động nào được cài bởi gói ZIP.

