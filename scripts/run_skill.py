#!/usr/bin/env python3
"""Python runner and input validator for ceo-annual-strategic-plan-ogsm."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "476",
  "slug": "ceo-annual-strategic-plan-ogsm",
  "title": "Xây dựng Kế hoạch chiến lược năm theo mô hình OGSM (Mục tiêu - Đo lường)",
  "description": "Hướng dẫn CEO và ban điều hành chuyển hóa tầm nhìn dài hạn thành bản kế hoạch chiến lược năm trên một trang theo khung OGSM (Objective, Goals, Strategies, Measures), liên kết chặt chẽ từ mục tiêu cấp công ty xuống từng phòng ban.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Báo cáo tổng kết năm hiện tại",
      "detail": "Doanh thu, lợi nhuận gộp, EBITDA, dòng tiền thuần, tỷ lệ giữ chân khách hàng và các mục tiêu chưa đạt."
    },
    {
      "field": "Tầm nhìn 3-5 năm & Sứ mệnh",
      "detail": "Định vị dài hạn của doanh nghiệp, thị trường mục tiêu và lợi thế cạnh tranh cốt lõi."
    },
    {
      "field": "Phân tích SWOT & Bối cảnh thị trường",
      "detail": "Xu hướng ngành, động thái đối thủ chính, cơ hội tăng trưởng và rủi ro vĩ mô ảnh hưởng năm tới."
    },
    {
      "field": "Năng lực nguồn lực hiện hữu",
      "detail": "Ngân sách dự kiến, định biên nhân sự chủ chốt, công suất vận hành và hạ tầng công nghệ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định Objective (Mục tiêu định tính tối thượng)",
      "actions": [
        "Chốt 01 câu phát biểu Objective ngắn gọn, truyền cảm hứng nhưng rõ ràng về đích đến trong 12 tháng tới (tối đa 25-30 từ).",
        "Kiểm tra xem Objective đã trả lời được câu hỏi: 'Công ty muốn trở thành gì và chiến thắng ở đâu trong năm nay?' hay chưa."
      ]
    },
    {
      "stepTitle": "Thiết lập Goals (Mục tiêu định lượng cấp công ty)",
      "actions": [
        "Chuyển hóa Objective thành 3-5 chỉ số tài chính và thị trường mang tính kết quả (lagging indicators) như Doanh thu thuần, Biên EBITDA, Thị phần, NPS.",
        "Gắn ngưỡng mục tiêu cụ thể, thời hạn hoàn thành và phân rã theo từng quý để làm mốc kiểm soát."
      ]
    },
    {
      "stepTitle": "Lựa chọn Strategies (Các trụ cột chiến lược cốt lõi)",
      "actions": [
        "Chọn 4-6 lựa chọn chiến lược (Where to Play & How to Win) để đạt được Goals, tránh dàn trải quá 6 trụ cột gây loãng nguồn lực.",
        "Chỉ định rõ 01 lãnh đạo cấp C-level hoặc Trưởng khối chịu trách nhiệm chính (Owner) cho mỗi Strategy."
      ]
    },
    {
      "stepTitle": "Xây dựng Measures (Thước đo thực thi & Kế hoạch hành động)",
      "actions": [
        "Thiết kế 2-3 chỉ số dẫn dắt (leading indicators) cho mỗi Strategy để đo lường tiến độ hàng tuần/hàng tháng.",
        "Liệt kê các sáng kiến trọng tâm (Initiatives), ngân sách phân bổ và mốc hoàn thành theo quý cho từng Measure."
      ]
    },
    {
      "stepTitle": "Thác đổ (Cascade) OGSM xuống phòng ban và rà soát chéo",
      "actions": [
        "Lấy cột Strategy + Measure của cấp công ty làm Objective + Goals cho OGSM của từng phòng ban (Kinh doanh, Marketing, Sản phẩm, Nhân sự, Tài chính).",
        "Tổ chức phiên họp rà soát chéo (Alignment Session) để loại bỏ xung đột mục tiêu giữa các khối trước khi trình HĐQT phê duyệt."
      ]
    }
  ],
  "rules": [
    "Quy tắc 1-trang (One-Page Rule): Toàn bộ OGSM cấp công ty phải gói gọn trên 01 trang A4/A3 ngang để mọi quản lý dễ đọc và ghi nhớ.",
    "Tỷ lệ liên kết: 100% Goals phải có ít nhất 01 Strategy hỗ trợ, và 100% Strategy phải có ít nhất 02 Measures đo được hàng tháng.",
    "Giới hạn trọng tâm: Tối đa 05 Goals và 06 Strategies ở cấp công ty; nếu nhiều hơn phải gộp hoặc loại bỏ ưu tiên thấp."
  ],
  "pitfalls": [
    "Nhầm lẫn giữa Strategy (cách làm khác biệt để thắng) với To-do list (danh sách đầu việc vận hành hàng ngày).",
    "Đặt quá nhiều Goals và Measures khiến đội ngũ không biết đâu là ưu tiên số 1 khi nguồn lực bị giới hạn.",
    "Lập xong OGSM đầu năm rồi cất ngăn kéo, không gắn vào nhịp họp giao ban tháng/quý và hệ thống đánh giá hiệu suất."
  ],
  "checklist": [
    "Bảng OGSM cấp Công ty trên 01 trang hoàn chỉnh (Objective, Goals, Strategies, Measures, Owners).",
    "Bộ OGSM thác đổ cho từng phòng ban chức năng đã được rà soát không xung đột.",
    "Ma trận phân bổ ngân sách và nguồn lực nhân sự gắn với từng Strategy.",
    "Lịch trình rà soát OGSM hàng tháng và cập nhật giữa kỳ (Mid-year Review)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
