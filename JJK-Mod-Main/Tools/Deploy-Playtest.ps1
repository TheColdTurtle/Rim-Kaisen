param([string]$GameModPath = 'D:\Games\steamapps\common\RimWorld\Mods\JJK-Mod-Textured')
$ErrorActionPreference = 'Stop'
$taskSource = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$taskTarget = (Resolve-Path -LiteralPath $GameModPath).Path
$taskAbout = [xml](Get-Content -LiteralPath (Join-Path $taskTarget 'About\About.xml') -Raw)
if ($taskAbout.ModMetaData.packageId -ne 'JJKMod.RimKaisen') { throw 'Target is not Rim-Kaisen.' }
if (Get-Process RimWorldWin64 -ErrorAction SilentlyContinue) { throw 'Stop RimWorld before deploying its assembly.' }
$taskFiles = @('1.6\Assemblies\JJKMod.dll', 'About\About.xml', '1.6\Defs\Misc\JujutsuIdeology.xml', '1.6\Defs\AbilityDefs\Abilities_AntiDomain.xml',
    '1.6\Defs\StatDefs\Stats_CursedEnergy.xml', '1.6\Defs\ThingDefs\Apparel_Cursed.xml',
    '1.6\Defs\AbilityDefs\Abilities_RCT_Exorcism.xml', '1.6\Defs\ThingDefs\Resources.xml',
    '1.6\Defs\HediffDefs\Hediffs_CursedSpeech.xml', 'Languages\English\Keyed\JJK_Keys.xml',
    '1.6\Defs\HediffDefs\Hediffs_RCTAwakening.xml', '1.6\Defs\BindingVowDefs\BindingVows_Overtime.xml',
    '1.6\Defs\RecipeDefs\Recipes_Scrolls.xml', '1.6\Defs\ResearchProjectDefs\Research_DarkStudy.xml',
    '1.6\Defs\TraitDefs\Traits.xml', '1.6\Defs\Misc\JujutsuExpansion.xml',
    'Languages\English\Keyed\JJK_Expansion.xml', '1.6\Defs\HediffDefs\Hediffs_Techniques.xml',
    '1.6\Defs\ThingDefs\Races_DisasterCurses.xml', '1.6\Defs\AbilityDefs\Abilities_CT_Wave2.xml',
    '1.6\Defs\ThingDefs\Items_Talismans.xml', '1.6\Defs\Misc\CursedCorpses.xml',
    '1.6\Defs\AbilityDefs\Abilities_Base.xml', 'Languages\English\Keyed\JJK_Puppets.xml',
    '1.6\Defs\Misc\CursedCorpsesAdvanced.xml', '1.6\Defs\FactionDefs\Factions.xml',
    '1.6\Defs\Misc\ExorcismExpeditions.xml', 'Languages\English\Keyed\JJK_Expeditions.xml',
    '1.6\Defs\Misc\CullingGame.xml', 'Languages\English\Keyed\JJK_Culling.xml',
    '1.6\Defs\Misc\IndependentCompanions.xml', 'Languages\English\Keyed\JJK_Companions.xml',
    '1.6\Defs\SoundDefs\CombatSounds.xml', 'Languages\English\Keyed\JJK_Presentation.xml',
    '1.6\Defs\Misc\SorcererProgression.xml', '1.6\Defs\Misc\CurseEncounters.xml',
    'Languages\English\Keyed\JJK_ProgressionEncounters.xml', '1.6\Defs\Misc\TechniqueExpansion.xml', '1.6\Defs\Misc\TechniqueExpansionSupport.xml', '1.6\Defs\GeneDefs\CopyLoanGenes.xml', 'Languages\English\Keyed\JJK_TechniqueExpansion.xml')
# Explicit canon corrections requested for the existing cursed-tool artwork.
$taskFiles += '1.6\Defs\Misc\MahoragaAdaptation.xml', 'Languages\English\Keyed\JJK_Mahoraga.xml', '1.6\Defs\ThingDefs\Races_Shikigami.xml', '1.6\Defs\AbilityDefs\Abilities_CT_Advanced.xml'
$taskFiles += '1.6\Defs\Misc\ColonyLife.xml', 'Languages\English\Keyed\JJK_ColonyLife.xml'
$taskFiles += '1.6\Defs\Misc\SorceryDevelopment.xml', 'Languages\English\Keyed\JJK_SorceryDevelopment.xml'
$taskFiles += '1.6\Defs\Misc\CampaignPresentation.xml', 'Languages\English\Keyed\JJK_CampaignPresentation.xml'
$taskFiles += '1.6\Defs\ThingDefs\Races_CursedSpirits.xml'
$taskFiles += 'Languages\English\Keyed\JJK_Settings.xml'
$taskFiles += '1.6\Defs\AbilityDefs\Abilities_CT_Basic.xml', '1.6\Defs\AbilityDefs\Abilities_CT_Moves2.xml', '1.6\Defs\Misc\LegacyTechniques.xml'
foreach ($taskCanonTool in @('FesteringBlade', 'MeiMeiAxe', 'Kamutoke', 'Hiten', 'KusakabeKatana', 'OkkotsuKatana',
    'DragonBone', 'SlaughterDemon', 'InvertedSpearOfHeaven', 'SplitSoulKatana', 'NobaraHammer', 'PlayfulCloud',
    'BlackSword', 'NanamiBluntSword', 'NyoiStaff')) {
    $taskFiles += 'Textures\Things\Item\Equipment\CursedTools\' + $taskCanonTool + '.png'
}
$taskFiles += 'Textures\UI\Icons\CursedTechniques\ExecutionersSword.png'
# Reviewed RimWorld-perspective shikigami, including every direction of each set.
foreach ($taskStyleAnimal in @('DivineDog', 'Rabbit', 'Toad')) {
    foreach ($taskStyleDirection in @('east', 'north', 'south')) {
        $taskFiles += 'Textures\Things\Pawn\Shikigami\' + $taskStyleAnimal + '\' + $taskStyleAnimal + '_' + $taskStyleDirection + '.png'
    }
}
# Only these newly owned asset folders; never overwrite the installed artwork wholesale.
foreach ($taskAssetFolder in @('Sounds\JJK\Combat', 'Textures\JJK\Presentation')) {
    foreach ($taskAsset in Get-ChildItem -LiteralPath (Join-Path $taskSource $taskAssetFolder) -File) {
        $taskFiles += Join-Path $taskAssetFolder $taskAsset.Name
    }
}
$taskBackup = Join-Path $taskSource ('QA\DeploymentBackups\' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
# Assets now live in version-independent root folders (loaded via LoadFolders '/').
# Migrate an older install's 1.6\Textures and 1.6\Sounds so assets are not loaded twice.
foreach ($taskLegacy in @('Textures', 'Sounds')) {
    $taskOldRoot = Join-Path $taskTarget ('1.6\' + $taskLegacy)
    if (-not (Test-Path -LiteralPath $taskOldRoot)) { continue }
    $taskNewRoot = Join-Path $taskTarget $taskLegacy
    New-Item -ItemType Directory -Force -Path (Join-Path $taskBackup '1.6') | Out-Null
    Copy-Item -LiteralPath $taskOldRoot -Destination (Join-Path $taskBackup '1.6') -Recurse -Force
    foreach ($taskAsset in Get-ChildItem -LiteralPath $taskOldRoot -File -Recurse) {
        $taskTo = Join-Path $taskNewRoot $taskAsset.FullName.Substring($taskOldRoot.Length).TrimStart('\')
        if (Test-Path -LiteralPath $taskTo) { continue }
        New-Item -ItemType Directory -Force -Path (Split-Path $taskTo) | Out-Null
        Move-Item -LiteralPath $taskAsset.FullName -Destination $taskTo
    }
    Remove-Item -LiteralPath $taskOldRoot -Recurse -Force
    Write-Output "Migrated 1.6\$taskLegacy to $taskLegacy (backup in $taskBackup)"
}
foreach ($taskRelative in $taskFiles) {
    $taskFrom = Join-Path $taskSource $taskRelative
    $taskTo = [IO.Path]::GetFullPath((Join-Path $taskTarget $taskRelative))
    if (-not $taskTo.StartsWith($taskTarget.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Path escaped target.' }
    if (-not (Test-Path -LiteralPath $taskFrom)) { throw "Missing source: $taskFrom" }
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
Write-Output "Backup: $taskBackup"

