# AIWS v1.2.1-local.3

## Cải tiến từ v1.2.1-local.2

- `prepare_truth_drafts.py` tạo SOP Master và AI Work Contract trong
  `.ai-work/truth_drafts/` để nhóm dự án chỉnh sửa và duyệt. Chạy lại
  sẽ giữ file đã có và tạo bản nháp còn thiếu.
- Mẫu SOP có các bước xác nhận yêu cầu và tiêu chí bàn giao. Mẫu Contract
  có các mục về quyền theo môi trường, dữ liệu được phép, Git và ngoại lệ.
  Xem [luồng soạn quy tắc dự án](install_guide.md#soạn-quy-tắc-dự-án).

## Cải tiến từ v1.2.1-local.1

- `aiws-dev verify` chạy các kiểm tra phù hợp với cấu hình dự án và gắn
  kết quả với trạng thái Git đã kiểm tra. `capture_dev_state.py` so sánh
  commit, index và tệp trong phạm vi, gồm cả tệp chưa được Git theo dõi.
- Sửa lỗi theo từng giả thuyết có thể kiểm tra. Test hồi quy ghi rõ lý do
  thất bại trước bản sửa và kết quả sau bản sửa. Review đối chiếu yêu cầu
  trước, sau đó kiểm tra triển khai và độ mới của bằng chứng.
- Ba adapter trỏ cùng một quy trình xác minh. Gói có sáu tình huống để đánh
  giá cách chọn thao tác và chất lượng đầu ra của skill.

[Đối chiếu Claude Skills trên GitHub](SKILL_RESEARCH.md)

## Nền tảng từ v1.2.1-local.1

Bản dựng nội bộ ngày 26/11/2026. Nguồn của payload dùng chung là commit cài
v1.2.1 `4f8d2ff` của Kyosei. Tài liệu, AIP, Workspace, cấu hình và dữ liệu
riêng của dự án Kyosei nằm ngoài phạm vi đóng gói. Hai thư mục mẫu yêu cầu
thay đổi được dựng lại từ đặc tả đi kèm vì snapshot cài đặt thiếu bản gốc.

- Phương pháp luận, SOP, AIP/Workspace, quy trình thực thi, preset và Agent
  Pack được nâng cấp theo snapshot v1.2.1. Agent Pack dùng task desk và các
  điểm gọi command dạng file trỏ.
- Trình soạn quy tắc dùng chung một nguồn và sinh file cho Claude Code,
  Codex và Copilot. Hồ sơ dự án có trình khởi tạo và kiểm tra.
- Knowledge Hub có sẵn chỉ mục và các quan hệ của kho tri thức AIWS. Dữ liệu
  Wiki của dự án được duy trì trong namespace riêng.
- AIP ghi bản bàn giao nháp khi chuyển tuần tự, kể cả từ `STEP-00`. Khi
  resume hoặc nhảy bước, bản ghi bàn giao hiện có được giữ nguyên.
- Thêm `aiws-dev` với bốn thao tác viết mã, sửa lỗi, review code và unit
  test. Chúng dùng cùng mẫu xác minh trong Workspace, gồm repo, phiên bản,
  lệnh kiểm tra, kết quả và giới hạn bằng chứng.
- Trình cài đặt Python chạy đa nền tảng, khởi tạo tài khoản để tạo AIP, thêm
  `CLAUDE.local.md` vào Git ignore và sửa đường dẫn profiles trong smoke check.

