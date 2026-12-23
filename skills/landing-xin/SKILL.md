---
name: landing-xin
description: >
  Dựng một landing page "xịn" (hình thật, chuyển động mượt, cuộn như xem phim) hoàn toàn bằng
  công cụ miễn phí, bắt đầu từ vài câu hỏi để hiểu người dùng muốn gì. Hỏi ngắn -> chốt brief
  -> storyboard 2-3 phương án để chọn -> dựng trang tĩnh nhanh trước -> thêm lớp chuyển động
  (ảnh + motion, phim cuộn, hoặc oneshot điện ảnh) -> tự kiểm tra -> đưa lên mạng miễn phí.
  Dùng khi người dùng muốn làm landing page, trang giới thiệu sản phẩm/dự án/dịch vụ, trang
  cuộn kiểu Apple, trang có video chạy theo thanh cuộn, hoặc nói "làm cho anh/chị cái landing".
allowed-tools: Bash, Read, Write, Edit, AskUserQuestion
---

# landing-xin

Skill này gói lại cách một team đã dựng landing page cho một dự án bất động sản qua nhiều vòng
góp ý. Mục tiêu: người dùng trả lời vài câu hỏi, rồi được dẫn từng bước tới một trang đẹp, nhanh,
không "trông như AI làm", và **không tốn đồng nào** nếu họ không muốn.

Nguyên tắc xuyên suốt (đọc kỹ, mọi bước đều dựa vào đây):

1. **Hỏi trước, làm sau.** Không đoán ý. Nhắc lại brief bằng 5 dòng cho người dùng xác nhận.
2. **Storyboard trước khi dựng.** Cho xem 2-3 phương án bằng khung hình + một dòng mô tả mỗi
   nhịp. Chỉ dựng phương án họ chọn. Dựng thật rồi mới hỏi là phí công cả hai bên.
3. **Trang tĩnh chạy được trước, chuyển động thêm sau.** Khung đầu tiên là ảnh tĩnh nhẹ, nội
   dung chính bấm được ngay. Hiệu ứng chỉ là lớp phủ lên trên, lỗi thì trang vẫn dùng được.
4. **Miễn phí trước.** Mặc định đi đường 0 đồng (máy của họ, công cụ mã nguồn mở, gói free).
   Chỉ nhắc tới dịch vụ trả phí khi đường miễn phí thật sự không đạt, và nói rõ giá.
5. **Tham khảo là nguyên tắc, không phải bản sao.** Học cái hay của trang mẫu, không chép bố cục
   hay hình ảnh. Mỗi phương án ghi rõ "mượn ý gì, khác ở đâu". (Trừ khi người dùng nói rõ muốn
   làm giống một mẫu cụ thể.)
6. **Tự kiểm tra trước khi đưa.** Thời gian của người dùng quý. Chỉ đưa bản đã qua checklist,
   nói thẳng chỗ nào còn lỗi.
7. **Bật gì tắt nấy.** Server thử, trình duyệt headless, Blender, ComfyUI... test xong phải tắt.

Tài liệu đi kèm (đọc khi tới bước tương ứng, không đọc hết một lúc):

| File | Khi nào đọc |
|---|---|
| `references/phong-van.md` | Bước 1: bộ câu hỏi, cách hỏi, giá trị mặc định |
| `references/thiet-ke.md` | Bước 3-4: luật bố cục, chữ, hình, chống "vibe AI" |
| `references/storyboard.md` | Bước 3: cách làm storyboard + nguồn hình miễn phí |
| `references/hieu-nang.md` | Bước 4-5: ngân sách dung lượng, khung đầu, mobile |
| `references/phim-cuon.md` | Bước 5, mức B: video chạy theo thanh cuộn |
| `references/oneshot.md` | Bước 5, mức C: phim một cú máy xuyên suốt (Blender + AI) |
| `references/kiem-tra.md` | Bước 6: checklist tự kiểm tra |
| `references/dua-len-mang.md` | Bước 7: đưa lên mạng miễn phí |
| `assets/page-template.html` | Khung trang mẫu: token màu, sáng/tối, khối nội dung, reveal |
| `assets/scrub.js` | Bộ máy phát video theo thanh cuộn, không cần thư viện |
| `assets/storyboard-template.html` | Khung storyboard so sánh phương án |

---

## Bước 0 - Xem máy có gì

Chạy nhanh, không cài gì khi chưa hỏi:

```bash
node -v; ffmpeg -version | head -1; python3 --version
sysctl -n hw.memsize 2>/dev/null || free -g      # RAM
ls /Applications/Blender.app 2>/dev/null || which blender
```

Ghi lại cái có, cái thiếu. Cái thiếu chỉ cần khi người dùng chọn mức chuyển động cao (xem Bước 1).
Máy 16 GB RAM: chỉ chạy **một** tác vụ nặng một lúc (Blender, ComfyUI, render video).

## Bước 1 - Phỏng vấn (tối đa 2 lượt hỏi)

Đọc `references/phong-van.md`. Tóm tắt:

- **Lượt 1 (bắt buộc):** trang này cho ai, họ cần làm gì sau khi xem (một hành động chính);
  cảm giác mong muốn; mức chuyển động (A/B/C); đang có tư liệu gì.
- **Lượt 2 (chỉ khi cần):** trang tham khảo, có cần bản điện thoại riêng không, đưa lên đâu,
  ngôn ngữ.

Câu hỏi mở (sản phẩm là gì, nói với ai) thì hỏi tự do bằng lời. Câu có thể liệt kê (cảm giác,
mức chuyển động) thì dùng `AskUserQuestion` với lựa chọn có sẵn và một dòng đánh đổi.

Ba mức chuyển động, nói với người dùng bằng lời đời thường:

| Mức | Trông như thế nào | Cần gì | Thời gian |
|---|---|---|---|
| **A. Ảnh + chuyển động nhẹ** | Ảnh lớn, chữ hiện dần khi cuộn, thẻ trượt, hover có phản hồi | Chỉ trình duyệt | Vài giờ |
| **B. Phim cuộn** | Cuộn tới đâu video chạy tới đó (kiểu trang iPhone) | Một video có sẵn + ffmpeg | Nửa ngày |
| **C. Oneshot điện ảnh** | Một cú máy liền từ trên trời bay vào tận phòng, không cắt cảnh | Blender + (tuỳ chọn) AI miễn phí | 2-4 ngày, máy chạy đêm |

Gợi ý mặc định: **A** nếu họ cần nhanh hoặc không có tư liệu; **B** nếu họ có video đẹp; **C**
chỉ khi họ muốn gây ấn tượng mạnh và chấp nhận vài vòng duyệt.

Xong thì viết **brief 5 dòng** (Cho ai / Hành động chính / Cảm giác / Mức chuyển động / Tư liệu)
và hỏi "Đúng chưa?". Chưa xác nhận thì chưa sang bước sau.

## Bước 2 - Gom tư liệu

- Tư liệu thật của họ (ảnh, logo, màu, video) luôn ưu tiên hơn hình AI.
- Thiếu hình: xem `references/storyboard.md` mục "Nguồn hình miễn phí".
- Lấy màu từ logo nếu họ không có bảng màu: 1 màu nền, 1 màu chữ, 1 màu nhấn. Đủ.
- Tạo thư mục dự án: `ten-du-an/` với `img/`, `v/` (video), `storyboard/`, `site/`.

## Bước 3 - Storyboard 2-3 phương án

Đọc `references/storyboard.md` và `references/thiet-ke.md`. Mỗi phương án = 4-6 khung hình theo
thứ tự cuộn, dưới mỗi khung một dòng "người xem thấy gì, cảm thấy gì". Cuối trang là bảng so
sánh (cảm giác, độ khó, thời gian, rủi ro). Dùng `assets/storyboard-template.html`.

Mở cho người dùng xem, hỏi họ chọn phương án nào, sửa gì. **Không dựng trước khi họ chọn.**

## Bước 4 - Dựng trang tĩnh

Copy `assets/page-template.html` thành `site/index.html`. Thay token màu, font, nội dung theo
phương án đã chọn. Luật mật độ trong `references/thiet-ke.md` (màn đầu: 1 tiêu đề lớn + 1 nút
+ 1 hình; tổng 4-6 khối; mỗi khối 1 tiêu đề ngắn + 1-2 dòng).

Trang tĩnh phải đẹp và dùng được **ngay cả khi không có chuyển động nào**. Mở thử, chụp màn
hình desktop và điện thoại, tự soi trước khi cho người dùng xem.

## Bước 5 - Thêm lớp chuyển động

- **Mức A:** reveal khi cuộn (đã có trong template), thẻ trượt ngang, hover phóng nhẹ ảnh. Chỉ
  dùng CSS + một ít JS. Thời lượng 200-600 ms, easing mềm, không nảy lung tung.
- **Mức B:** đọc `references/phim-cuon.md`. Nén video bằng ffmpeg, gắn `assets/scrub.js`.
- **Mức C:** đọc `references/oneshot.md`. Quy trình: duyệt **chuyển động bằng bản đất sét**
  (Blender, chưa có chất liệu) -> duyệt **ảnh mẫu chất liệu** -> render/AI phủ chất liệu -> gắn
  như mức B. Mỗi bước duyệt xong mới sang bước sau.

Luôn tôn trọng `prefers-reduced-motion`: người tắt hiệu ứng thì chỉ thấy ảnh tĩnh.

## Bước 6 - Tự kiểm tra

Chạy hết `references/kiem-tra.md`. Bản nào chưa qua thì sửa, đừng đưa. Khi đưa thì nói rõ:
đã kiểm tra gì, còn lỗi gì, người dùng cần xem chỗ nào.

## Bước 7 - Đưa lên mạng

Hỏi trước khi đưa lên (đưa lên là công khai). Đọc `references/dua-len-mang.md`: Cloudflare
Pages, Netlify Drop, Vercel, GitHub Pages đều có gói miễn phí.

## Bước 8 - Dọn dẹp và bàn giao

- Tắt mọi server, trình duyệt, Blender, ComfyUI đã bật. Kiểm tra lại:
  `pgrep -fl "vite|http.server|Blender|ComfyUI|chrome.*remote-debugging"` và
  `lsof -iTCP -sTCP:LISTEN | grep -E "node|python"`.
- Bàn giao cho người dùng: đường dẫn trang, thư mục nguồn, cách sửa chữ/ảnh (file nào, dòng
  nào), lệnh chạy thử lại trên máy.

---

## Cách nói chuyện với người dùng

- Người dùng có thể không phải lập trình viên. Giải thích bằng hình ảnh đời thường; dùng thuật
  ngữ thì giải thích ngay ("nén video = làm file nhẹ đi để trang tải nhanh").
- Mỗi bước nói rõ: em vừa làm gì, anh/chị cần mở gì để xem, cần trả lời gì.
- Mỗi vòng chỉ đưa ít lựa chọn (2-3), có gợi ý của mình kèm lý do.
- Góp ý của họ thường mơ hồ ("nhìn giả giả", "chưa đã"). Hỏi lại bằng cách chỉ vào khung hình
  hoặc giây cụ thể, rồi tự chẩn đoán nguyên nhân kỹ thuật trước khi sửa.
