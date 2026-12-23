# Hiệu năng: đẹp mà phải nhanh

Người vào landing page để tìm thông tin. Trang chậm = họ thoát trước khi thấy hiệu ứng.

## Luật cứng

1. **Khung đầu tiên là ảnh tĩnh** (poster), hiện trong 1-2 giây trên 4G. Video/3D tải sau.
2. **Nội dung chính bấm được ngay**, không phải chờ hiệu ứng chạy xong.
3. **Có nút "Bỏ qua"** cho phần phim cuộn dài, nhảy thẳng xuống nội dung.
4. **Độ dài cuộn:** phim cuộn khoảng 20 giây nội dung; người cuộn bình thường xem hết trong
   ~25 giây, người cuộn nhanh qua trong 8 giây. Dài hơn là người xem sốt ruột.
5. **Điện thoại nhận bản nhẹ hơn** (video nhỏ hơn, ít hiệu ứng hơn).
6. Tôn trọng `prefers-reduced-motion` và chế độ tiết kiệm dữ liệu (`navigator.connection.saveData`):
   chỉ hiện ảnh tĩnh.

## Ngân sách dung lượng

| Thứ | Mức tối đa nên giữ |
|---|---|
| HTML + CSS + JS (đã nén gzip) | 100 KB |
| Ảnh poster màn đầu | 200 KB (WebP/AVIF) |
| Mỗi ảnh nội dung | 150-300 KB, đúng kích thước hiển thị, `loading="lazy"` |
| Video phim cuộn desktop | 8-12 MB |
| Video phim cuộn điện thoại | 3-5 MB |

Nén ảnh: `ffmpeg -i in.jpg -vf scale=1600:-2 -q:v 80 out.webp` hoặc `cwebp -q 78`.

## Chuyển động mượt

- Chỉ animate `transform` và `opacity`. Không animate `width`, `top`, `box-shadow`.
- Một vòng `requestAnimationFrame` cho cả trang, không mỗi hiệu ứng một vòng.
- Thư viện: không cần cho mức A. Nếu cần, chọn **một**: Motion (motion.dev) hoặc anime.js 5
  (có Editor trực quan để chỉnh nhịp, rất hợp người không code) hoặc GSAP. Không trộn nhiều cái.
- Đo: Chrome DevTools > Performance, bật CPU throttling 4x, cuộn nhanh. Dưới 16 ms/khung là ổn.

## Đo trước khi nói "xong"

- Lighthouse (DevTools > Lighthouse, chế độ Mobile): Performance >= 85, LCP < 2.5 s.
- Thử trên một điện thoại tầm trung thật nếu có.
