param(
    [Parameter(Mandatory = $true)]
    [string]$TargetFolder,

    [string]$ScenarioId = "",
    [string]$ScenarioName = "",
    [switch]$Force
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function New-DirIfMissing {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path,
        [Parameter(Mandatory = $true)]
        [ref]$CreatedDirs
    )

    if (-not (Test-Path -LiteralPath $Path)) {
        New-Item -ItemType Directory -Path $Path | Out-Null
        $CreatedDirs.Value += $Path
    }
}

function Write-FileFromTemplate {
    param(
        [Parameter(Mandatory = $true)]
        [string]$TemplatePath,
        [Parameter(Mandatory = $true)]
        [string]$OutputPath,
        [Parameter(Mandatory = $true)]
        [hashtable]$Tokens,
        [Parameter(Mandatory = $true)]
        [bool]$ForceWrite,
        [Parameter(Mandatory = $true)]
        [ref]$CreatedFiles,
        [Parameter(Mandatory = $true)]
        [ref]$SkippedFiles
    )

    if ((Test-Path -LiteralPath $OutputPath) -and (-not $ForceWrite)) {
        $SkippedFiles.Value += $OutputPath
        return
    }

    $content = Get-Content -LiteralPath $TemplatePath -Raw
    foreach ($token in $Tokens.Keys) {
        $content = $content.Replace($token, [string]$Tokens[$token])
    }

    Set-Content -LiteralPath $OutputPath -Value $content -NoNewline
    $CreatedFiles.Value += $OutputPath
}

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$playbookDir = Split-Path -Parent $scriptDir
$templatesDir = Join-Path $playbookDir "templates"
$configPath = Join-Path $scriptDir "playbook-config.ps1"
. $configPath

$targetAbs = if ([System.IO.Path]::IsPathRooted($TargetFolder)) {
    $TargetFolder
} else {
    Join-Path (Get-Location) $TargetFolder
}
$targetAbs = [System.IO.Path]::GetFullPath($targetAbs)

$createdDirs = @()
$createdFiles = @()
$skippedFiles = @()

New-DirIfMissing -Path $targetAbs -CreatedDirs ([ref]$createdDirs)
New-DirIfMissing -Path (Join-Path $targetAbs "run-meta") -CreatedDirs ([ref]$createdDirs)

foreach ($item in $TemplateToOutputMap) {
    $templatePath = Join-Path $templatesDir $item.Template
    $outputPath = Join-Path $targetAbs $item.Output
    Write-FileFromTemplate `
        -TemplatePath $templatePath `
        -OutputPath $outputPath `
        -Tokens @{
            "<SCENARIO_ID>" = $ScenarioId
            "<SCENARIO_NAME>" = $ScenarioName
        } `
        -ForceWrite $Force.IsPresent `
        -CreatedFiles ([ref]$createdFiles) `
        -SkippedFiles ([ref]$skippedFiles)
}

$statePath = Join-Path $targetAbs "run-meta/orchestration-state.json"
if ((-not (Test-Path -LiteralPath $statePath)) -or $Force.IsPresent) {
    $stateObj = [ordered]@{
        scenario_id = $ScenarioId
        scenario_name = $ScenarioName
        target_folder = $targetAbs
        current_stage = "PRE_FLIGHT_BOOTSTRAP"
        status = "PASS"
        updated_at = (Get-Date).ToString("o")
    }
    ($stateObj | ConvertTo-Json -Depth 8) | Set-Content -LiteralPath $statePath -NoNewline
    if (-not ($createdFiles -contains $statePath)) {
        $createdFiles += $statePath
    }
}

$eventsPath = Join-Path $targetAbs "run-meta/orchestration-events.jsonl"
if ((-not (Test-Path -LiteralPath $eventsPath)) -or $Force.IsPresent) {
    $eventObj = [ordered]@{
        timestamp = (Get-Date).ToString("o")
        stage = "PRE_FLIGHT_BOOTSTRAP"
        status = "PASS"
        details = "Bootstrap completed."
    }
    ($eventObj | ConvertTo-Json -Compress) | Set-Content -LiteralPath $eventsPath -NoNewline
    if (-not ($createdFiles -contains $eventsPath)) {
        $createdFiles += $eventsPath
    }
}

$requiredPaths = @()
foreach ($relativePath in $RequiredRelativePaths) {
    $requiredPaths += (Join-Path $targetAbs $relativePath)
}

$missing = @()
foreach ($path in $requiredPaths) {
    if (-not (Test-Path -LiteralPath $path)) {
        $missing += $path
    }
}

if ($missing.Count -gt 0) {
    Write-Error "Bootstrap failed. Missing required paths: $($missing -join ', ')"
}

Write-Output "Bootstrap PASS. Target: $targetAbs"
Write-Output "Created directories: $($createdDirs.Count)"
Write-Output "Created files: $($createdFiles.Count)"
Write-Output "Skipped existing files: $($skippedFiles.Count)"
