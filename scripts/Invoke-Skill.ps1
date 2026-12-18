<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-google-pmax-merchant-feed.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-google-pmax-merchant-feed'
)

$ErrorActionPreference = 'Stop'
$SkillId = '133'
$SkillSlug = 'ads-google-pmax-merchant-feed'
$RepoUrl = 'https://github.com/vbc-official/ads-google-pmax-merchant-feed.git'

$RequiredInputs = @(
    @{ Field = 'Nguồn Feed sản phẩm & Nền tảng Web'; Detail = 'Số lượng SKU, nền tảng (Shopify, Haravan, Sapo, WooCommerce, Google Sheet) và trạng thái GMC hiện tại.' },
    @{ Field = 'Dữ liệu lợi nhuận & Hiệu suất SKU'; Detail = 'Phân loại SKU theo biên lợi nhuận (Cao/Trung bình/Thấp) hoặc nhóm Best-seller vs Zombie SKU.' },
    @{ Field = 'Tài sản sáng tạo (Assets)'; Detail = 'Ảnh vuông/ngang/dọc chất lượng cao, video sản phẩm (tối thiểu 1 video để PMax không tự ghép slide ảnh kém đẹp), logo.' },
    @{ Field = 'Mục tiêu ROAS & Ngân sách'; Detail = 'Target ROAS mong muốn, ngân sách ngày và danh sách từ khóa thương hiệu (Brand Keywords) cần kiểm soát.' }
)
$Checklist = @(
    'Bảng quy chuẩn tối ưu Product Title, Description và Custom Labels cho Google Merchant Center Feed.',
    'Sơ đồ phân tách chiến dịch PMax theo nhóm SKU (Hero / Margin / Catch-all).',
    'Bộ Asset Group đầy đủ (Text, Ảnh đa tỷ lệ, Video, Audience Signals, Search Themes).',
    'Checklist kiểm soát GMC (Shipping/Return policy, Brand Exclusion, Conversion Value tracking).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tối ưu Google Performance Max và Google Merchant Center Feed'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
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
