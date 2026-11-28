#Requires -PSEdition Desktop
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = Split-Path $PSScriptRoot -Parent
$qa = Join-Path $root 'QA\TextureStyle20261128'
New-Item -ItemType Directory -Force -Path $qa | Out-Null
function Sheet($files, $name, $columns=6, $cell=176) {
    $files = @($files)
    for($page=0; $page -lt [Math]::Ceiling($files.Count/48.0); $page++) {
        $part=@($files | Select-Object -Skip ($page*48) -First 48)
        $bmp=New-Object Drawing.Bitmap ($columns*$cell),([int][Math]::Ceiling($part.Count/[double]$columns)*($cell+38))
        $g=[Drawing.Graphics]::FromImage($bmp)
        $g.Clear([Drawing.Color]::FromArgb(77,81,83))
        $g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $font=New-Object Drawing.Font 'Arial',9
        for($i=0;$i -lt $part.Count;$i++) {
            $f=$part[$i]; $im=[Drawing.Image]::FromFile($f.FullName)
            $x=($i%$columns)*$cell; $y=[int][Math]::Floor($i/[double]$columns)*($cell+38)
            $scale=[Math]::Min(($cell-16)/[double]$im.Width,($cell-16)/[double]$im.Height)
            $w=[int]($im.Width*$scale);$h=[int]($im.Height*$scale)
            $g.DrawImage($im,[int]($x+($cell-$w)/2),[int]($y+($cell-$h)/2),$w,$h)
            $g.DrawString($f.BaseName,$font,[Drawing.Brushes]::White,(New-Object Drawing.RectangleF $x,($y+$cell),$cell,38))
            $im.Dispose()
        }
        $dest=Join-Path $qa ($name+'-'+$page+'.png')
        $bmp.Save($dest,[Drawing.Imaging.ImageFormat]::Png)
        $font.Dispose();$g.Dispose();$bmp.Dispose();Write-Output $dest
    }
}
$all=@(Get-ChildItem -LiteralPath (Join-Path $root 'Textures') -Recurse -File -Filter *.png | Sort-Object FullName)
$inventory=foreach($f in $all){$im=[Drawing.Image]::FromFile($f.FullName);[pscustomobject]@{Path=$f.FullName.Substring($root.Length+1);Width=$im.Width;Height=$im.Height;SHA256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash};$im.Dispose()}
$inventory | Export-Csv -NoTypeInformation -LiteralPath (Join-Path $qa 'inventory-before.csv')
Sheet @($all | Where-Object {$_.FullName -match 'CursedTools|Talisman|Scroll|Remnant|Resource' }) 'items'
Sheet @($all | Where-Object {$_.FullName -match '\\Pawn\\|\\Presentation\\|\\Building\\'}) 'pawns-buildings'
Sheet @($all | Where-Object {$_.FullName -match 'CursedApparel'}) 'apparel'
Sheet @($all | Where-Object {$_.FullName -match '\\UI\\'}) 'ui'
$refs='D:\Modding\Rimworld\Rimworld Textures'
$refFiles=@(Get-ChildItem -LiteralPath $refs -Recurse -File -Filter *.png)
Sheet @($refFiles | Where-Object {$_.FullName -match 'WeaponMelee' -and $_.BaseName -match '^(Knife|Longsword|Mace|Spear|HoraxianAxe)$'}) 'reference-vanilla'
Sheet @($refFiles | Where-Object {$_.FullName -match '\\Sorted\\Weapons\\' -and $_.BaseName -match 'Hammer|Hatchet|Baton|BattleAxe|Poleaxe|Knife|Sword'}) 'reference-expanded'
Sheet @($refFiles | Where-Object {$_.FullName -match '\\Naruto\\' -and $_.FullName -match 'Weapon|Kunai|Sword|Shuriken'} | Select-Object -First 24) 'reference-naruto'
Write-Output ('Reviewed '+$all.Count+' texture files.')
