param(
    [Parameter(Mandatory = $true)]
    [string]$TargetFolder
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$targetAbs = if ([System.IO.Path]::IsPathRooted($TargetFolder)) {
    $TargetFolder
} else {
    Join-Path (Get-Location) $TargetFolder
}
$targetAbs = [System.IO.Path]::GetFullPath($targetAbs)
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$configPath = Join-Path $scriptDir "playbook-config.ps1"
. $configPath

$requiredPaths = @()
foreach ($relativePath in $RequiredRelativePaths) {
    $requiredPaths += (Join-Path $targetAbs $relativePath)
}

$missingPaths = @()
foreach ($path in $requiredPaths) {
    if (-not (Test-Path -LiteralPath $path)) {
        $missingPaths += $path
    }
}

if ($missingPaths.Count -gt 0) {
    Write-Error "Bootstrap validation failed. Missing required paths: $($missingPaths -join ', ')"
}

Write-Output "Bootstrap validation PASS. Target: $targetAbs"
