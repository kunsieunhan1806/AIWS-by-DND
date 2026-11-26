# AIWS repository

Repo này chứa bộ cài AIWS và công cụ kiểm tra đi kèm. Hướng dẫn cài mới và
nâng cấp nằm trong `START_HERE.md`.

Sau mỗi thay đổi AIWS đã hoàn tất và kiểm tra, commit phần thay đổi theo
yêu cầu, push lên `origin` và kiểm tra ref trên GitHub đã nhận commit. Giữ
commit gọn trong phạm vi AIWS và dùng push thông thường để bảo toàn lịch
sử. Nếu GitHub từ chối vì quyền hoặc nhánh bảo vệ, báo rõ nguyên nhân.

Chỉ đưa vào commit các tệp thuộc bộ cài và tài liệu, kiểm thử của AIWS.
Dữ liệu dự án thật, thông tin tài khoản, log cục bộ và tài liệu Kyosei
thuộc workspace tham chiếu. Khi thay đổi payload, đồng bộ `MANIFEST.md`
với nội dung thực tế và kiểm tra bộ cài trước khi push.
