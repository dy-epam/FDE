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

$requiredPaths = @(
    (Join-Path $targetAbs "01-problem-statement.md"),
    (Join-Path $targetAbs "02-delegation-analysis.md"),
    (Join-Path $targetAbs "03-agent-spec.md"),
    (Join-Path $targetAbs "04-validation-design.md"),
    (Join-Path $targetAbs "05-assumptions-and-unknowns.md"),
    (Join-Path $targetAbs "06-implementation-plan.md"),
    (Join-Path $targetAbs "discovery\discovery-session-prompt.md"),
    (Join-Path $targetAbs "discovery"),
    (Join-Path $targetAbs "build-loop\iteration-1"),
    (Join-Path $targetAbs "run-meta")
)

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
