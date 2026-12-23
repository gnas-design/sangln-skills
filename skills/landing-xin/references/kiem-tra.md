# Checklist tự kiểm tra

Chạy hết trước khi đưa người dùng xem. Ghi kết quả ngắn gọn vào tin nhắn bàn giao.

## Nội dung
- [ ] Màn đầu: 1 tiêu đề + 1 nút + 1 hình. Đọc tiêu đề trong 3 giây hiểu trang nói gì.
- [ ] 4-6 khối, mỗi khối dưới 40 chữ.
- [ ] Nút hành động chính thấy được ở màn đầu và ở cuối trang.
- [ ] Không sai chính tả, không sót chữ mẫu (lorem, "Tiêu đề ở đây").
- [ ] Không có dấu hiệu "AI làm" trong `thiet-ke.md`.

## Hình
- [ ] Mọi ảnh chung ánh sáng, chung tông màu.
- [ ] Không có người AI, tay AI, chữ méo trong ảnh, logo lạ, dấu bản quyền.
- [ ] Ảnh nét ở màn hình lớn, nhẹ ở điện thoại.

## Chuyển động
- [ ] Cuộn tới, cuộn lui, cuộn nhanh, kéo thanh cuộn: không giật, không màn đen.
- [ ] Phim cuộn: các chỗ nối đã soi bằng contact sheet (xem `oneshot.md`).
- [ ] Nút Bỏ qua hoạt động.
- [ ] Bật "Reduce motion" trong hệ điều hành: chỉ còn ảnh tĩnh, trang vẫn đầy đủ.

## Hiệu năng
- [ ] Lighthouse Mobile: Performance >= 85, LCP < 2.5 s.
- [ ] Dung lượng trong ngân sách `hieu-nang.md`.
- [ ] Console không có lỗi đỏ.

## Thiết bị
- [ ] Desktop 1440 px và 1920 px.
- [ ] Điện thoại 375 px: chữ không tràn, không cuộn ngang, nút đủ to để bấm (>= 44 px).
- [ ] Chế độ tối (nếu có) không bị chữ đen trên nền đen.
- [ ] Safari iPhone nếu có thể (video cần `muted playsinline`).

## Dọn dẹp
- [ ] Đã tắt server thử, trình duyệt headless, Blender, ComfyUI. Kiểm tra bằng `pgrep` / `lsof`.

## Cách chụp màn hình để tự soi (không cần mở trình duyệt thật)

```bash
# Chrome headless chụp 2 kích thước, rồi tắt ngay
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --screenshot=desk.png --window-size=1440,900 http://localhost:8000
"$CH" --headless=new --screenshot=mobile.png --window-size=390,844 http://localhost:8000
```

Xem ảnh, tự sửa, rồi mới đưa.
