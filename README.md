# AI Work System MVP v1.2.1-local.2

Bộ cài cho dự án dùng Claude Code, Codex hoặc GitHub Copilot. Nó gồm phương
pháp luận, mẫu SOP/AIP/Workspace, Knowledge Hub, các skill, Agent Pack và công
cụ Python. [START_HERE.md](START_HERE.md) dẫn đến các luồng cài và nâng cấp.

| Nội dung | Đích thông thường |
|---|---|
| Phương pháp luận, hướng dẫn Wiki và mẫu Truth | `.ai-work/truth/` |
| AIP, Workspace, quy trình thực thi và preset | Các thư mục tương ứng trong `.ai-work/` |
| Tooling, hồ sơ dự án và template quy tắc | `.ai-work/tooling/` và `.ai-work/install_templates/` |
| Knowledge Hub AIWS dựng sẵn | `.ai-work/wiki_sources/aiws_meta/`, `index.aiws.jsonl`, `relations.aiws.jsonl` |
| Agent Pack và điểm gọi skill | `.ai-work/agents/`, `.claude/skills/`, `.claude/commands/` |

`v1.2.1-local.2` là bản dựng nội bộ từ các phần dùng chung của commit
`4f8d2ff` trong Kyosei. [Release notes](RELEASE_NOTES.md) ghi những phần tự
bổ sung và giới hạn của nguồn này. [Manifest](MANIFEST.md) liệt kê mọi tệp
payload và [changelog](CHANGELOG.md) đối chiếu với bộ cài local.1. Bản local.2
thêm xác minh trạng thái Git cho `aiws-dev` từ
[đối chiếu các skill trên GitHub](SKILL_RESEARCH.md).
