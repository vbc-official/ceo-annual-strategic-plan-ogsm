#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="476"
SKILL_SLUG="ceo-annual-strategic-plan-ogsm"
REPO_URL="https://github.com/vbc-official/ceo-annual-strategic-plan-ogsm.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Báo cáo tổng kết năm hiện tại" "Doanh thu, lợi nhuận gộp, EBITDA, dòng tiền thuần, tỷ lệ giữ chân khách hàng và các mục tiêu chưa đạt."
  printf '  - %s: %s\n' "Tầm nhìn 3-5 năm & Sứ mệnh" "Định vị dài hạn của doanh nghiệp, thị trường mục tiêu và lợi thế cạnh tranh cốt lõi."
  printf '  - %s: %s\n' "Phân tích SWOT & Bối cảnh thị trường" "Xu hướng ngành, động thái đối thủ chính, cơ hội tăng trưởng và rủi ro vĩ mô ảnh hưởng năm tới."
  printf '  - %s: %s\n' "Năng lực nguồn lực hiện hữu" "Ngân sách dự kiến, định biên nhân sự chủ chốt, công suất vận hành và hạ tầng công nghệ."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng OGSM cấp Công ty trên 01 trang hoàn chỉnh (Objective, Goals, Strategies, Measures, Owners)."
  printf '%s\n' "2. [ ] Bộ OGSM thác đổ cho từng phòng ban chức năng đã được rà soát không xung đột."
  printf '%s\n' "3. [ ] Ma trận phân bổ ngân sách và nguồn lực nhân sự gắn với từng Strategy."
  printf '%s\n' "4. [ ] Lịch trình rà soát OGSM hàng tháng và cập nhật giữa kỳ (Mid-year Review)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
