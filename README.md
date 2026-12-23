# sangln-skills

Ba skill cho Claude Code mình tự viết và dùng mỗi ngày. Danh sách đầy đủ đồ nghề mình xài nằm ở [sangln.com/toolkit](https://sangln.com/toolkit/).

| Skill | Làm gì |
|---|---|
| [landing-xin](skills/landing-xin) | Dựng landing page đẹp, có chuyển động, bằng đồ miễn phí. Hỏi vài câu, cho chọn storyboard, rồi mới dựng. |
| [skill-scroll-page](skills/skill-scroll-page) | Trang cuộn kiểu "máy quay bay xuyên thế giới 3D", dựng bằng Blender. |
| [cleanup-background](skills/cleanup-background) | Máy nặng vì AI bật server, trình duyệt test rồi quên tắt? Skill này tìm và tắt giúp. |

## Cài

Cách dễ nhất: dán câu này vào Claude Code.

```
Cài skill landing-xin cho mình từ https://github.com/gnas-design/sangln-skills: tải repo về, chép thư mục skills/landing-xin vào ~/.claude/skills/, rồi xác nhận Claude Code đã nhận skill này.
```

Đổi `landing-xin` thành tên skill bạn muốn. Hoặc tự chép bằng lệnh:

```bash
git clone https://github.com/gnas-design/sangln-skills
mkdir -p ~/.claude/skills
cp -R sangln-skills/skills/landing-xin ~/.claude/skills/
```

Mở lại Claude Code, gõ `/landing-xin` hoặc nói thẳng việc cần làm.

## Ghi công

`skill-scroll-page` làm lại từ [oso95/scroll-world](https://github.com/oso95/scroll-world) (MIT): bỏ phần video AI, chuyển sang dựng bằng Blender, giữ nguyên bộ máy cuộn của bản gốc. Giấy phép gốc nằm trong thư mục của skill.

## Giấy phép

MIT, xem [LICENSE](LICENSE). Riêng `landing-xin` và `skill-scroll-page` có file giấy phép MIT riêng trong thư mục của chúng.
