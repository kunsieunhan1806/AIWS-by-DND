# Cài AIWS v1.2.1-local.3 vào dự án mới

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

Nếu dự án đã dùng AIWS, áp dụng [luồng nâng cấp](UPGRADE_NOTES.md).

## Soạn quy tắc dự án

Chạy từ thư mục gốc của dự án đã cài hoặc nâng cấp.

```text
python .ai-work/tooling/prepare_truth_drafts.py --project-name "Tên dự án"
```

Lệnh tạo `SOP_MASTER.md` và `AI_WORK_CONTRACT.md` ở trạng thái `draft`
trong `.ai-work/truth_drafts/`. Chạy lại sẽ giữ các bản nháp đã có.

1. Điền phạm vi, vai trò và tiêu chí hoàn thành trong SOP Master.
2. Điền nguồn được phép dùng, quyền thao tác, cách xử lý dữ liệu và người
   phê duyệt trong AI Work Contract.
3. Đưa bản nháp cho người phụ trách duyệt. Khi ban hành theo quy trình dự án,
   ghi người duyệt và ngày hiệu lực, chuyển trạng thái sang `active` và đưa
   nội dung đã duyệt vào hai file tương ứng trong `.ai-work/truth/`. Nếu
   dự án đã có Truth, xem diff và áp dụng phần đã duyệt vào bản hiện hành.

## Kiểm tra bộ cài

Các lệnh kiểm tra bổ sung chạy từ thư mục gốc dự án.

```text
python .ai-work/tooling/compose_aiws_rules.py --check
python .ai-work/tooling/lookup_wiki_source.py --query methodology --scope aiws
python .ai-work/tooling/lint_all.py
```

Skill chuyển đổi tài liệu có phụ thuộc riêng theo định dạng và engine.
Xem `payload/procedural/skills/aiws-doc-convert-skill/SKILL.md` khi cần dùng.
