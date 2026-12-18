<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-annual-strategic-plan-ogsm.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-annual-strategic-plan-ogsm'
)

$ErrorActionPreference = 'Stop'
$SkillId = '476'
$SkillSlug = 'ceo-annual-strategic-plan-ogsm'
$RepoUrl = 'https://github.com/vbc-official/ceo-annual-strategic-plan-ogsm.git'

$RequiredInputs = @(
    @{ Field = 'Báo cáo tổng kết năm hiện tại'; Detail = 'Doanh thu, lợi nhuận gộp, EBITDA, dòng tiền thuần, tỷ lệ giữ chân khách hàng và các mục tiêu chưa đạt.' },
    @{ Field = 'Tầm nhìn 3-5 năm & Sứ mệnh'; Detail = 'Định vị dài hạn của doanh nghiệp, thị trường mục tiêu và lợi thế cạnh tranh cốt lõi.' },
    @{ Field = 'Phân tích SWOT & Bối cảnh thị trường'; Detail = 'Xu hướng ngành, động thái đối thủ chính, cơ hội tăng trưởng và rủi ro vĩ mô ảnh hưởng năm tới.' },
    @{ Field = 'Năng lực nguồn lực hiện hữu'; Detail = 'Ngân sách dự kiến, định biên nhân sự chủ chốt, công suất vận hành và hạ tầng công nghệ.' }
)
$Checklist = @(
    'Bảng OGSM cấp Công ty trên 01 trang hoàn chỉnh (Objective, Goals, Strategies, Measures, Owners).',
    'Bộ OGSM thác đổ cho từng phòng ban chức năng đã được rà soát không xung đột.',
    'Ma trận phân bổ ngân sách và nguồn lực nhân sự gắn với từng Strategy.',
    'Lịch trình rà soát OGSM hàng tháng và cập nhật giữa kỳ (Mid-year Review).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Kế hoạch chiến lược năm theo mô hình OGSM (Mục tiêu - Đo lường)'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
