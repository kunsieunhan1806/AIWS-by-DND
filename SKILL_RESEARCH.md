# Đối chiếu Claude Skills trên GitHub

Các mức sao dưới đây là số làm tròn hiển thị trên GitHub ngày 26/11/2026.

| Bộ skill | Điều áp dụng vào AIWS |
|---|---|
| [obra/superpowers](https://github.com/obra/superpowers), khoảng 327 nghìn sao | Khoanh vùng sai lệch, kiểm tra từng giả thuyết và xác nhận test thất bại đúng vì hành vi trước khi sửa. [Debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) · [Test hồi quy](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) |
| [affaan-m/ECC](https://github.com/affaan-m/ECC), khoảng 311 nghìn sao | Ghi riêng kết quả build, lint, kiểm tra kiểu và test theo các lệnh thực tế của từng dự án. [Verification loop](https://github.com/affaan-m/ECC/blob/main/skills/verification-loop/SKILL.md) |
| [anthropics/skills](https://github.com/anthropics/skills), khoảng 201 nghìn sao | Soạn yêu cầu thử và kết quả kỳ vọng để đánh giá khả năng chọn skill và chất lượng đầu ra. [Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) |
| [wshobson/agents](https://github.com/wshobson/agents), khoảng 42,9 nghìn sao | Dùng một nội dung Markdown cho nhiều công cụ và kiểm tra cấu trúc khi đóng gói. AIWS áp dụng qua nội dung thao tác chung và các adapter hiện có. [Evals](https://github.com/wshobson/agents/tree/main/evals) |

AIWS bổ sung `aiws-dev verify` và một công cụ Python dùng Git để gắn bằng
chứng với đúng phiên bản mã. Các bộ skill trên được dùng làm nguồn tham khảo
cho thiết kế. Toàn bộ thao tác chạy trong cấu trúc AIP và Workspace của AIWS.

Sáu tình huống đánh giá được lưu trong
`payload/procedural/skills/aiws-dev/evals/evals.json`. Khi đánh giá hành vi
mô hình, dùng cùng dữ liệu đầu vào và cùng cấu hình giữa các lần chạy.
Chấm riêng việc chọn đúng thao tác, thực thi bước cần thiết và chất lượng
bằng chứng. Các tình huống này bổ sung cho kiểm thử tự động của công cụ
Python.
