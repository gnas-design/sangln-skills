# Phỏng vấn: hỏi ít, hiểu đủ

Mục tiêu: sau tối đa 2 lượt hỏi, viết được brief 5 dòng mà người dùng gật đầu.

## Lượt 1 - bắt buộc

**Hỏi bằng lời (câu mở), gộp trong một tin nhắn:**

1. Trang này giới thiệu cái gì? Một câu thôi, như đang kể cho bạn nghe.
2. Ai sẽ xem trang? (khách mua nhà, chủ quán, nhà đầu tư, học viên...)
3. Xem xong anh/chị muốn họ làm **một** việc gì? (để lại số điện thoại, tải app, đặt lịch,
   xem danh sách sản phẩm...)

**Hỏi bằng lựa chọn (`AskUserQuestion`), một lần, tối đa 4 câu:**

- **Cảm giác** (header "Cảm giác"):
  - Sáng, tươi, nắng sớm - hợp nhà ở, du lịch, đồ ăn
  - Sang, tối, ánh vàng - hợp cao cấp, rượu, nước hoa
  - Tối giản, nhiều khoảng trắng - hợp công nghệ, dịch vụ chuyên nghiệp
  - Năng động, màu mạnh - hợp sự kiện, thể thao, sản phẩm trẻ
- **Mức chuyển động** (header "Chuyển động"): A / B / C như bảng trong SKILL.md, mỗi lựa chọn
  ghi thời gian và cái cần có.
- **Tư liệu đang có** (header "Tư liệu", multiSelect): ảnh thật / logo + màu / video / chưa có gì.
- **Hình người** (header "Con người"):
  - Không có người, chỉ "dấu vết cuộc sống" (giày ở cửa, ly trà dở, đèn còn sáng) (Gợi ý)
  - Có người thật trong ảnh của họ
  Lý do gợi ý: người do AI vẽ rất dễ trông giả hoặc "rợn", làm hỏng cả trang.

## Lượt 2 - chỉ hỏi khi chưa rõ

- Có trang nào anh/chị thấy đẹp không? (link, video, ảnh chụp). Hỏi thêm: thích **điều gì** ở
  đó - nhịp cuộn, màu, chữ, cách chuyển cảnh? Ghi lại nguyên tắc, không phải bố cục.
- Khách xem chủ yếu trên điện thoại hay máy tính? (mức B/C: bản điện thoại = thêm một bản video
  dọc, tốn thêm thời gian)
- Đưa lên đâu: chỉ cần link để gửi / tên miền riêng / ghép vào web có sẵn.
- Ngôn ngữ trang: tiếng Việt / tiếng Anh / cả hai.

## Giá trị mặc định khi người dùng nói "tuỳ em"

| Mục | Mặc định |
|---|---|
| Cảm giác | Sáng, nhiều khoảng trắng |
| Mức chuyển động | A (rồi đề xuất nâng lên B nếu có video) |
| Font | Một font không chân (sans) có đủ dấu tiếng Việt: Be Vietnam Pro, Inter, Manrope |
| Màu | Nền trắng ngà, chữ gần đen, một màu nhấn lấy từ logo |
| Số khối | 5: Mở đầu / Vì sao / Điểm nổi bật / Bằng chứng (số liệu, khách) / Kêu gọi |
| Đưa lên | Link miễn phí (Cloudflare Pages hoặc Netlify) |

## Brief 5 dòng (mẫu)

```
Cho ai:          Gia đình trẻ ở Hà Nội đang tìm căn hộ đầu tiên
Hành động chính: Bấm "Xem căn còn trống"
Cảm giác:        Sáng, nắng sớm, yên bình
Chuyển động:     B - phim cuộn từ ngoài vào trong căn hộ
Tư liệu:         Logo + 12 ảnh thật, 1 video flycam 40 giây
```

Hỏi: "Em hiểu vậy đúng chưa ạ? Sai chỗ nào anh/chị sửa giúp em."
