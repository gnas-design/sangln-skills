# Mức C: oneshot điện ảnh (một cú máy xuyên suốt)

Ví dụ: bắt đầu trên mây -> xuyên qua lớp sương thấy thành phố -> hạ xuống trước toà nhà -> tiến
vào một ô cửa sổ -> vào phòng khách -> qua cửa sang phòng ngủ -> ra ban công. Cuộn tới đâu, máy
bay tới đó.

Đây là phần khó nhất và tốn nhiều vòng góp ý nhất. Các bài học dưới đây đều trả giá bằng nhiều
bản bị chê. Làm đúng thứ tự thì tiết kiệm được vài ngày.

## Thứ tự bắt buộc: 3 cửa duyệt

1. **Duyệt chuyển động bằng bản đất sét (clay animatic).** Dựng khối thô trong Blender, một
   camera trên một đường cong, render nhanh EEVEE độ phân giải thấp. Người dùng chỉ duyệt: đường
   bay, nhịp, độ dài, chỗ chuyển cảnh. Chưa bàn màu, chất liệu.
2. **Duyệt ảnh mẫu chất liệu.** 3-4 khung tĩnh ở các thời điểm quan trọng, đã phủ chất liệu thật
   (render Cycles hoặc AI vẽ lại). Người dùng duyệt "cảm giác": ánh sáng, màu, độ thật.
3. **Làm phim thật** theo đường bay và ảnh mẫu đã duyệt. Gắn vào trang như mức B.

Sửa chuyển động sau khi đã phủ chất liệu là phải làm lại tất cả. Vì vậy cửa 1 phải chắc.

## Luật kể chuyện bằng máy quay

- **Ngắn:** phim 18-22 giây. Tối đa 2 phòng. Bản đầu tiên ai cũng làm quá dài.
- **Mở đầu nhanh:** phần "trên trời" 1-2 giây là đủ, không 6-8 giây.
- **Chuyển cảnh giấu trong vật thể:** mây, khung cửa sổ, ô cửa ra vào. Máy lao vào vật đó, vật
  che kín màn hình, khi mở ra đã là cảnh mới. Không nối clip kiểu cắt hoặc mờ chồng.
- **Lộ ra từng lớp:** cửa sổ mở ra thấy cảnh nhỏ bên trong, cuộn tiếp thì phóng vào cảnh đó
  (lớp mới phủ lên lớp cũ), thay vì clip này nối clip kia.
- **Hướng máy không đổi khi hạ xuống**, thẳng trục vào vật chính. Lệch hướng vài độ cũng bị thấy
  là "nghiêng".
- **Ống kính 24-28 mm**, không ngửa gắt sát chân toà nhà (méo phối cảnh, toà trông như đang
  biến hình).
- **Không phanh:** nhịp đều. Muốn dừng ở một điểm (ví dụ chọn tầng) thì giữ máy đứng yên khoảng
  1 giây trong phim, chứ không làm chậm thanh cuộn.
- **Xa cũng không được trống:** thành phố nhìn từ trên cao cần đường phố, cây, công viên, mặt
  nước. Nền trống trông như mô hình.

## Luật nhất quán (lỗi bị chê nhiều nhất)

Một camera thật không thể làm địa hình thay đổi. Người xem nhận ra ngay.

- **Vật chính xuất hiện ở nhiều cảnh (toà nhà, sản phẩm) phải là MỘT mô hình 3D**, không để AI
  vẽ riêng từng cảnh (mỗi cảnh sẽ ra một toà khác).
- **Mọi khung AI xuất phát từ cùng một ảnh gốc** hoặc khung cuối của đoạn trước. Không bao giờ
  sinh các khung khoá độc lập rồi ghép.
- Kiểm tra mốc ở mỗi chỗ nối: bờ hồ, đường lớn, hình dáng toà nhà, số tầng. "Thế giới tưởng
  tượng" thì được, nhưng phải tự nhất quán.
- Đừng kể chuyện "xây toà nhà" nếu không làm được time-lapse thật. Toà đứng yên, chỉ máy di chuyển.

## Công cụ miễn phí

| Việc | Công cụ | Ghi chú đo thực tế (Mac M4 16 GB) |
|---|---|---|
| Khối + camera | Blender (Python, chạy không giao diện) | EEVEE 854x480 khoảng 1-2.5 s/khung |
| Render chất liệu thật | Blender Cycles (GPU Metal/CUDA) | 1600x1000, 64 mẫu: khoảng 8-25 s/khung, chạy qua đêm |
| Vẽ lại ảnh mẫu | ComfyUI + Z-Image Turbo, img2img denoise 0.5-0.65 | Vài phút/ảnh; máy yếu RAM thì lâu hơn |
| Phủ chất liệu lên video | Dịch vụ video-to-video có gói free | Gói free có giới hạn lượt/ngày; kiểm tra dấu bản quyền |
| Làm nét | Real-ESRGAN x2 chạy trên máy | Chậm nhưng 0 đồng |
| Ghép, nén | ffmpeg | |

Không có máy mạnh: dùng gói free render đám mây nếu có, nhưng nói rõ chi phí trước khi chạy.

## Kỹ thuật Blender đã kiểm chứng

- **Một file, một camera, một đường cong.** Mọi đoạn là một khoảng khung của cùng một animation
  nên chỗ nối giống nhau từng điểm ảnh.
- Gộp vật thể giống nhau thành **một mesh mỗi chất liệu**. 25.000 vật thể riêng làm EEVEE chậm 25
  lần (25 s/khung xuống 1 s/khung).
- Sương mù xuyên qua: hộp Principled Volume mỏng (dày khoảng 140 m), mật độ nhiễu, ẩn sau khi máy
  đã qua.
- Xuất trước các khung "bị che kín" (mây phủ, cửa sổ phủ, cửa phủ) và ghi số khung: đây là chỗ cắt
  an toàn để chia đoạn cho AI.
- Blender 5: fcurve nằm trong `action.layers[].strips[].channelbags[]`; EEVEE id là `BLENDER_EEVEE`
  (4.x là `BLENDER_EEVEE_NEXT`).
- Chạy nền và ghi PID: `nohup blender -b -P world.py > render.log 2>&1 & echo $! > render.pid`.
  Chỉ một Blender một lúc.

## Phủ chất liệu bằng AI theo đoạn

1. Cắt phim đất sét thành 3-4 đoạn tại các khung bị che kín, **chồng lấn 8-20 khung** ở mỗi chỗ nối.
2. Mỗi đoạn: "chỉnh sửa video này" (video-to-video) + một ảnh tham chiếu chất liệu đã duyệt. Đoạn
   sau dùng **khung cuối của đoạn AI trước** làm ảnh tham chiếu.
3. Gọi tên thứ ở sau mỗi cánh cửa trong prompt ("sau cánh cửa gỗ là phòng ngủ"), nếu không AI
   dễ vẽ lại phòng vừa đi qua.
4. Đừng dùng chế độ "nối tiếp video" (extend) để ghép: thường cắt cứng hoặc mờ chồng ở chỗ nối.
5. Ghép đoạn trong ffmpeg ở khung bị che kín. Chỗ nối còn lộ thì thêm cú "đẩy nhanh" (zoom +
   nhoè chuyển động khoảng 0.4 s) để giấu.
6. Khối đất sét trống (nhà hộp trắng) có thể lọt qua AI: thu hẹp khối cho khớp ảnh, hoặc che bằng
   sương.

## Tự kiểm tra trước khi đưa (oneshot)

Làm tấm ảnh lưới (contact sheet) quanh mỗi chỗ nối, bước 0.25 giây:

```bash
ffmpeg -ss 9.5 -t 2 -i film.mp4 -vf "fps=4,scale=480:-2,tile=4x2" -frames:v 1 noi-1.jpg
```

Soi: có nhảy hình, nhập tầng, cửa sổ tự di chuyển, cảnh bị nhân đôi, nghiêng máy, giật nhịp
không? Còn lỗi thì làm lại đoạn đó, đừng đưa. Dùng `ffmpeg -vf "select='gt(scene,0.3)',showinfo"`
để tìm cắt cứng sót lại.
