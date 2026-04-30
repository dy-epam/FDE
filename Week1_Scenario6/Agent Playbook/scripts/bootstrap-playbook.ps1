param(
    [Parameter(Mandatory = $true)]
    [string]$TargetFolder,

    [string]$ScenarioId = "",
    [string]$ScenarioName = "",
    [string]$ScenarioText = "",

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
New-DirIfMissing -Path (Join-Path $targetAbs "discovery") -CreatedDirs ([ref]$createdDirs)
New-DirIfMissing -Path (Join-Path $targetAbs "build-loop") -CreatedDirs ([ref]$createdDirs)
New-DirIfMissing -Path (Join-Path $targetAbs "build-loop\iteration-1") -CreatedDirs ([ref]$createdDirs)
New-DirIfMissing -Path (Join-Path $targetAbs "run-meta") -CreatedDirs ([ref]$createdDirs)

$fileMap = @(
    @{ Template = "01-problem-statement.template.md"; Output = "01-problem-statement.md" },
    @{ Template = "02-delegation-analysis.template.md"; Output = "02-delegation-analysis.md" },
    @{ Template = "03-agent-spec.template.md"; Output = "03-agent-spec.md" },
    @{ Template = "04-validation-design.template.md"; Output = "04-validation-design.md" },
    @{ Template = "05-assumptions-and-unknowns.template.md"; Output = "05-assumptions-and-unknowns.md" },
    @{ Template = "06-implementation-plan.template.md"; Output = "06-implementation-plan.md" }
)

foreach ($item in $fileMap) {
    $templatePath = Join-Path $templatesDir $item.Template
    $outputPath = Join-Path $targetAbs $item.Output
    Write-FileFromTemplate `
        -TemplatePath $templatePath `
        -OutputPath $outputPath `
        -Tokens @{} `
        -ForceWrite $Force.IsPresent `
        -CreatedFiles ([ref]$createdFiles) `
        -SkippedFiles ([ref]$skippedFiles)
}

$discoveryTemplatePath = Join-Path $templatesDir "discovery-session-prompt.template.md"
$discoveryOutputPath = Join-Path $targetAbs "discovery\discovery-session-prompt.md"
$tokens = @{
    "<SCENARIO_ID>" = $ScenarioId
    "<SCENARIO_NAME>" = $ScenarioName
    "<TARGET>" = $targetAbs
    "<SCENARIO_TEXT>" = $ScenarioText
    "<PRIMARY_CLIENT_PERSONA>" = "TBD by orchestrator for scenario context"
    "<SECONDARY_PERSONAS>" = "TBD by orchestrator if needed"
    "<INTERVIEW_QUESTIONS>" = "TBD by orchestrator based on scenario unknowns"
}

Write-FileFromTemplate `
    -TemplatePath $discoveryTemplatePath `
    -OutputPath $discoveryOutputPath `
    -Tokens $tokens `
    -ForceWrite $Force.IsPresent `
    -CreatedFiles ([ref]$createdFiles) `
    -SkippedFiles ([ref]$skippedFiles)

$requiredPaths = @(
    (Join-Path $targetAbs "01-problem-statement.md"),
    (Join-Path $targetAbs "02-delegation-analysis.md"),
    (Join-Path $targetAbs "03-agent-spec.md"),
    (Join-Path $targetAbs "04-validation-design.md"),
    (Join-Path $targetAbs "05-assumptions-and-unknowns.md"),
    (Join-Path $targetAbs "06-implementation-plan.md"),
    (Join-Path $targetAbs "discovery\discovery-session-prompt.md"),
    (Join-Path $targetAbs "discovery"),
    (Join-Path $targetAbs "build-loop\iteration-1")
)

$missingAfterBootstrap = @()
foreach ($path in $requiredPaths) {
    if (-not (Test-Path -LiteralPath $path)) {
        $missingAfterBootstrap += $path
    }
}

$status = if ($missingAfterBootstrap.Count -eq 0) { "PASS" } else { "FAIL" }

if ($status -ne "PASS") {
    Write-Error "Bootstrap failed. Missing required paths remain: $($missingAfterBootstrap -join ', ')"
}

Write-Output "Bootstrap $status. Target: $targetAbs"
Write-Output "Created directories: $($createdDirs.Count)"
Write-Output "Created files: $($createdFiles.Count)"
Write-Output "Skipped existing files: $($skippedFiles.Count)"
