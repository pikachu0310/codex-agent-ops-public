[CmdletBinding()]
param(
    [string]$Destination
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$sourceRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
if (-not $Destination) {
    $Destination = $sourceRoot
}
else {
    $Destination = [System.IO.Path]::GetFullPath($Destination)
}

$contextDirectory = Join-Path $Destination 'context'
New-Item -ItemType Directory -Path $contextDirectory -Force | Out-Null

$created = 0
$kept = 0
foreach ($name in @('ME', 'PROJECTS', 'CANDIDATES')) {
    $sourceFile = Join-Path $sourceRoot "context/examples/$name.example.md"
    $targetFile = Join-Path $contextDirectory "$name.md"

    if (-not (Test-Path -LiteralPath $sourceFile -PathType Leaf)) {
        throw "Missing sample: $sourceFile"
    }

    if (Test-Path -LiteralPath $targetFile) {
        Write-Output "KEEP $targetFile"
        $kept++
        continue
    }

    Copy-Item -LiteralPath $sourceFile -Destination $targetFile
    Write-Output "CREATE $targetFile"
    $created++
}

[pscustomobject]@{
    Status = 'BOOTSTRAP_OK'
    Created = $created
    Kept = $kept
    Destination = $Destination
}
