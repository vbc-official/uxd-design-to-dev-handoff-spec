<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-design-to-dev-handoff-spec.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-design-to-dev-handoff-spec'
)

$ErrorActionPreference = 'Stop'
$SkillId = '296'
$SkillSlug = 'uxd-design-to-dev-handoff-spec'
$RepoUrl = 'https://github.com/vbc-official/uxd-design-to-dev-handoff-spec.git'

$RequiredInputs = @(
    @{ Field = 'Design Files / Screens'; Detail = 'Figma frames, prototypes, or component variants ready for implementation.' },
    @{ Field = 'Design System / Tech Stack'; Detail = 'Target framework (React, Tailwind, iOS/Android) and existing component library.' },
    @{ Field = 'API / Data Contracts'; Detail = 'Expected field lengths, nullable fields, pagination limits, and async error codes.' },
    @{ Field = 'Acceptance Scope'; Detail = 'Target browsers, breakpoints, and accessibility requirements.' }
)
$Checklist = @(
    'Annotated design spec linking semantic tokens and reusable component variants.',
    'Interactive state matrix (Default, Hover, Focus, Active, Disabled, Loading, Error).',
    'Edge-case & responsive behavior table (truncation, fallbacks, breakpoints).',
    'Engineering & QA acceptance criteria checklist covering functionality and accessibility.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Complete Design-to-Engineering Specs Covering States and Edge Cases'
            Category = 'UI/UX & Design Systems'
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
