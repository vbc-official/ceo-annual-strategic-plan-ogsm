# Xây dựng Kế hoạch chiến lược năm theo mô hình OGSM (Mục tiêu - Đo lường)

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-annual-strategic-plan-ogsm` | **Giấy phép:** MIT

Hướng dẫn CEO và ban điều hành chuyển hóa tầm nhìn dài hạn thành bản kế hoạch chiến lược năm trên một trang theo khung OGSM (Objective, Goals, Strategies, Measures), liên kết chặt chẽ từ mục tiêu cấp công ty xuống từng phòng ban.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Kế hoạch chiến lược năm theo mô hình OGSM (Mục tiêu - Đo lường)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp bước vào chu kỳ lập kế hoạch quý IV cho năm tài chính tiếp theo và cần thống nhất định hướng toàn công ty trên một trang duy nhất.
- Chiến lược hiện tại bị rời rạc giữa tầm nhìn của CEO với KPI vận hành hàng tháng của các khối kinh doanh, tài chính và vận hành.
- Cần tái thiết lập trọng tâm ưu tiên khi thị trường biến động hoặc sau khi công ty vừa gọi vốn, mở rộng quy mô.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-annual-strategic-plan-ogsm` để thực hiện: Xây dựng Kế hoạch chiến lược năm theo mô hình OGSM (Mục tiêu - Đo lường)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Kế hoạch chiến lược năm theo mô hình OGSM (Mục tiêu - Đo lường)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Kế hoạch chiến lược năm theo mô hình OGSM (Mục tiêu - Đo lường)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Phương pháp luận OGSM (Objective - Goals - Strategies - Measures) chuẩn quản trị chiến lược doanh nghiệp.
- Nguyên tắc liên kết chiến lược Balanced Scorecard (BSC) 4 khía cạnh: Tài chính, Khách hàng, Quy trình nội bộ, Học hỏi & Phát triển.
- Nghị quyết Đại hội đồng cổ đông / Hội đồng thành viên và Điều lệ doanh nghiệp về kế hoạch kinh doanh hằng năm theo Luật Doanh nghiệp 2020.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Báo cáo tổng kết năm hiện tại** | Doanh thu, lợi nhuận gộp, EBITDA, dòng tiền thuần, tỷ lệ giữ chân khách hàng và các mục tiêu chưa đạt. |
| **Tầm nhìn 3-5 năm & Sứ mệnh** | Định vị dài hạn của doanh nghiệp, thị trường mục tiêu và lợi thế cạnh tranh cốt lõi. |
| **Phân tích SWOT & Bối cảnh thị trường** | Xu hướng ngành, động thái đối thủ chính, cơ hội tăng trưởng và rủi ro vĩ mô ảnh hưởng năm tới. |
| **Năng lực nguồn lực hiện hữu** | Ngân sách dự kiến, định biên nhân sự chủ chốt, công suất vận hành và hạ tầng công nghệ. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Báo cáo tổng kết năm hiện tại": "<Doanh thu, lợi nhuận gộp, EBITDA, dòng tiền thuầ>",
  "Tầm nhìn 3-5 năm & Sứ mệnh": "<Định vị dài hạn của doanh nghiệp, thị trường mục>",
  "Phân tích SWOT & Bối cảnh thị trường": "<Xu hướng ngành, động thái đối thủ chính, cơ hội >",
  "Năng lực nguồn lực hiện hữu": "<Ngân sách dự kiến, định biên nhân sự chủ chốt, c>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định Objective (Mục tiêu định tính tối thượng)
  - Chốt 01 câu phát biểu Objective ngắn gọn, truyền cảm hứng nhưng rõ ràng về đích đến trong 12 tháng tới (tối đa 25-30 từ).
  - Kiểm tra xem Objective đã trả lời được câu hỏi: 'Công ty muốn trở thành gì và chiến thắng ở đâu trong năm nay?' hay chưa.

### Bước 2: Thiết lập Goals (Mục tiêu định lượng cấp công ty)
  - Chuyển hóa Objective thành 3-5 chỉ số tài chính và thị trường mang tính kết quả (lagging indicators) như Doanh thu thuần, Biên EBITDA, Thị phần, NPS.
  - Gắn ngưỡng mục tiêu cụ thể, thời hạn hoàn thành và phân rã theo từng quý để làm mốc kiểm soát.

### Bước 3: Lựa chọn Strategies (Các trụ cột chiến lược cốt lõi)
  - Chọn 4-6 lựa chọn chiến lược (Where to Play & How to Win) để đạt được Goals, tránh dàn trải quá 6 trụ cột gây loãng nguồn lực.
  - Chỉ định rõ 01 lãnh đạo cấp C-level hoặc Trưởng khối chịu trách nhiệm chính (Owner) cho mỗi Strategy.

### Bước 4: Xây dựng Measures (Thước đo thực thi & Kế hoạch hành động)
  - Thiết kế 2-3 chỉ số dẫn dắt (leading indicators) cho mỗi Strategy để đo lường tiến độ hàng tuần/hàng tháng.
  - Liệt kê các sáng kiến trọng tâm (Initiatives), ngân sách phân bổ và mốc hoàn thành theo quý cho từng Measure.

### Bước 5: Thác đổ (Cascade) OGSM xuống phòng ban và rà soát chéo
  - Lấy cột Strategy + Measure của cấp công ty làm Objective + Goals cho OGSM của từng phòng ban (Kinh doanh, Marketing, Sản phẩm, Nhân sự, Tài chính).
  - Tổ chức phiên họp rà soát chéo (Alignment Session) để loại bỏ xung đột mục tiêu giữa các khối trước khi trình HĐQT phê duyệt.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc 1-trang (One-Page Rule): Toàn bộ OGSM cấp công ty phải gói gọn trên 01 trang A4/A3 ngang để mọi quản lý dễ đọc và ghi nhớ.
- Tỷ lệ liên kết: 100% Goals phải có ít nhất 01 Strategy hỗ trợ, và 100% Strategy phải có ít nhất 02 Measures đo được hàng tháng.
- Giới hạn trọng tâm: Tối đa 05 Goals và 06 Strategies ở cấp công ty; nếu nhiều hơn phải gộp hoặc loại bỏ ưu tiên thấp.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nhầm lẫn giữa Strategy (cách làm khác biệt để thắng) với To-do list (danh sách đầu việc vận hành hàng ngày).
- [!] Đặt quá nhiều Goals và Measures khiến đội ngũ không biết đâu là ưu tiên số 1 khi nguồn lực bị giới hạn.
- [!] Lập xong OGSM đầu năm rồi cất ngăn kéo, không gắn vào nhịp họp giao ban tháng/quý và hệ thống đánh giá hiệu suất.

### Checklist đầu ra bắt buộc
- [ ] Bảng OGSM cấp Công ty trên 01 trang hoàn chỉnh (Objective, Goals, Strategies, Measures, Owners).
- [ ] Bộ OGSM thác đổ cho từng phòng ban chức năng đã được rà soát không xung đột.
- [ ] Ma trận phân bổ ngân sách và nguồn lực nhân sự gắn với từng Strategy.
- [ ] Lịch trình rà soát OGSM hàng tháng và cập nhật giữa kỳ (Mid-year Review).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-annual-strategic-plan-ogsm.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-annual-strategic-plan-ogsm` (Windows) hoặc `~/.gemini/config/plugins/ceo-annual-strategic-plan-ogsm` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-annual-strategic-plan-ogsm/` vào `.agents/skills/ceo-annual-strategic-plan-ogsm` hoặc `.claude/skills/ceo-annual-strategic-plan-ogsm`.

### Cấu trúc tệp trong Repository
```text
ceo-annual-strategic-plan-ogsm/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-annual-strategic-plan-ogsm/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
