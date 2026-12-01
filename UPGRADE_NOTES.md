# Nâng cấp lên AIWS v1.2.1-local.3

Áp dụng cho dự án đã cài AIWS. Giữ một bản sao hoặc worktree riêng để xem
trước diff. Hướng dẫn chi tiết nằm trong
[quy trình nâng cấp](payload/procedural/skills/aiws-pkg/operations/upgrade.md).

Nếu dự án đã dùng v1.2.1-local.2, các thay đổi payload của bản này nằm ở
`truth_templates`, `tooling`, `procedural` và `install_templates`. Sau khi
cập nhật, làm mới quy tắc ở bước 4. Khi cần soạn mới hoặc đề xuất sửa Truth,
dùng [lệnh tạo bản nháp](install_guide.md#soạn-quy-tắc-dự-án).
Các bước dưới đây cũng dùng được khi nâng cấp từ v1.1.3.

1. Chọn tất cả section nếu muốn nâng cấp toàn bộ. Xác nhận phiên bản cũ bằng
   manifest của gói đã cài, cấu hình dự án hoặc lịch sử cài đặt. Bộ cài v1.1.3
   chưa tạo `install_templates/VERSION` và có thể thiếu `.aiws-version`.
   Ghi nhận phiên bản đã xác nhận trong báo cáo dự kiến thay đổi.
2. Chạy công cụ diff của gói mới, trước khi áp dụng:

   ```text
   python <gói-mới>/payload/tooling/diff_payload_tree.py --package <gói-mới> --target <dự-án>
   ```

   Dùng các dòng ADD và UPDATE trong section đã chọn để chuẩn bị bản áp dụng.
   Giữ dữ liệu dự án như Truth, tài khoản, AIP, Workspace, history, Wiki
   dự án và `project_profile.yml`. Với Wiki profiles dùng công cụ merge.
   Xem danh sách REMOVED riêng và xử lý tên cũ theo bảng rename của gói.
3. Cập nhật preset Wiki trong namespace `aiws`. Với dự án đang dùng Agent
   Pack, kiểm tra luồng chuyển thư mục desk cũ theo mục 7c-bis. Dự án có desk
   ở cả hai vị trí cần xác định bản được giữ trước khi chuyển.
4. Với quy tắc đã có block AIWS, xem diff bằng `compose_aiws_rules.py --refresh`,
   sau đó dùng `--apply`. Với quy tắc viết tay từ v1.1.3, xem diff bằng
   `--migrate-legacy --tools claude --claude-file CLAUDE.local.md`, chọn đúng
   file của dự án, rồi mới áp dụng. Tool lưu bản sao của file quy tắc trước
   khi ghi. Nếu dùng file Claude cục bộ, kiểm tra `.gitignore` có
   `/CLAUDE.local.md`. Khi tài khoản còn thiếu, khởi tạo bằng
   `account_id.py set --account-id <id>` với ID người dùng chọn.
5. Chạy `project_profile.py init` và `check`. Kiểm tra lại quy tắc bằng
   `compose_aiws_rules.py --check`, chạy lint và tra thử Wiki. Lệnh Python
   chạy từ dự án đích với trình thông dịch đã xác minh trên máy đó.

Skill đổi tài liệu mới là `aiws-doc-convert-skill`. Nếu dự án dùng luồng
dựng lại Excel có định dạng từ skill v1.1.3, đối chiếu trước khi bỏ skill cũ.
Engine và khả năng chuyển đổi đã thay đổi trong v1.2.1.
