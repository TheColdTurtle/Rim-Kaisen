#Requires -PSEdition Desktop
param([switch]$Apply)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = Split-Path $PSScriptRoot -Parent
$qa = Join-Path $root 'QA\ShikigamiAppearance'
$extractor = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'Prepare-ModelAccurateTextures.ps1'))
$source = [regex]::Match($extractor, "(?s)@'\r?\n(.*?)\r?\n'@").Groups[1].Value
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition $source
$atlasA = [Drawing.Bitmap]::new((Join-Path $qa 'atlas-a.png'))
$atlasB = [Drawing.Bitmap]::new((Join-Path $qa 'atlas-b.png'))
$specs = @(
    @{ Atlas=$atlasA; Top=0; Bottom=370; Folder='Kaichi'; Name='Kaichi'; Fit='Kaichi' }
    @{ Atlas=$atlasA; Top=370; Bottom=700; Folder='Nue'; Name='NueFlying'; Fit='Nue' }
    @{ Atlas=$atlasA; Top=700; Bottom=1100; Folder='Fish'; Name='Eel'; Fit='Fish' }
    @{ Atlas=$atlasA; Top=1100; Bottom=1448; Folder='Fish'; Name='Manta'; Fit='Fish' }
    @{ Atlas=$atlasB; Top=375; Bottom=770; Folder='RoundDeer'; Name='RoundDeer'; Fit='RoundDeer' }
    @{ Atlas=$atlasB; Top=770; Bottom=1247; Folder='Mahoraga'; Name='Mahoraga'; Fit='Mahoraga' }
)
$files = [ordered]@{}
$directions = @('east','north','south')
function Stage($cell,$relative,$fit) {
    $original = Join-Path $root $relative
    $backup = Join-Path $qa ('before\' + $relative)
    $staged = Join-Path $qa ('staged\' + $relative)
    New-Item -ItemType Directory -Force (Split-Path $backup),(Split-Path $staged) | Out-Null
    if((Test-Path -LiteralPath $original) -and !(Test-Path -LiteralPath $backup) -and $relative -eq $fit){
        Copy-Item -LiteralPath $original -Destination $backup
    }
    $fitPath = Join-Path $qa ('before\' + $fit)
    if(!(Test-Path -LiteralPath $fitPath)){ $fitPath = Join-Path $root $fit }
    $cellFile = Join-Path $qa 'working-cell.png'
    $cell.Save($cellFile,[Drawing.Imaging.ImageFormat]::Png)
    [ModelAccurateTexture]::Extract($cellFile,1,1,0,$fitPath,$staged)
    $result = [Drawing.Bitmap]::new($staged)
    $bounds = [ModelAccurateTexture]::Bounds($result)
    if($bounds.Left -lt 1 -or $bounds.Top -lt 1 -or $bounds.Right -ge $result.Width -or $bounds.Bottom -ge $result.Height){
        throw "Sprite clipped: $relative"
    }
    $result.Dispose()
    $files[$relative] = $staged
}
foreach($spec in $specs){
    for($i=0;$i -lt 3;$i++){
        $atlas = $spec.Atlas
        $x = [int][Math]::Round($i*$atlas.Width/3)
        $right = [int][Math]::Round(($i+1)*$atlas.Width/3)
        $rect = [Drawing.Rectangle]::new($x,$spec.Top,$right-$x,$spec.Bottom-$spec.Top)
        $cell = $atlas.Clone($rect,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
        try{
            $prefix = "Textures\Things\Pawn\Shikigami\$($spec.Folder)"
            $fit = "$prefix\$($spec.Fit)_$($directions[$i]).png"
            Stage $cell "$prefix\$($spec.Name)_$($directions[$i]).png" $fit
            $iconNames = @{ Kaichi='Kaichi'; NueFlying='Nue'; RoundDeer='RoundDeer'; Mahoraga='Mahoraga' }
            if($iconNames.ContainsKey($spec.Name) -and (($spec.Name -eq 'Kaichi' -and $i -eq 0) -or ($spec.Name -ne 'Kaichi' -and $i -eq 2))){
                $icon = "Textures\UI\Icons\CursedTechniques\$($iconNames[$spec.Name]).png"
                Stage $cell $icon $icon
            }
        }finally{ $cell.Dispose() }
    }
}
$atlasA.Dispose()
$atlasB.Dispose()
$iconAtlasPath = Join-Path $qa 'atlas-icons.png'
$iconNames = @('CommandCrows','BirdStrike','DeathSwarm')
$iconAtlas = [Drawing.Bitmap]::new($iconAtlasPath)
$iconCuts = @(0,770,1440,$iconAtlas.Width)
try {
    for($i=0;$i -lt $iconNames.Count;$i++){
        $x = $iconCuts[$i]
        $right = $iconCuts[$i+1]
        $rect = [Drawing.Rectangle]::new($x,0,$right-$x,$iconAtlas.Height)
        $cell = $iconAtlas.Clone($rect,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
        try {
            $icon = "Textures\UI\Icons\CursedTechniques\$($iconNames[$i]).png"
            Stage $cell $icon $icon
        } finally { $cell.Dispose() }
    }
} finally { $iconAtlas.Dispose() }
if($Apply){
    foreach($relative in $files.Keys){ Copy-Item -LiteralPath $files[$relative] -Destination (Join-Path $root $relative) -Force }
    foreach($direction in $directions){
        $relative = "Textures\Things\Pawn\Shikigami\Crow\Crow_$direction.png"
        $old = Join-Path $root $relative
        if(!(Test-Path -LiteralPath $old)){ continue }
        $backup = Join-Path $qa ('before\'+$relative)
        New-Item -ItemType Directory -Force (Split-Path $backup) | Out-Null
        if(!(Test-Path -LiteralPath $backup)){ Copy-Item -LiteralPath $old -Destination $backup }
        Remove-Item -LiteralPath $old
    }
}
Write-Output "Verified $($files.Count) shikigami textures. Applied: $Apply"
