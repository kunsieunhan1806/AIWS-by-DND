# Cài AIWS v1.2.1-local.2 vào dự án mới

Chuẩn bị Python 3.10 trở lên, thư mục dự án đích và `account_id` do người
dùng chọn, ví dụ `minh-nguyen`. Dùng trình thông dịch trả về phiên bản khi
chạy `python --version` hoặc `python3 --version`. Các lệnh dưới đây dùng
`python`; thay bằng tên lệnh hoạt động tại máy của bạn.

```text
python install_aiws.py --target "path/to/project" --name "Tên dự án" --account-id "minh-nguyen" --tools claude,agents
```

`--tools` nhận `claude` (mặc định), `agents` (Codex) và `copilot`. Kết quả
lần lượt là `CLAUDE.local.md`, `AGENTS.md` và
`.github/copilot-instructions.md`. Dùng `--claude-file CLAUDE.md` để chia sẻ
quy tắc Claude với nhóm. Nếu dự án đã có một file quy tắc riêng, có thể dùng
`--append-existing-rules` để giữ nội dung dự án và thêm khối AIWS.

Trình cài đặt đọc mapping từ `payload/tooling/_common.py`. Nó chép các
thành phần dùng chung, hợp nhất profile Wiki, nạp preset Wiki đã dựng sẵn,
tạo `project_profile.yml`, hai tệp Truth trống, mẫu tra cứu của dự án và
khởi tạo `account_info.yaml` để cấp mã AIP. Tệp quy tắc Claude cục bộ và
thông tin tài khoản được thêm vào `.gitignore`. Trình cài đặt chạy kiểm tra
quy tắc và smoke check cuối cùng.

Nếu dự án đã dùng AIWS, áp dụng [luồng nâng cấp](UPGRADE_NOTES.md). Sau khi
cài, điền SOP và hợp đồng làm việc của dự án trong `.ai-work/truth/`.
Các lệnh kiểm tra bổ sung chạy từ thư mục gốc dự án:

```text
python .ai-work/tooling/compose_aiws_rules.py --check
python .ai-work/tooling/lookup_wiki_source.py --query methodology --scope aiws
python .ai-work/tooling/lint_all.py
```

Skill chuyển đổi tài liệu có phụ thuộc riêng theo định dạng và engine.
Xem `payload/procedural/skills/aiws-doc-convert-skill/SKILL.md` khi cần dùng.
