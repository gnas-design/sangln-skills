# Đưa lên mạng miễn phí

**Luôn hỏi người dùng trước khi đưa lên.** Đưa lên là ai có link cũng xem được.

Trang là file tĩnh (HTML, CSS, JS, ảnh, video) nên mọi dịch vụ dưới đây đều chạy được.

| Dịch vụ | Cách nhanh nhất | Ghi chú gói free |
|---|---|---|
| Netlify Drop | Kéo thả thư mục `site/` vào app.netlify.com/drop | Không cần dòng lệnh. Link ngẫu nhiên, đổi tên được |
| Cloudflare Pages | `npx wrangler pages deploy site --project-name ten-du-an` | Băng thông không giới hạn, hợp video nặng. File tối đa 25 MB |
| Vercel | `npx vercel deploy site --prod` | Cần tài khoản, nhanh |
| GitHub Pages | Đẩy `site/` lên repo, bật Pages trong Settings | File tối đa 100 MB, repo công khai |

Chọn mặc định: có video lớn thì **Cloudflare Pages**; không quen dòng lệnh thì **Netlify Drop**.

## Trước khi đưa lên

- Đường dẫn trong HTML là đường dẫn tương đối (`img/a.webp`, không phải `/Users/...`).
- Đặt `<title>`, `<meta name="description">`, ảnh chia sẻ `<meta property="og:image">` (1200x630).
- Thêm favicon.

## Sau khi đưa lên

- Mở link trên điện thoại thật, chạy lại mục Chuyển động và Thiết bị trong `kiem-tra.md`.
- Gửi người dùng: link, cách cập nhật (chạy lại lệnh deploy hoặc kéo thả lại), cách gắn tên miền
  riêng (trong phần Custom domain của dịch vụ).
