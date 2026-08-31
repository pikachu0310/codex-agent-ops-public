[CmdletBinding()]
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Path,

    [string]$Workspace,

    [ValidateRange(1, 2147483647)]
    [int]$Line = 1,

    [ValidateRange(1, 2147483647)]
    [int]$Column = 1,

    [ValidateNotNullOrEmpty()]
    [string]$Distro = 'Ubuntu-24.04'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

trap {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}

function Get-VSCodeCommand {
    $command = Get-Command 'code.cmd' -ErrorAction SilentlyContinue
    if ($command) {
        return $command.Source
    }

    $fallback = Join-Path $env:LOCALAPPDATA 'Programs\Microsoft VS Code\bin\code.cmd'
    if (Test-Path -LiteralPath $fallback -PathType Leaf) {
        return $fallback
    }

    throw 'VS Code CLI was not found. Install Visual Studio Code with the Add to PATH option.'
}

function Invoke-NativeCommand {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Executable,

        [Parameter(Mandatory = $true)]
        [string[]]$Arguments,

        [Parameter(Mandatory = $true)]
        [string]$FailureMessage
    )

    & $Executable @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$FailureMessage (exit code $LASTEXITCODE)."
    }
}

function ConvertFrom-WslUncPath {
    param([Parameter(Mandatory = $true)][string]$Value)

    if ($Value -notmatch '^\\\\(?:wsl\.localhost|wsl\$)\\([^\\]+)\\(.+)$') {
        return $null
    }

    return [pscustomobject]@{
        Distro = $Matches[1]
        Path = '/' + ($Matches[2] -replace '\\', '/')
    }
}

function Get-LinuxParentPath {
    param([Parameter(Mandatory = $true)][string]$Value)

    $trimmed = $Value.TrimEnd('/')
    $lastSlash = $trimmed.LastIndexOf('/')
    if ($lastSlash -le 0) {
        return '/'
    }

    return $trimmed.Substring(0, $lastSlash)
}

$codeCommand = Get-VSCodeCommand
$wslFile = ConvertFrom-WslUncPath -Value $Path
$isLinuxPath = $Path.StartsWith('/')

if ($wslFile -or $isLinuxPath) {
    if ($wslFile) {
        $Distro = $wslFile.Distro
        $linuxPath = $wslFile.Path
    }
    else {
        $linuxPath = $Path
    }

    if ($Workspace) {
        $wslWorkspace = ConvertFrom-WslUncPath -Value $Workspace
        if ($wslWorkspace) {
            if ($wslWorkspace.Distro -ne $Distro) {
                throw "File and workspace use different WSL distributions: '$Distro' and '$($wslWorkspace.Distro)'."
            }
            $linuxWorkspace = $wslWorkspace.Path
        }
        elseif ($Workspace.StartsWith('/')) {
            $linuxWorkspace = $Workspace
        }
        else {
            throw "A WSL file requires a Linux or WSL UNC workspace path: '$Workspace'."
        }
    }
    else {
        $linuxWorkspace = Get-LinuxParentPath -Value $linuxPath
    }

    Invoke-NativeCommand -Executable 'wsl.exe' -Arguments @('-d', $Distro, '--', 'true') -FailureMessage "WSL distribution '$Distro' is unavailable"
    Invoke-NativeCommand -Executable 'wsl.exe' -Arguments @('-d', $Distro, '--', 'test', '-f', $linuxPath) -FailureMessage "WSL file does not exist: '$linuxPath'"
    Invoke-NativeCommand -Executable 'wsl.exe' -Arguments @('-d', $Distro, '--', 'test', '-d', $linuxWorkspace) -FailureMessage "WSL workspace does not exist: '$linuxWorkspace'"

    $extensions = @(& $codeCommand --list-extensions 2>$null)
    if ($extensions -notcontains 'ms-vscode-remote.remote-wsl') {
        throw "The official Remote - WSL extension is required before opening WSL files. Install 'ms-vscode-remote.remote-wsl'."
    }

    $goto = "${linuxPath}:${Line}:${Column}"
    Invoke-NativeCommand -Executable 'wsl.exe' -Arguments @('-d', $Distro, '--', 'code', '--reuse-window', $linuxWorkspace, '--goto', $goto) -FailureMessage "VS Code could not open WSL file '$linuxPath'"

    [pscustomobject]@{
        Status = 'OPEN_VSCODE_OK'
        Environment = "wsl:$Distro"
        Path = $linuxPath
        Workspace = $linuxWorkspace
        Line = $Line
        Column = $Column
    }
    exit 0
}

$pathExists = Test-Path -LiteralPath $Path -PathType Leaf
if (-not $pathExists) {
    throw "Windows file does not exist: '$Path'."
}
$resolvedPath = (Resolve-Path -LiteralPath $Path -ErrorAction Stop).ProviderPath

if ($Workspace) {
    if (-not (Test-Path -LiteralPath $Workspace -PathType Container)) {
        throw "Windows workspace does not exist: '$Workspace'."
    }
    $resolvedWorkspace = (Resolve-Path -LiteralPath $Workspace -ErrorAction Stop).ProviderPath
}
else {
    $resolvedWorkspace = Split-Path -Parent $resolvedPath
}

$goto = "${resolvedPath}:${Line}:${Column}"
Invoke-NativeCommand -Executable $codeCommand -Arguments @('--reuse-window', $resolvedWorkspace, '--goto', $goto) -FailureMessage "VS Code could not open Windows file '$resolvedPath'"

[pscustomobject]@{
    Status = 'OPEN_VSCODE_OK'
    Environment = 'windows'
    Path = $resolvedPath
    Workspace = $resolvedWorkspace
    Line = $Line
    Column = $Column
}
