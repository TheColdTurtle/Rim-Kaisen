param([string]$GameModPath = 'D:\Games\steamapps\common\RimWorld\Mods\JJK-Mod-Textured')
$ErrorActionPreference = 'Stop'
$taskSource = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$taskTarget = (Resolve-Path -LiteralPath $GameModPath).Path
$taskAbout = [xml](Get-Content -LiteralPath (Join-Path $taskTarget 'About/About.xml') -Raw)
if ($taskAbout.ModMetaData.packageId -ne 'JJKMod.RimKaisen') { throw 'Target is not Rim-Kaisen.' }
if (Get-Process RimWorldWin64 -ErrorAction SilentlyContinue) { throw 'Stop RimWorld before deployment.' }
$taskRelative = '1.6/Assemblies/JJKMod.dll'
$taskFrom = Join-Path $taskSource $taskRelative
$taskTo = [IO.Path]::GetFullPath((Join-Path $taskTarget $taskRelative))
if (-not $taskTo.StartsWith($taskTarget.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Path escaped target.' }
$taskBackup = Join-Path $taskSource ('QA/SorceryDevelopment/Followup/DeploymentBackups/' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Force -Path $taskBackup | Out-Null
Copy-Item -LiteralPath $taskTo -Destination (Join-Path $taskBackup 'JJKMod.dll')
Copy-Item -LiteralPath $taskFrom -Destination $taskTo -Force
if ((Get-FileHash -LiteralPath $taskFrom).Hash -ne (Get-FileHash -LiteralPath $taskTo).Hash) { throw 'DLL hash mismatch.' }
Write-Output "Verified $taskRelative; backup: $taskBackup"
