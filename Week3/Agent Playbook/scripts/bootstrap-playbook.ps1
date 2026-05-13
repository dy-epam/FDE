<#
.SYNOPSIS
    Bootstrap the Gate 3 deliverable folder with templates and run-meta.
.PARAMETER TargetFolder
    Path to the target output folder (relative or absolute).
.PARAMETER Force
    Overwrite existing files if present.
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$TargetFolder,

    [switch]$Force
)

$ErrorActionPreference = "Stop"

# Resolve paths
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
. "$ScriptDir\playbook-config.ps1"

$TargetFolder = [System.IO.Path]::GetFullPath($TargetFolder)
$TemplateDir = Join-Path (Split-Path -Parent $ScriptDir) "templates"

Write-Host "Gate 3 Bootstrap" -ForegroundColor Cyan
Write-Host "  Target:    $TargetFolder"
Write-Host "  Templates: $TemplateDir"
Write-Host "  Force:     $Force"
Write-Host ""

# Create target folder
if (-not (Test-Path $TargetFolder)) {
    New-Item -ItemType Directory -Path $TargetFolder -Force | Out-Null
    Write-Host "  [CREATED] $TargetFolder" -ForegroundColor Green
}

# Create run-meta folder
$RunMetaDir = Join-Path $TargetFolder "run-meta"
if (-not (Test-Path $RunMetaDir)) {
    New-Item -ItemType Directory -Path $RunMetaDir -Force | Out-Null
    Write-Host "  [CREATED] $RunMetaDir" -ForegroundColor Green
}

# Copy templates to output
$created = 0
$skipped = 0

foreach ($mapping in $TemplateToOutputMap) {
    $templatePath = Join-Path $TemplateDir $mapping.Template
    $outputPath = Join-Path $TargetFolder $mapping.Output

    if ((Test-Path $outputPath) -and -not $Force) {
        Write-Host "  [SKIPPED] $($mapping.Output) (exists)" -ForegroundColor Yellow
        $skipped++
        continue
    }

    if (-not (Test-Path $templatePath)) {
        Write-Warning "Template not found: $templatePath"
        continue
    }

    $content = Get-Content -Path $templatePath -Raw
    $content = $content -replace '<SCENARIO_ID>', $ScenarioId
    $content = $content -replace '<SCENARIO_NAME>', $ScenarioName
    $content = $content -replace '<DATE>', (Get-Date -Format "yyyy-MM-dd")

    Set-Content -Path $outputPath -Value $content -Encoding utf8
    Write-Host "  [CREATED] $($mapping.Output)" -ForegroundColor Green
    $created++
}

# Create empty glossary placeholder
$glossaryPath = Join-Path $TargetFolder "glossary.md"
if (-not (Test-Path $glossaryPath) -or $Force) {
    $glossaryContent = @"
# Shared Glossary — MedFlex Capability Specifications

> Shared across D4a (Intake Parser) and D4b (Matching Agent)
> Date: $(Get-Date -Format "yyyy-MM-dd")

## Terms

| Term | Definition | Example | Used in |
|------|-----------|---------|---------|
| | | | D4a / D4b / Both |

"@
    Set-Content -Path $glossaryPath -Value $glossaryContent -Encoding utf8
    Write-Host "  [CREATED] glossary.md" -ForegroundColor Green
    $created++
}

# Create orchestration state
$statePath = Join-Path $RunMetaDir "orchestration-state.json"
$stateContent = @{
    scenario_id = $ScenarioId
    scenario_name = $ScenarioName
    current_stage = "PRE_FLIGHT_BOOTSTRAP"
    status = "PASS"
    timestamp = (Get-Date -Format "o")
    stages_completed = @()
} | ConvertTo-Json -Depth 3
Set-Content -Path $statePath -Value $stateContent -Encoding utf8
Write-Host "  [CREATED] run-meta/orchestration-state.json" -ForegroundColor Green

# Create orchestration events log
$eventsPath = Join-Path $RunMetaDir "orchestration-events.jsonl"
$eventEntry = @{
    stage = "PRE_FLIGHT_BOOTSTRAP"
    status = "PASS"
    action = "bootstrap"
    files_created = $created
    files_skipped = $skipped
    timestamp = (Get-Date -Format "o")
} | ConvertTo-Json -Compress
Set-Content -Path $eventsPath -Value $eventEntry -Encoding utf8
Write-Host "  [CREATED] run-meta/orchestration-events.jsonl" -ForegroundColor Green

# Validation
Write-Host ""
Write-Host "Bootstrap complete: $created created, $skipped skipped." -ForegroundColor Cyan

$missing = @()
foreach ($path in $RequiredRelativePaths) {
    $fullPath = Join-Path $TargetFolder $path
    if (-not (Test-Path $fullPath)) {
        $missing += $path
    }
}

if ($missing.Count -gt 0) {
    Write-Warning "Missing required paths after bootstrap:"
    foreach ($m in $missing) {
        Write-Warning "  - $m"
    }
    exit 1
}

Write-Host "All required paths present. Bootstrap PASS." -ForegroundColor Green
