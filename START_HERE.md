# AI Work System MVP v1.2.1-local.3

Bản nâng cấp nội bộ từ v1.1.3, dựng từ commit cài AIWS v1.2.1 ban đầu của
Kyosei. Chạy với Python 3.10 trở lên. Luồng chính được kiểm thử trên Windows
với Python 3.12.

- [Cài mới](install_guide.md) bằng `install_aiws.py` trên Windows, macOS hoặc Linux.
- [Soạn SOP Master và AI Work Contract](install_guide.md#soạn-quy-tắc-dự-án) sau khi cài hoặc nâng cấp.
- [Nâng cấp dự án đã có AIWS](UPGRADE_NOTES.md) bằng quy trình `aiws-pkg upgrade`.
- [Thay đổi theo phiên bản](RELEASE_NOTES.md) và [diff so với local.2](CHANGELOG.md).
- [Đối chiếu các bộ skill trên GitHub](SKILL_RESEARCH.md).

Sau khi cài, dùng `/aiws-aip` quản lý việc, `/aiws-wiki` tra cứu,
`/aiws-dev` viết mã, sửa lỗi, review, kiểm thử đơn vị hoặc xác minh trước bàn giao và `/aiws-lint`
kiểm tra các hiện vật AIWS. Codex đọc hướng dẫn từ `AGENTS.md` và mở phần
thao tác tương ứng trong `.ai-work/procedural/skills/`.
