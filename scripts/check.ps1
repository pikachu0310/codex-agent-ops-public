[CmdletBinding()]
param(
    [switch]$History,
    [ValidateNotNullOrEmpty()]
    [string]$Distro = 'Ubuntu-24.04'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function ConvertFrom-WslUncPath {
    param([Parameter(Mandatory = $true)][string]$Value)

    if ($Value -notmatch '^\\\\(?:wsl\.localhost|wsl\$)\\([^\\]+)\\(.+)$') {
        return $null
    }

    [pscustomobject]@{
        Distro = $Matches[1]
        Path = '/' + ($Matches[2] -replace '\\', '/')
    }
}

$repositoryRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$wslRoot = ConvertFrom-WslUncPath -Value $repositoryRoot
$historyArgument = if ($History) { @('--history') } else { @() }

if ($wslRoot) {
    & wsl.exe -d $wslRoot.Distro -- python3 "$($wslRoot.Path)/scripts/check_public.py" @historyArgument
    exit $LASTEXITCODE
}

$python = Get-Command python3 -ErrorAction SilentlyContinue
if (-not $python) {
    $python = Get-Command python -ErrorAction SilentlyContinue
}
if (-not $python) {
    throw 'Python 3 was not found.'
}

& $python.Source (Join-Path $repositoryRoot 'scripts/check_public.py') @historyArgument
exit $LASTEXITCODE
