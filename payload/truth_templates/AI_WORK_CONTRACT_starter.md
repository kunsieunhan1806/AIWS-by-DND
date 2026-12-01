---
artifact_type: truth_doc
title: $title
status: draft
updated_at: $updated_at
owner: "<người phụ trách>"
---

# $heading

> Bản nháp. Ghi người duyệt và ngày hiệu lực khi ban hành theo quy trình dự án.

## 1. Nguồn và phạm vi làm việc

- Thực hiện theo `SOP_MASTER.md` và AIP đã chốt. Ghi phiên bản tài liệu và mốc code dùng để đối chiếu. Khi các nguồn chính thức mâu thuẫn, chuyển câu hỏi cho người có thẩm quyền.
- Ghi repo, nhánh và môi trường được phép. Xác định phần việc AI được đọc, sửa, review và kiểm thử cục bộ.
- Ghi kết quả và bằng chứng vào workspace. Thay đổi Truth hoặc Wiki chính thức theo quy trình đề xuất, review và áp dụng.

## 2. Dữ liệu và công cụ

- Ghi loại dữ liệu, nguồn nội bộ và công cụ AI được dự án cho phép. Chỉ đưa tài liệu hạn chế chia sẻ ra ngoài theo quyền sử dụng đã được cấp.
- Dùng fixture tổng hợp hoặc mẫu đã làm sạch được phép chia sẻ. Giữ bí mật, thông tin xác thực và dữ liệu nhạy cảm ngoài prompt, log, Git, Wiki và bằng chứng bàn giao.

## 3. Quyền thao tác

Điền người hoặc vai trò có quyền giao việc và điều kiện theo từng môi trường. Có thể tham chiếu một quy trình đã duyệt bao quát các thao tác lặp lại.

| Thao tác | Điều kiện và người có thẩm quyền |
|---|---|
| Sửa code và chạy kiểm tra cục bộ | <phạm vi task, repo và dữ liệu được phép> |
| Gọi hoặc ghi vào hệ thống dùng chung | <môi trường test, dữ liệu, giới hạn và người phê duyệt> |
| Commit, push, mở PR/MR và merge | <quyền đã giao theo repo và nhánh> |
| Gửi nội dung ra ngoài | <nội dung, kênh, người nhận và người phê duyệt> |
| Triển khai hoặc thay đổi dữ liệu Production | <quy trình quản lý thay đổi và người có thẩm quyền> |

## 4. Kiểm chứng và bàn giao

Ghi repo, nhánh, commit, lệnh kiểm tra, môi trường, kết quả và giới hạn bằng chứng vào workspace. Nếu code hoặc cấu hình thay đổi sau kiểm tra, xác minh lại phần bị ảnh hưởng.

## 5. Approved Deviations

Chưa có ngoại lệ được duyệt. Khi có, ghi điều khoản, phạm vi, ngày, thời hạn, người duyệt và liên kết quyết định.
