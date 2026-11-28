#Requires -PSEdition Desktop
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName PresentationCore
$root=Split-Path $PSScriptRoot -Parent
$qa=Join-Path $root 'QA\ModelAccuracy20261128'
$refs=Join-Path $qa 'references'
New-Item -ItemType Directory -Force -Path $refs | Out-Null
function Board($files,$name,$cols=3,$cell=360) {
    $files=@($files)
    $bmp=New-Object Drawing.Bitmap ($cols*$cell),([int][Math]::Ceiling($files.Count/[double]$cols)*($cell+40))
    $g=[Drawing.Graphics]::FromImage($bmp);$g.Clear([Drawing.Color]::FromArgb(77,81,83))
    $g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $font=New-Object Drawing.Font 'Arial',11
    for($i=0;$i -lt $files.Count;$i++) {
        $im=[Drawing.Image]::FromFile($files[$i].FullName)
        $x=($i%$cols)*$cell;$y=[int][Math]::Floor($i/[double]$cols)*($cell+40)
        $s=[Math]::Min(($cell-24)/[double]$im.Width,($cell-24)/[double]$im.Height)
        $w=[int]($im.Width*$s);$h=[int]($im.Height*$s)
        $g.DrawImage($im,[int]($x+($cell-$w)/2),[int]($y+($cell-$h)/2),$w,$h)
        $label=$files[$i].BaseName
        $g.DrawString($label,$font,[Drawing.Brushes]::White,(New-Object Drawing.RectangleF $x,($y+$cell),$cell,40))
        $im.Dispose()
    }
    $bmp.Save((Join-Path $qa ($name+'.png')),[Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose();$bmp.Dispose();$font.Dispose()
}
$photos='D:\Modding\Rimworld\Art\JJK Cursed tools'
foreach($f in Get-ChildItem -LiteralPath $photos -File) {
    $stream=[IO.File]::OpenRead($f.FullName)
    try {
        $decoder=[Windows.Media.Imaging.BitmapDecoder]::Create($stream,[Windows.Media.Imaging.BitmapCreateOptions]::PreservePixelFormat,[Windows.Media.Imaging.BitmapCacheOption]::OnLoad)
        $encoder=New-Object Windows.Media.Imaging.PngBitmapEncoder
        $encoder.Frames.Add($decoder.Frames[0])
        $out=[IO.File]::Create((Join-Path $refs ($f.BaseName+'.png')))
        try{$encoder.Save($out)}finally{$out.Dispose()}
    }finally{$stream.Dispose()}
}
$groups=@(
    @('jujutsu-kaisen-maki-zenin-dragon-bone-sword-for-cosplay-1','Slaughter Demon','Inverted Spear of Heaven','MeiMeiAxe','Kumatoke',"Nobara's hammer"),
    @('Jet Black Sword','FESTERING-LIFE-SWORD-JUJUTSU-KAISEN-jjk-anime-3D-MODEL-stl-COSPLAY','Blunt Sword','Split Soul Katana','playful-cloud','Fushigoro 2nd Sword'),
    @('Higurama Gavel','Jujutsu-Kaisen-hiromi-Higuruma-Executioner-Sword-light-3d-model-stl-print-jjk','Jujutsu-Kaisen-jjk---Nobara-Kugisaki-Straw-Doll-Cosplay-STL-prop-3d-model','jujutsu-kaisen-naoya-zenin-tanto-knife-dagger-for-cosplay-1','Naginata')
)
for($j=0;$j -lt $groups.Count;$j++){Board @($groups[$j] | ForEach-Object {Get-Item -LiteralPath (Join-Path $refs ($_+'.png'))}) ('photo-reference-'+$j)}
Board @(Get-ChildItem -LiteralPath (Join-Path $root 'Textures\Things\Item\Equipment\CursedTools') -Filter *.png -File | Sort-Object Name) 'current-tools' 5 220
$all=@(Get-ChildItem -LiteralPath (Join-Path $root 'Textures') -Recurse -File -Filter *.png | Sort-Object FullName)
$dest=Join-Path $qa 'inventory-before.csv'
if(-not(Test-Path -LiteralPath $dest)) {
    $inventory=foreach($f in $all){$im=[Drawing.Image]::FromFile($f.FullName);[pscustomobject]@{Path=$f.FullName.Substring($root.Length+1);Width=$im.Width;Height=$im.Height;SHA256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash};$im.Dispose()}
    $inventory | Export-Csv -NoTypeInformation -LiteralPath $dest
}
Write-Output 'Built current-tool and all 17 photo-reference boards; preserved initial texture inventory.'
