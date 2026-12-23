# Thiết kế: đẹp, gọn, không "trông như AI làm"

## Mật độ (quan trọng nhất)

Trang "bè bè, nhiều chữ" là lỗi hay gặp nhất. Luật:

- **Màn hình đầu tiên:** 1 tiêu đề lớn + 1 nút (hoặc ô tìm kiếm) + 1 hình/video. Hết.
- **Tổng cộng 4-6 khối.** Mỗi khối: 1 tiêu đề ngắn (dưới 8 chữ) + 1-2 dòng + hình.
- Cột chữ rộng 760-960 px, căn giữa. Hình được phép tràn viền.
- Không ghi chú giải thích trong trang ("Đây là phần giới thiệu..."). Trang nói bằng hình.
- Đếm chữ: nếu một khối quá 40 chữ, cắt.

## Nhấn mạnh bằng bố cục, không bằng trang trí

Làm:
- Nhấn bằng **cỡ chữ** (tiêu đề to gấp 3-5 lần chữ thường), **độ đậm**, **khoảng trắng**.
- Hình thật, lớn, nhiều. Một ảnh tốt hơn ba icon.
- Chuyển động có lý do: dẫn mắt tới nội dung tiếp theo, phản hồi khi bấm/hover.
- Số liệu thật hoặc minh hoạ rõ ràng ("12 phút tới hồ", "38 tầng").

Tránh (những dấu hiệu "AI làm"):
- Chữ nghiêng để nhấn, tô màu một từ khoá giữa câu, gradient chữ.
- Icon lấp lánh, ngôi sao bốn cánh, emoji trang trí.
- Lưới 3 ô "tính năng" với icon tròn + tiêu đề + 2 dòng mô tả lặp lại.
- Khối toàn chữ, nút "Tìm hiểu thêm" ở mọi nơi.
- Bóng đổ nặng, viền bo tròn to cho mọi thứ, kính mờ (glassmorphism) khắp nơi.
- Ảnh người do AI vẽ (dễ giả, dễ "rợn"). Thay bằng dấu vết cuộc sống.
- Hình 3D kiểu đất sét / nhựa hoạt hình khi người dùng muốn cảm giác thật.

## Hình ảnh

- Ưu tiên: ảnh thật của khách > ảnh kho miễn phí (Unsplash, Pexels) > ảnh AI.
- Ảnh AI: viết prompt kiểu nhiếp ảnh tài liệu ("documentary photo, natural light, 35mm, no
  people, no hands"), ánh sáng cụ thể ("early morning low sun, clear deep blue sky").
- Một bộ ảnh phải chung ánh sáng, chung màu, chung góc nhìn. Chỉnh màu đồng loạt nếu lệch.
- Cảm giác "sáng tươi" = nắng sớm, trời xanh sâu, bóng đổ dài. Tránh trưa gắt và trời nhạt
  (trông giả và phẳng).

## Chữ

- Một họ font, tối đa hai. Kiểm tra đủ dấu tiếng Việt (ả, ẫ, ự, ỡ) trước khi chọn.
- Tiêu đề: 48-96 px desktop, 32-48 px điện thoại, dòng sát (line-height 1.05-1.15).
- Chữ thường: 16-18 px, line-height 1.5-1.6, tối đa 65 ký tự/dòng.
- Viết như người nói: "Mười hai phút tới hồ" hay hơn "Vị trí đắc địa kết nối thuận tiện".

## Màu

- Khai báo token trên `:root` (`--bg`, `--ink`, `--muted`, `--accent`, `--line`), có bản tối
  trong `@media (prefers-color-scheme: dark)`.
- Màu nhấn chỉ dùng cho hành động chính (nút) và 1-2 điểm nhấn. Không rải khắp nơi.
- Kiểm tra tương phản chữ/nền tối thiểu 4.5:1.

## Học từ trang tham khảo

Với mỗi trang mẫu, ghi một dòng: "Mượn: [nhịp cuộn chậm ở đầu / cách chuyển cảnh qua cửa sổ /
...]. Khác: [bối cảnh Việt Nam / màu của thương hiệu / nội dung riêng]". Đưa dòng này vào
storyboard để người dùng thấy mình không chép.
