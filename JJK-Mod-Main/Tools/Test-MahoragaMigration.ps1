param([ValidateSet('Prepare', 'Verify')][string]$Mode = 'Verify')
$ErrorActionPreference = 'Stop'
$taskSaveDir = Join-Path ([Environment]::GetFolderPath('UserProfile')) 'AppData\LocalLow\Ludeon Studios\RimWorld by Ludeon Studios\Saves'
$taskRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$taskSourceName = if ($Mode -eq 'Prepare') { 'JJK-Mahoraga-Persistence-20260915-QA' } else { 'JJK-Mahoraga-Migrated-20260915-QA' }
$taskDoc = [xml](Get-Content -LiteralPath (Join-Path $taskSaveDir ($taskSourceName + '.rws')) -Raw)
$taskPawns = @($taskDoc.SelectNodes('//thing[def="JJK_Mahoraga"]'))
if ($taskPawns.Count -ne 1) { throw "Expected exactly one disposable Mahoraga fixture, found $($taskPawns.Count)." }
$taskPawn = $taskPawns[0]
if ($Mode -eq 'Prepare') {
    foreach ($taskTag in @('phenomenonLevels', 'phenomenonPending', 'phenomenonStuns')) {
        $taskNode = $taskPawn.SelectSingleNode($taskTag)
        if ($taskNode) { [void]$taskPawn.RemoveChild($taskNode) }
    }
    $taskFragment = $taskDoc.CreateDocumentFragment()
    $taskFragment.InnerXml = '<levels><keys><li>Bullet</li><li>Cut</li></keys><values><li>3</li><li>2</li></values></levels><pending><keys><li>Bomb</li></keys><values><li>420</li></values></pending>'
    [void]$taskPawn.AppendChild($taskFragment)
    $taskOutput = [IO.Path]::GetFullPath((Join-Path $taskSaveDir 'JJK-Mahoraga-LegacyFixture-20260915-QA.rws'))
    if (-not $taskOutput.StartsWith([IO.Path]::GetFullPath($taskSaveDir).TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Fixture path escaped save folder.' }
    $taskDoc.Save($taskOutput)
    Write-Output 'Created separate old-format QA fixture; original save preserved.'
} else {
    $taskLevels = @{}
    $taskKeys = @($taskPawn.phenomenonLevels.keys.li); $taskValues = @($taskPawn.phenomenonLevels.values.li)
    for ($taskIndex = 0; $taskIndex -lt $taskKeys.Count; $taskIndex++) { $taskLevels[[string]$taskKeys[$taskIndex]] = [int]$taskValues[$taskIndex] }
    if ($taskLevels['JJK_Adapt_Ballistic'] -ne 3 -or $taskLevels['JJK_Adapt_Cutting'] -ne 2) { throw 'Legacy levels did not migrate.' }
    foreach ($taskKey in @('JJK_Adapt_Purple', 'JJK_Adapt_Shrine', 'JJK_Adapt_Red')) { if ($taskLevels.ContainsKey($taskKey)) { throw 'Migration incorrectly granted technique adaptation.' } }
    $taskPending = @{}; $taskKeys = @($taskPawn.phenomenonPending.keys.li); $taskValues = @($taskPawn.phenomenonPending.values.li)
    for ($taskIndex = 0; $taskIndex -lt $taskKeys.Count; $taskIndex++) { $taskPending[[string]$taskKeys[$taskIndex]] = [int]$taskValues[$taskIndex] }
    if ($taskPending['JJK_Adapt_Blast'] -lt 400 -or $taskPending['JJK_Adapt_Blast'] -gt 420) { throw 'Legacy pending wheel did not migrate.' }
    $taskReport = 'PASS actual old-format load: Bullet=3, Cut=2 become conventional adaptations; Bomb countdown retained; Purple/Shrine/Red remain unadapted.'
    $taskReport | Set-Content -LiteralPath (Join-Path $taskRoot 'QA/Mahoraga/migration-results.txt') -Encoding utf8
    Write-Output $taskReport
}
