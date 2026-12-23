# Storyboard: cho xem trước, dựng sau

## Vì sao

Dựng thật một phương án mất hàng giờ tới hàng ngày. Một storyboard mất 30-60 phút và cho người
dùng so sánh 2-3 hướng cùng lúc, đưa sếp/đồng nghiệp duyệt một lần. Đây là bước tiết kiệm thời
gian nhất của cả quy trình.

## Một phương án gồm

- **Tên ngắn, dễ nhớ** ("Bay qua mây", "Mở cửa sổ", "Một ngày thường"). Không đánh số khô khan.
- **Ý chính 1 câu:** người xem trải qua điều gì.
- **4-6 khung hình** theo thứ tự cuộn. Mỗi khung: hình + 1 dòng "thấy gì / cảm thấy gì" +
  (nếu có) chữ xuất hiện trên màn hình.
- **Mượn ý / khác ở đâu** (nếu có trang tham khảo).
- **Độ khó, thời gian, rủi ro** - thẳng thắn. Ví dụ: "Rủi ro: AI vẽ toà nhà mỗi cảnh một kiểu,
  cần dựng mô hình 3D thật để giữ nhất quán."

Cuối trang: bảng so sánh các phương án + gợi ý của mình và lý do.

## Cách làm

1. Copy `assets/storyboard-template.html` vào `storyboard/index.html`.
2. Thay dữ liệu trong mảng `OPTIONS` ở cuối file (tên, ý chính, khung, bảng so sánh).
3. Hình khung: dùng ảnh thật của người dùng trước. Thiếu thì dùng nguồn miễn phí bên dưới.
   Khung storyboard không cần hoàn hảo, nhưng **phải đủ thật** để người dùng hình dung đúng cảm
   giác. Hình vẽ tay đơn giản/khối SVG thường bị chê "chán" và dẫn tới góp ý sai hướng.
4. Mở file trong trình duyệt cho người dùng xem (hoặc đưa lên một link tạm).

## Nguồn hình miễn phí

| Nguồn | Hợp cho | Ghi chú |
|---|---|---|
| Ảnh của người dùng | Mọi thứ | Luôn ưu tiên |
| Unsplash, Pexels | Không gian, đồ vật, thiên nhiên | Miễn phí cả thương mại, nên ghi nguồn |
| Gemini (app, gói free) | Ảnh minh hoạ, sửa ảnh có sẵn | Giữ bố cục kém khi sửa ảnh; kiểm tra dấu bản quyền ở góc |
| ComfyUI chạy trên máy (Z-Image Turbo, Flux) | Ảnh thật, img2img từ bản phác | 0 đồng, cần máy mạnh; ảnh 1024 px mất vài phút |
| Blender (khối đơn giản) | Bố cục, góc máy, ánh sáng | Chỉ để duyệt góc máy; đừng đưa hình đất sét ra làm hình chính |

Mẹo prompt ảnh thật: nêu thể loại ảnh (documentary, architectural photo), ống kính (35mm),
ánh sáng cụ thể, thời điểm, "no people, no hands, no text, no watermark".

## Sau khi người dùng chọn

- Ghi lại lựa chọn và mọi góp ý vào `storyboard/quyet-dinh.md` (ngày, chọn gì, sửa gì).
- Nếu họ chọn "lai" hai phương án, vẽ lại storyboard lai trước khi dựng.
