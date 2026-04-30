<#
.SYNOPSIS
  Pipe a prompt file to codemie-claude (headless) with a short wrapper -p string.

.PARAMETER PromptFile
  Path to the file whose contents are sent on stdin (full path or relative to WorkingDirectory).

.PARAMETER WorkingDirectory
  Directory to Set-Location before invoking codemie-claude. Defaults to this script's folder.

.PARAMETER WrapperPrompt
  Short -p instruction; the main spec should live in PromptFile on stdin.

.PARAMETER AllowedTools
  Comma-separated list for --allowedTools. Use empty string to omit the flag.

.PARAMETER OutputFormat
  Passed to --output-format (e.g. json, text).

.PARAMETER NoBare
  If set, do not pass --bare.

.PARAMETER CodemieExe
  Executable name or path (default: codemie-claude).

.PARAMETER AdditionalArgs
  Extra arguments passed through to codemie-claude after the fixed flags.
#>
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$PromptFile,

    [string]$WorkingDirectory = "",

    [string]$WrapperPrompt = "Follow the instructions in the document passed via stdin exactly. Work in the current directory. Create or update the files named there.",

    [string]$AllowedTools = "Bash,Read,Edit",

    [ValidateSet("json", "text")]
    [string]$OutputFormat = "json",

    [switch]$NoBare,

    [string]$CodemieExe = "codemie-claude",

    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$AdditionalArgs = @()
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
if ([string]::IsNullOrWhiteSpace($WorkingDirectory)) {
    $WorkingDirectory = $scriptDir
}
$WorkingDirectory = [System.IO.Path]::GetFullPath($WorkingDirectory)

if (-not [System.IO.Path]::IsPathRooted($PromptFile)) {
    $PromptFile = Join-Path $WorkingDirectory $PromptFile
}
$PromptFile = [System.IO.Path]::GetFullPath($PromptFile)

if (-not (Test-Path -LiteralPath $PromptFile)) {
    throw "Prompt file not found: $PromptFile"
}

Set-Location -LiteralPath $WorkingDirectory

$cliArgs = [System.Collections.Generic.List[string]]::new()
if (-not $NoBare.IsPresent) {
    $cliArgs.Add("--bare")
}
$cliArgs.Add("-p")
$cliArgs.Add($WrapperPrompt)
$cliArgs.Add("--output-format")
$cliArgs.Add($OutputFormat)
if (-not [string]::IsNullOrWhiteSpace($AllowedTools)) {
    $cliArgs.Add("--allowedTools")
    $cliArgs.Add($AllowedTools)
}
foreach ($a in $AdditionalArgs) {
    if (-not [string]::IsNullOrWhiteSpace($a)) {
        $cliArgs.Add($a)
    }
}

Get-Content -LiteralPath $PromptFile -Raw |
    & $CodemieExe @cliArgs
