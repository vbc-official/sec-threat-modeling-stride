<#
.SYNOPSIS
PowerShell runner for standalone skill repository sec-threat-modeling-stride.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sec-threat-modeling-stride'
)

$ErrorActionPreference = 'Stop'
$SkillId = '151'
$SkillSlug = 'sec-threat-modeling-stride'
$RepoUrl = 'https://github.com/vbc-official/sec-threat-modeling-stride.git'

$RequiredInputs = @(
    @{ Field = 'Architecture Diagram or Spec'; Detail = 'System components, protocols, ports, and third-party services in Mermaid, Markdown, or text form.' },
    @{ Field = 'Asset & Data Classification'; Detail = 'Inventory of sensitive data (PII, credentials, payment tokens, IP) and where each is stored or processed.' },
    @{ Field = 'Trust Boundaries & Actors'; Detail = 'List of user roles, service identities, external callers, and network/privilege boundaries.' },
    @{ Field = 'Deployment Environment'; Detail = 'Cloud provider, runtime (Kubernetes, serverless, VM), and existing perimeter controls.' }
)
$Checklist = @(
    'Versioned Data Flow Diagram (DFD) with numbered trust boundaries and asset classifications.',
    'STRIDE Threat Register table with Threat ID, Category, Affected Flow, Severity, Mitigation, and Status.',
    'Linked security test cases or Jira/GitHub tickets for all unresolved High and Critical findings.',
    'Sign-off record from Engineering Lead and Security Reviewer.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Systematic Architecture Threat Modeling Using STRIDE'
            Category = 'Cybersecurity & AppSec'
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
