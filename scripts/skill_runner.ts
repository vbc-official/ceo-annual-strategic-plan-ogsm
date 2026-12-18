import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
