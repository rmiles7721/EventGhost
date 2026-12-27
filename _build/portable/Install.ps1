<#
Installs a portable copy of EventGhost, or updates one.

    powershell -ExecutionPolicy Bypass -File Install.ps1 -Package EventGhost.zip

-Package     the portable copy, as a zip file or a folder
-Folder      where EventGhost goes
-Plugins     a folder with more plugins to add
-Tree        the macros a new copy starts with; an existing copy keeps its own
-Autostart   start EventGhost when the person who runs this signs in

An installed EventGhost isn't touched: no uninstaller, registry entry or shared
settings folder is involved. The settings stay in "config" inside -Folder.
Before an update everything is copied to "<Folder>-backups" and checked.
#>
param(
    [Parameter(Mandatory = $true)][string]$Package,
    [string]$Folder = "$env:SystemDrive\EventGhost",
    [string]$Plugins,
    [string]$Tree,
    [switch]$Autostart
)
$ErrorActionPreference = "Stop"
Set-StrictMode -Version 2

$Folder = [IO.Path]::GetFullPath($Folder).TrimEnd("\")
$Stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$New = "$Folder.new"
$Old = "$Folder.old"
$Config = Join-Path $Folder "config"
$IsUpdate = Test-Path -LiteralPath $Folder

if (Get-Process EventGhost -ErrorAction SilentlyContinue) {
    throw "EventGhost is running. Close it (File, Exit) and start this again."
}
if ($IsUpdate -and -not (Test-Path -LiteralPath (Join-Path $Config "config.py"))) {
    throw "$Folder exists, but isn't a portable EventGhost. Nothing was changed."
}
foreach ($Path in $New, $Old) {
    if (Test-Path -LiteralPath $Path) {
        throw "$Path is left from an earlier attempt. Look at it, then remove it."
    }
}

# Unpack and check the new copy before anything else changes.
if (Test-Path -LiteralPath $Package -PathType Container) {
    Copy-Item -LiteralPath $Package -Destination $New -Recurse
} else {
    Expand-Archive -LiteralPath $Package -DestinationPath $New
}
$Program = Join-Path $New "EventGhost.exe"
if (-not (Test-Path -LiteralPath $Program)) {
    throw "$Package holds no EventGhost.exe. See $New."
}
$Bytes = [IO.File]::ReadAllBytes($Program)
$Machine = [BitConverter]::ToUInt16($Bytes, [BitConverter]::ToInt32($Bytes, 60) + 4)
if ($Machine -eq 0x8664 -and -not [Environment]::Is64BitOperatingSystem) {
    throw "This is the 64-bit version, and this PC has 32-bit Windows. See $New."
}
if ($Plugins) {
    Get-ChildItem -LiteralPath $Plugins -Directory | ForEach-Object {
        $Target = Join-Path $New "plugins\$($_.Name)"
        if (Test-Path -LiteralPath $Target) {
            Remove-Item -LiteralPath $Target -Recurse
        }
        Copy-Item -LiteralPath $_.FullName -Destination $Target -Recurse
    }
}

if ($IsUpdate) {
    $Backup = "$Folder-backups\$Stamp"
    New-Item -ItemType Directory -Path $Backup -Force | Out-Null
    Copy-Item -Path "$Folder\*" -Destination $Backup -Recurse -Force
    $Before = @(Get-ChildItem -LiteralPath $Folder -Recurse -File -Force)
    foreach ($File in $Before) {
        $Copy = $Backup + $File.FullName.Substring($Folder.Length)
        if (
            (Get-FileHash -LiteralPath $File.FullName).Hash -ne
            (Get-FileHash -LiteralPath $Copy).Hash
        ) {
            throw "The backup of $($File.FullName) is not right. Nothing was changed."
        }
    }
    Write-Host "Backed up $($Before.Count) files to $Backup"

    # Keep the settings, and plugins that only this PC has.
    Copy-Item -LiteralPath $Config -Destination $New -Recurse -Force
    Get-ChildItem -LiteralPath (Join-Path $Folder "plugins") -Directory |
        Where-Object { -not (Test-Path -LiteralPath (Join-Path $New "plugins\$($_.Name)")) } |
        ForEach-Object {
            Write-Host "Keeping the plugin $($_.Name)"
            Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $New "plugins") -Recurse
        }
    Rename-Item -LiteralPath $Folder -NewName (Split-Path $Old -Leaf)
    try {
        Rename-Item -LiteralPath $New -NewName (Split-Path $Folder -Leaf)
    } catch {
        Rename-Item -LiteralPath $Old -NewName (Split-Path $Folder -Leaf)
        throw
    }
    Remove-Item -LiteralPath $Old -Recurse -Force
} else {
    New-Item -ItemType Directory -Path (Join-Path $New "config") -Force | Out-Null
    $Settings = "checkUpdate = False`r`n"
    if ($Tree) {
        Copy-Item -LiteralPath $Tree -Destination (Join-Path $New "config\EventGhost.egtree")
        $TreePath = (Join-Path $Config "EventGhost.egtree").Replace("\", "\\").Replace("'", "\'")
        $Settings += "autoloadFilePath = '$TreePath'`r`n"
    }
    [IO.File]::WriteAllText((Join-Path $New "config\config.py"), $Settings)
    Rename-Item -LiteralPath $New -NewName (Split-Path $Folder -Leaf)
}

if ($Autostart) {
    $Shell = New-Object -ComObject WScript.Shell
    $Link = $Shell.CreateShortcut(
        (Join-Path ([Environment]::GetFolderPath("Startup")) "EventGhost.lnk"))
    $Link.TargetPath = Join-Path $Folder "EventGhost.exe"
    $Link.Arguments = "-h -e OnInitAfterBoot"
    $Link.WorkingDirectory = $Folder
    $Link.Save()
}
Write-Host "EventGhost is ready in $Folder"
