---
artifact_type: sop_master
title: $title
status: draft
updated_at: $updated_at
owner: "<người phụ trách>"
---

<!-- Top-level SOP. Authoritative zone (Wiki_Truth_History_Spec §3). No silent rewrite — candidate → review → apply. -->

# $heading

> Bản nháp. Ghi người duyệt và ngày hiệu lực khi ban hành theo quy trình dự án.

## Purpose
Top-level governance cho mọi công việc trong dự án. SOP Master nêu **nguyên tắc chung**, định nghĩa **Universal Gates** áp cho mọi task substantive, và **route** sang SOP chuyên biệt cho từng nhóm task.

## 1. Mục đích dự án

> _Ghi mục tiêu, các hệ thống liên quan và nguồn nghiệp vụ được dự án công nhận._

## 2. Scope làm việc

### Covered
> _Ghi luồng nghiệp vụ, loại công việc và repo thuộc phạm vi._

### Not Covered
> _Ghi luồng, hệ thống và môi trường nằm ngoài phạm vi đã duyệt._

## Project Priorities

> _Sắp xếp các ưu tiên của dự án khi mục tiêu xung đột._

1. …
2. …

## Người xác nhận

| Quyết định | Người hoặc vai trò phụ trách |
|---|---|
| Phạm vi, đầu ra và tiêu chí hoàn thành của task | <người giao task> |
| Nghiệp vụ, quyền sở hữu dữ liệu và hợp đồng tích hợp | <chủ nghiệp vụ và đầu mối hệ thống> |
| Review và merge code | <người phụ trách kỹ thuật> |
| Kiểm thử và nghiệm thu | <QA và người nghiệm thu> |

## 3. General Principles (áp dụng mọi task)
1. **Truth-first.** SOP → AI_WORK_CONTRACT → AIP_PLAN/EXEC → Guidelines → Wiki → Workspace. Ambiguous → spec wins trừ khi có Approved Deviation.
2. **Clarify-before-act.** Chuyển yêu cầu mơ hồ cho người giao task hoặc người có thẩm quyền quyết định.
3. **No silent rewrite of Truth / official Wiki.** Mọi thay đổi Truth phải theo flow candidate → review → apply.
4. **Evidence trail.** Mọi quyết định/handoff phải để lại artifact kiểm chứng trong workspace.

## 4. Universal Gates
Áp dụng cho **mọi task substantive** (tạo deliverable, review deliverable, tạo AIP, research có output, sửa hệ thống, v.v. — không phải thao tác tầm thường như đọc 1 file, trả lời câu hỏi ngắn). Specialized SOP **không được nới lỏng** 3 gate này; chỉ có thể thêm gate chuyên biệt.

### Gate U1 — Confirm-understanding-of-task (HARD GATE)
Trước khi triển khai, AI tóm tắt phạm vi, đầu ra, tiêu chí hoàn thành và giả định để **người giao task xác nhận**. Nếu các nội dung này đã được xác nhận trong ticket hoặc trao đổi, trỏ tới bằng chứng đó.
- **Ngoại lệ.** Người giao task có thể ủy quyền bỏ qua bước xác nhận và cần lưu quyết định vào workspace.
- **Evidence:** Workspace findings / dedicated understanding note / chat confirmation.

### Gate U2 — Confirm-understanding-of-input (soft gate)
Với tài liệu, dữ liệu hoặc code đầu vào, AI ghi nguồn, phiên bản, cách hiểu và câu hỏi cho người giao task. Tiếp tục các phần đủ căn cứ trong lúc các câu hỏi đang được xử lý.
- Task không có input → gate không áp dụng.

### Gate U3 — Open Points tracking (soft gate)
Ghi câu hỏi, người có thẩm quyền, hạn phản hồi và kết luận vào Open Points của workspace. Giữ phần việc phụ thuộc vào quyết định đó ở trạng thái chờ.
- **Vị trí default:** workspace của task (`.ai-work/workspaces/TASK-*/05_open_questions.md`).
- **Override:** Nếu AIP cụ thể đã quy định cách tracking khác → theo AIP.

## 5. Routing — chọn SOP chuyên biệt

| Task type | Nhận biết bằng | SOP file |
|---|---|---|
| Tạo deliverable dự án (thiết kế, mã nguồn, test case) | Đầu ra là artifact kỹ thuật mới | Điều chỉnh mẫu `SOP_DevelopmentTasks.md` trong thư mục `truth/templates/` |
| Review deliverable dự án (peer review, cross-phase review) | Đầu ra là đánh giá và phát hiện cần xử lý | Ghi SOP hoặc checklist review đã được dự án chọn |

**Fallback rule:**
- Khi cách phân loại ảnh hưởng đến phạm vi hoặc tiêu chí hoàn thành, chuyển câu hỏi cho người giao task. Vẫn áp dụng U1–U3.
- Task hoàn toàn không có SOP chuyên biệt → chỉ follow General Principles + Universal Gates.

## 6. Kết thúc task
1. Chạy lint AIWS. Với task code, ghi kết quả build, review và test áp dụng theo AIP. Gắn kết quả với repo, commit và môi trường kiểm tra.
2. Ghi đầu ra cuối và các giới hạn bằng chứng trong `11_output_final.md`. Xử lý capture và đóng AIP theo luồng của AIWS.
3. Ghi riêng tiêu chí nghiệm thu của dự án nếu cần UAT, gồm môi trường, bộ test, lỗi chặn và người phê duyệt.

## 7. Quality Gates (cross-cutting)
- [ ] U1 pass — Người giao task xác nhận phạm vi và tiêu chí hoàn thành hoặc đã ủy quyền bỏ qua.
- [ ] U2 pass — Input understandings ghi ra (hoặc không có input).
- [ ] U3 pass — Mọi open point có conclusion rõ ràng hoặc status pending+ETA.
- [ ] Đã xác định đúng SOP chuyên biệt (hoặc ghi rõ "chỉ theo Universal Gates").
- [ ] Mọi gate của SOP chuyên biệt đã pass.
- [ ] Evidence trail đầy đủ trong workspace.

## 8. Exceptions & Escalation
- Lệch SOP phải có **Approved Deviation** trong AI_WORK_CONTRACT.md (`.ai-work/truth/AI_WORK_CONTRACT.md`).
- Bỏ qua U1 cần có ủy quyền của người giao task và bằng chứng trong workspace.
- Khi chưa rõ thẩm quyền phê duyệt ngoại lệ, chuyển câu hỏi cho người phụ trách SOP.

## References
- Mẫu SOP chuyên biệt nằm trong `.ai-work/truth/templates/`.
- Quyền thao tác và ngoại lệ nằm trong `AI_WORK_CONTRACT.md`.

## Notes
- Điền mục tiêu, phạm vi, thứ tự ưu tiên, người phụ trách và tiêu chí nghiệm thu trước khi ban hành.
