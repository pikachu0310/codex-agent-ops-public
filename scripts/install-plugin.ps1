[CmdletBinding()]
param(
    [switch]$Apply,
    [string]$CodexCommand = 'codex'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repositoryRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$marketplacePath = Join-Path $repositoryRoot '.agents/plugins/marketplace.json'

if (-not (Test-Path -LiteralPath $marketplacePath -PathType Leaf)) {
    throw "Marketplace file not found: $marketplacePath"
}

$marketplace = Get-Content -Raw -Encoding UTF8 -LiteralPath $marketplacePath | ConvertFrom-Json
if ($marketplace.name -notmatch '^[A-Za-z0-9_-]+$') {
    throw "Invalid marketplace name in $marketplacePath"
}

$plugin = @($marketplace.plugins | Where-Object name -eq 'codex-intent')
if ($plugin.Count -ne 1) {
    throw 'Expected exactly one codex-intent marketplace entry.'
}

$pluginIdentifier = "codex-intent@$($marketplace.name)"
$commands = @(
    "$CodexCommand plugin marketplace add `"$repositoryRoot`"",
    "$CodexCommand plugin add $pluginIdentifier"
)

Write-Output 'The following commands change the current user Codex plugin configuration:'
$commands | ForEach-Object { Write-Output "  $_" }

if (-not $Apply) {
    [pscustomobject]@{
        Status = 'DRY_RUN'
        Marketplace = $marketplace.name
        Plugin = $pluginIdentifier
        Repository = $repositoryRoot
    }
    exit 0
}

$resolvedCodex = Get-Command $CodexCommand -ErrorAction SilentlyContinue
if (-not $resolvedCodex) {
    throw "Codex CLI not found: $CodexCommand"
}

$pluginHelp = & $resolvedCodex.Source plugin --help 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "The selected Codex CLI does not support plugin commands. Update Codex App/CLI or use the Plugins UI. No marketplace change was made."
}

$marketplaceList = & $resolvedCodex.Source plugin marketplace list 2>&1
if ($LASTEXITCODE -ne 0) {
    throw 'Could not list configured Codex plugin marketplaces. No marketplace change was made.'
}

if (($marketplaceList | Out-String) -notmatch [regex]::Escape($marketplace.name)) {
    & $resolvedCodex.Source plugin marketplace add $repositoryRoot
    if ($LASTEXITCODE -ne 0) {
        throw 'Failed to register the repository marketplace.'
    }
}
else {
    Write-Output "KEEP marketplace $($marketplace.name)"
}

& $resolvedCodex.Source plugin add $pluginIdentifier
if ($LASTEXITCODE -ne 0) {
    throw "Failed to install $pluginIdentifier"
}

[pscustomobject]@{
    Status = 'PLUGIN_INSTALL_OK'
    Marketplace = $marketplace.name
    Plugin = $pluginIdentifier
    Repository = $repositoryRoot
    Next = 'Start a new Codex task before testing the plugin.'
}
