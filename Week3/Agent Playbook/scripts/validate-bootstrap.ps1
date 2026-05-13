<#
.SYNOPSIS
    Validate that a Gate 3 bootstrap completed successfully.
.PARAMETER TargetFolder
    Path to the target output folder to validate.
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$TargetFolder
)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
. "$ScriptDir\playbook-config.ps1"

$TargetFolder = [System.IO.Path]::GetFullPath($TargetFolder)

Write-Host "Validating bootstrap: $TargetFolder" -ForegroundColor Cyan

$missing = @()
foreach ($path in $RequiredRelativePaths) {
    $fullPath = Join-Path $TargetFolder $path
    if (-not (Test-Path $fullPath)) {
        $missing += $path
    }
}

if ($missing.Count -gt 0) {
    Write-Error "Bootstrap validation FAILED. Missing paths:`n$($missing | ForEach-Object { "  - $_" } | Out-String)"
    exit 1
}

# Check orchestration state is valid JSON
$statePath = Join-Path $TargetFolder "run-meta/orchestration-state.json"
try {
    $state = Get-Content -Path $statePath -Raw | ConvertFrom-Json
    if ($state.current_stage -ne "PRE_FLIGHT_BOOTSTRAP") {
        Write-Warning "Orchestration state shows stage '$($state.current_stage)' — expected PRE_FLIGHT_BOOTSTRAP for fresh bootstrap."
    }
    if ($state.status -ne "PASS") {
        Write-Warning "Orchestration state shows status '$($state.status)' — expected PASS."
    }
} catch {
    Write-Error "orchestration-state.json is not valid JSON: $_"
    exit 1
}

Write-Host "Bootstrap validation PASS. Target: $TargetFolder" -ForegroundColor Green
Write-Host "  Files verified: $($RequiredRelativePaths.Count)"
Write-Host "  State: $($state.current_stage) = $($state.status)"
