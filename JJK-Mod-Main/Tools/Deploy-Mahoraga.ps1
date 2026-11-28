param([string]$GameModPath = 'D:\Games\steamapps\common\RimWorld\Mods\JJK-Mod-Textured')
$ErrorActionPreference = 'Stop'
$taskSource = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$taskTarget = (Resolve-Path -LiteralPath $GameModPath).Path
$taskAbout = [xml](Get-Content -LiteralPath (Join-Path $taskTarget 'About/About.xml') -Raw)
if ($taskAbout.ModMetaData.packageId -ne 'JJKMod.RimKaisen') { throw 'Target is not Rim-Kaisen.' }
if (Get-Process RimWorldWin64 -ErrorAction SilentlyContinue) { throw 'Stop RimWorld before deployment.' }
$taskFiles = @('1.6/Assemblies/JJKMod.dll', '1.6/Defs/Misc/MahoragaAdaptation.xml', '1.6/Defs/ThingDefs/Races_Shikigami.xml', '1.6/Defs/AbilityDefs/Abilities_CT_Advanced.xml', 'Languages/English/Keyed/JJK_Mahoraga.xml', 'Languages/English/Keyed/JJK_Keys.xml')
$taskBackup = Join-Path $taskSource ('QA/Mahoraga/DeploymentBackups/' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
foreach ($taskRelative in $taskFiles) {
    $taskFrom = Join-Path $taskSource $taskRelative
    $taskTo = [IO.Path]::GetFullPath((Join-Path $taskTarget $taskRelative))
    if (-not $taskTo.StartsWith($taskTarget.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Path escaped target.' }
    if (Test-Path -LiteralPath $taskTo) {
        $taskOld = Join-Path $taskBackup $taskRelative
        New-Item -ItemType Directory -Force -Path (Split-Path $taskOld) | Out-Null
        Copy-Item -LiteralPath $taskTo -Destination $taskOld
    }
    New-Item -ItemType Directory -Force -Path (Split-Path $taskTo) | Out-Null
    Copy-Item -LiteralPath $taskFrom -Destination $taskTo -Force
    if ((Get-FileHash -LiteralPath $taskFrom).Hash -ne (Get-FileHash -LiteralPath $taskTo).Hash) { throw "Hash mismatch: $taskRelative" }
    Write-Output "Verified $taskRelative"
}
