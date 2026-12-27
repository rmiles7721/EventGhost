# Installs the portable copy, updates it, and checks what must survive.
param([string]$Portable, [string]$Work)
$ErrorActionPreference = "Stop"
$Install = Join-Path $PSScriptRoot "..\portable\Install.ps1"
$Folder = Join-Path $Work "Event Ghost"
$Mine = Join-Path $Work "my plugins"
New-Item (Join-Path $Mine "OnlyHere") -ItemType Directory -Force | Out-Null
Set-Content (Join-Path $Mine "OnlyHere\__init__.py") "# mine"

function Check($What, $Passed) {
    if (-not $Passed) { throw "FAIL $What" }
    Write-Host "PASS $What"
}
function Fails($Block) {
    try { & $Block; $false } catch { Write-Host "  refused: $_"; $true }
}

& $Install -Package $Portable -Folder $Folder -Plugins $Mine -Tree (Join-Path $PSScriptRoot "smoke.egtree")
$Tree = Join-Path $Folder "config\EventGhost.egtree"
Check "new copy" ((Test-Path "$Folder\EventGhost.exe") -and (Test-Path $Tree))
Check "added plugin" (Test-Path "$Folder\plugins\OnlyHere\__init__.py")

Add-Content $Tree "<!-- changed here -->"
Set-Content "$Folder\old file.txt" "old"
& $Install -Package $Portable -Folder $Folder
Check "macros kept" ((Get-Content $Tree -Raw) -match "changed here")
Check "own plugin kept" (Test-Path "$Folder\plugins\OnlyHere\__init__.py")
Check "old program files gone" (-not (Test-Path "$Folder\old file.txt"))
$Backup = @(Get-ChildItem "$Folder-backups")
Check "backup" ($Backup.Count -eq 1 -and (Test-Path "$($Backup[0].FullName)\old file.txt"))
Check "nothing left over" (-not (Test-Path "$Folder.new") -and -not (Test-Path "$Folder.old"))

$Other = Join-Path $Work "something else"
New-Item $Other -ItemType Directory | Out-Null
Check "a folder of something else is refused" (Fails { & $Install -Package $Portable -Folder $Other })
Check "it was not touched" (@(Get-ChildItem $Other).Count -eq 0)

# The updated copy must really start with the settings it was given.
Set-Content $Tree (Get-Content (Join-Path $PSScriptRoot "smoke.egtree") -Raw)
$env:EG_SMOKE_OUT = Join-Path $Work "installed-events.jsonl"
$env:EG_SMOKE_HOOK = Join-Path $PSScriptRoot "smoke_hook.py"
$Running = Start-Process "$Folder\EventGhost.exe" -PassThru
Start-Sleep 25
Check "the installed copy runs its own macros" (
    -not $Running.HasExited -and (Test-Path $env:EG_SMOKE_OUT))
Check "an update is refused while it runs" (Fails { & $Install -Package $Portable -Folder $Folder })
Stop-Process -Id $Running.Id -Force
