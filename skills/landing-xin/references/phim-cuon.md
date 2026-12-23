# Mức B: phim cuộn (video chạy theo thanh cuộn)

Ý tưởng: một video được "tua" theo vị trí cuộn. Cuộn xuống video chạy tới, cuộn lên video
chạy lùi. Người xem cảm giác mình đang điều khiển máy quay.

## 1. Chọn video nguồn

Video tốt cho phim cuộn:
- **Một cú máy liền, chuyển động đều**, không cắt cảnh, không rung. Flycam, gimbal, render 3D.
- 10-25 giây là đủ. Dài hơn thì cắt.
- Máy quay đi **một hướng** (tiến vào, bay lên, lia ngang). Đổi hướng liên tục gây chóng mặt.

Không có video? Lựa chọn miễn phí:
- Quay bằng điện thoại, đi chậm, chế độ ổn định hình.
- Render một đường bay trong Blender (xem `oneshot.md`).
- Video AI miễn phí (gói free các dịch vụ thay đổi thường xuyên, kiểm tra lại trước khi hứa;
  một số vùng bắt buộc có dấu bản quyền trên video. **Không tự xoá dấu bản quyền**, nói với
  người dùng để họ chọn công cụ khác).

## 2. Nén cho tua mượt

Chìa khoá: **keyframe dày** (`-g` nhỏ) để trình duyệt nhảy tới khung bất kỳ nhanh. Bỏ tiếng.
Không thêm hạt phim (grain): làm file phình gấp 3-4 lần.

```bash
# Desktop 1920 ngang
ffmpeg -i nguon.mp4 -an -vf "scale=1920:-2:flags=lanczos,fps=24" \
  -c:v libx264 -preset slow -crf 23 -g 6 -pix_fmt yuv420p -movflags +faststart site/v/film.mp4

# Điện thoại: 720 ngang (hoặc cắt dọc 9:16 nếu có bản dọc riêng)
ffmpeg -i nguon.mp4 -an -vf "scale=720:-2:flags=lanczos,fps=24" \
  -c:v libx264 -preset slow -crf 26 -g 4 -pix_fmt yuv420p -movflags +faststart site/v/film-m.mp4

# Poster = khung đầu, và khung cuối (để chuyển xuống nội dung liền mạch)
ffmpeg -i site/v/film.mp4 -frames:v 1 -q:v 3 site/img/poster.jpg
ffmpeg -sseof -0.1 -i site/v/film.mp4 -frames:v 1 -q:v 3 site/img/poster-end.jpg
```

Video nguồn mờ (AI thường ra 720p mềm): nâng lên 1080p bằng `scale=1920:-2:flags=lanczos,unsharp=5:5:0.7`,
hoặc nét hơn nữa bằng Real-ESRGAN chạy trên máy (miễn phí, chậm).

Kiểm tra dung lượng theo `hieu-nang.md`. Quá lớn thì tăng `crf` lên 1-2 hoặc giảm độ phân giải.

## 3. Gắn vào trang

Copy `assets/scrub.js` vào `site/`. Trong HTML:

```html
<section id="phim" class="scrub"></section>
<script src="scrub.js"></script>
<script>
  Scrub.mount('#phim', {
    src: 'v/film.mp4',
    srcMobile: 'v/film-m.mp4',
    poster: 'img/poster.jpg',
    length: 500,                 // độ dài cuộn, đơn vị vh. 400-700 là vừa
    skipTo: '#noi-dung',         // nút Bỏ qua nhảy tới đây
    captions: [                  // chữ hiện theo đoạn (0 = đầu phim, 1 = cuối)
      { from: 0.05, to: 0.22, html: '<h2>Trên mây</h2><p>Một dòng thôi.</p>' },
      { from: 0.55, to: 0.75, html: '<h2>Tầng 25</h2><p>Nhìn thẳng ra hồ.</p>' }
    ]
  });
</script>
```

`scrub.js` tự lo: tải video dạng blob (không cần server hỗ trợ tua byte), hiện poster tới khi
video sẵn sàng, làm mượt chuyển động cuộn, bản điện thoại, `prefers-reduced-motion`, tiết kiệm
dữ liệu, nút Bỏ qua.

## 4. Chỉnh nhịp

- Đoạn quan trọng muốn dừng lâu hơn: dùng `segments` (xem đầu file `scrub.js`) để một đoạn
  phim chiếm nhiều độ dài cuộn hơn. Đừng làm phim "phanh gấp", người xem thấy khựng.
- Chữ chỉ xuất hiện khi máy quay chậm lại hoặc khi khung hình có chỗ trống cho chữ.
- Cuối phim nên mờ dần sang màu nền của khối tiếp theo để nối liền.
- Video demo quay lại trang cuộn (để đăng, gửi sếp): cho **trôi đều một tốc độ** từ đầu tới cuối,
  không làm kiểu "chuyển nhanh theo phách nhạc rồi dừng đọc". Người xem thấy lúc nhanh lúc chậm,
  khó chịu. Cách làm đã được duyệt (HouseNow, 14/12/2026): mỗi đoạn có một "mật độ" (số giây cho
  một phần cuộn), đoạn nhiều chữ/thẻ chỉ chậm hơn khoảng 15-20%, rồi làm mượt tốc độ (gauss khoảng
  0,5 giây) để mọi chỗ đổi tốc đều tăng giảm từ từ. Khung cuối giữ dưới 2 giây.
- Khi quay demo, đừng truyền vận tốc cuộn vào hiệu ứng (nghiêng chữ, lắc máy theo tốc độ): trong
  video nó thành rung.

## 5. Thử

- Cuộn tới, cuộn lui, cuộn thật nhanh, kéo thanh cuộn. Không được giật hay đen màn hình.
- Trên điện thoại (hoặc DevTools giả lập + CPU 4x chậm): bản `-m` được tải, chữ không tràn.
- Trình duyệt headless tắt GPU thường không vẽ `<video>`: ảnh chụp đen không có nghĩa là lỗi,
  kiểm tra bằng trình duyệt thật.
