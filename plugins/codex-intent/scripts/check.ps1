[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$pluginRoot = [System.IO.Path]::GetFullPath((Split-Path -Parent $PSScriptRoot))
$errors = [System.Collections.Generic.List[string]]::new()

function Assert-True {
    param([bool]$Condition, [string]$Message)

    if (-not $Condition) {
        $script:errors.Add($Message)
    }
}

function Read-Utf8 {
    param([string]$Path)

    Get-Content -Raw -Encoding UTF8 -LiteralPath $Path
}

$requiredFiles = @(
    '.codex-plugin/plugin.json',
    'skills/codex-intent/SKILL.md',
    'skills/codex-intent/agents/openai.yaml',
    'skills/codex-intent/references/protocol.md',
    'scripts/check.ps1'
)

foreach ($relativePath in $requiredFiles) {
    $absolutePath = Join-Path $pluginRoot $relativePath
    Assert-True (Test-Path -LiteralPath $absolutePath -PathType Leaf) "missing: $relativePath"
}

try {
    $manifestPath = Join-Path $pluginRoot '.codex-plugin/plugin.json'
    $manifest = Read-Utf8 $manifestPath | ConvertFrom-Json
    Assert-True ($manifest.name -ceq 'codex-intent') 'manifest name must be codex-intent'
    Assert-True ($manifest.version -match '^0[.]3[.]0(?:[+]codex[.][a-z0-9.-]+)?$') 'manifest version must be 0.3.0 with an optional cachebuster'
    Assert-True ($manifest.skills -ceq './skills/') 'manifest skills path must be ./skills/'

    foreach ($unsupported in @('hooks', 'mcpServers', 'apps')) {
        Assert-True ($null -eq $manifest.PSObject.Properties[$unsupported]) "manifest must not declare $unsupported"
    }
}
catch {
    $errors.Add("manifest is not valid JSON: $($_.Exception.Message)")
}

$skillPath = Join-Path $pluginRoot 'skills/codex-intent/SKILL.md'
$skillText = Read-Utf8 $skillPath
$skillBytes = [System.IO.File]::ReadAllBytes($skillPath).Length
Assert-True ($skillBytes -le 12288) "SKILL.md exceeds 12 KiB: $skillBytes bytes"
Assert-True ($skillText.StartsWith("---`nname: codex-intent`n")) 'SKILL.md frontmatter must start with the expected name'

$protocolPath = Join-Path $pluginRoot 'skills/codex-intent/references/protocol.md'
$protocolText = Read-Utf8 $protocolPath

foreach ($requiredPhrase in @(
    '# Codex Intent protocol v3',
    'create_thread',
    'Local',
    'Worktree',
    'projectless',
    'codex/TNNN-',
    '::created-thread{threadId=',
    '::created-thread{clientThreadId='
)) {
    Assert-True ($protocolText.Contains($requiredPhrase)) "missing protocol contract: $requiredPhrase"
}

$textFiles = Get-ChildItem -LiteralPath $pluginRoot -Recurse -File | Where-Object {
    $_.Name -ne 'check.ps1' -and
    $_.Extension -in @('.md', '.yaml', '.yml', '.json', '.ps1', '.txt', '')
}
$allText = ($textFiles | ForEach-Object { Read-Utf8 $_.FullName }) -join "`n"

foreach ($forbidden in @(
    'workerThreadId',
    'sweep-lock[.]ps1',
    'set_thread_archived',
    'sk-[A-Za-z0-9_-]{20,}',
    'gh[pousr]_[A-Za-z0-9]{20,}',
    'BEGIN [A-Z ]*PRIVATE KEY'
)) {
    Assert-True (-not [regex]::IsMatch($allText, $forbidden, 'IgnoreCase')) "forbidden content detected: $forbidden"
}

if ($errors.Count -gt 0) {
    foreach ($validationError in $errors) {
        Write-Error $validationError -ErrorAction Continue
    }

    exit 1
}

[pscustomobject]@{
    ok = $true
    version = $manifest.version
    skillBytes = $skillBytes
    files = $requiredFiles.Count
} | ConvertTo-Json -Compress
