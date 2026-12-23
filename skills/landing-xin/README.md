# landing-xin

Skill cho Claude Code giúp bạn dựng một landing page đẹp, nhanh, có chuyển động kiểu điện ảnh, **hoàn toàn miễn phí**, chỉ bằng cách trả lời vài câu hỏi.

Claude sẽ:
1. Hỏi bạn vài câu (trang cho ai, muốn khách làm gì, cảm giác, mức chuyển động, tư liệu đang có).
2. Nhắc lại brief 5 dòng để bạn xác nhận.
3. Vẽ storyboard 2-3 phương án để bạn chọn, trước khi dựng gì.
4. Dựng trang tĩnh nhanh, đẹp, dùng được ngay.
5. Thêm lớp chuyển động theo mức bạn chọn:
   - **A.** Ảnh lớn + chữ hiện dần (vài giờ)
   - **B.** Phim cuộn: cuộn tới đâu video chạy tới đó (nửa ngày)
   - **C.** Oneshot điện ảnh: một cú máy liền từ trên trời bay vào phòng (2-4 ngày)
6. Tự kiểm tra theo checklist, rồi mới đưa bạn xem.
7. Đưa lên mạng miễn phí (Cloudflare Pages, Netlify, Vercel, GitHub Pages) khi bạn đồng ý.

## Cài đặt

Chép cả thư mục `landing-xin` vào thư mục skill của Claude Code:

```bash
# macOS / Linux
mkdir -p ~/.claude/skills
cp -R landing-xin ~/.claude/skills/
```

Mở Claude Code và gõ:

```
/landing-xin
```

hoặc chỉ cần nói: "Làm cho mình một landing page giới thiệu quán cà phê".

## Cần gì trên máy

| Mức | Cần |
|---|---|
| A | Trình duyệt. Thế thôi. |
| B | Thêm `ffmpeg` (`brew install ffmpeg`) và một video |
| C | Thêm Blender (blender.org, miễn phí). Tuỳ chọn: ComfyUI để vẽ ảnh AI trên máy |

## Bên trong có gì

```
landing-xin/
  SKILL.md                     quy trình 8 bước Claude làm theo
  references/
    phong-van.md               bộ câu hỏi + giá trị mặc định
    thiet-ke.md                luật bố cục, chữ, hình, chống "vibe AI"
    storyboard.md              cách làm storyboard, nguồn hình miễn phí
    hieu-nang.md               ngân sách dung lượng, tải nhanh
    phim-cuon.md               mức B: nén video + gắn phim cuộn
    oneshot.md                 mức C: Blender + AI, các bài học xương máu
    kiem-tra.md                checklist trước khi giao
    dua-len-mang.md            đưa lên mạng miễn phí
  assets/
    page-template.html         khung trang mẫu (sáng/tối, điện thoại)
    scrub.js                   bộ máy phim cuộn, không cần thư viện
    storyboard-template.html   khung storyboard so sánh phương án
```

Bạn cũng có thể dùng riêng `assets/scrub.js` cho dự án của mình (xem hướng dẫn ở đầu file).

## Giấy phép

MIT. Dùng, sửa, chia sẻ thoải mái.
