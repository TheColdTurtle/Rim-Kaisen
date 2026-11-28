#Requires -PSEdition Desktop
param([switch]$Staged)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.Drawing;
public static class ModelTextureOpenings {
    public static int Count(Bitmap image) {
        int w=image.Width,h=image.Height,count=0;
        bool[] visited=new bool[w*h];
        for(int y=0;y<h;y++)for(int x=0;x<w;x++) {
            int start=y*w+x;
            if(visited[start]||image.GetPixel(x,y).A>0)continue;
            var queue=new Queue<int>();queue.Enqueue(start);visited[start]=true;
            bool edge=false;int area=0;
            while(queue.Count>0) {
                int p=queue.Dequeue(),px=p%w,py=p/w;area++;
                if(px==0||py==0||px==w-1||py==h-1)edge=true;
                int[] neighbors={px>0?p-1:-1,px<w-1?p+1:-1,py>0?p-w:-1,py<h-1?p+w:-1};
                foreach(int n in neighbors)if(n>=0&&!visited[n]&&image.GetPixel(n%w,n/w).A==0){visited[n]=true;queue.Enqueue(n);}
            }
            if(!edge&&area>=2)count++;
        }
        return count;
    }
}
'@
$root=Split-Path $PSScriptRoot -Parent
$qa=Join-Path $root 'QA\ModelAccuracy20261128'
$entries=Get-Content -LiteralPath (Join-Path $qa 'manifest.json') -Raw | ConvertFrom-Json
$sheet=New-Object Drawing.Bitmap 1200,1400
$g=[Drawing.Graphics]::FromImage($sheet)
$g.Clear([Drawing.Color]::FromArgb(77,81,83))
$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$font=New-Object Drawing.Font 'Arial',12
$small=New-Object Drawing.Font 'Arial',9
$results=@()
for($i=0;$i -lt $entries.Count;$i++) {
    $entry=$entries[$i]
    $oldPath=Join-Path $qa ('before\'+$entry.Path)
    $newPath=Join-Path $root $entry.Path
    if($Staged){$newPath=Join-Path $qa ('staged\'+$entry.Path)}
    $old=[Drawing.Bitmap]::FromFile($oldPath)
    $new=[Drawing.Bitmap]::FromFile($newPath)
    if($new.Width -ne $old.Width -or $new.Height -ne $old.Height){throw ('Size changed: '+$entry.Path)}
    $transparent=0;$opaque=0;$semi=0;$l=$new.Width;$t=$new.Height;$r=0;$b=0;$edge=0
    for($py=0;$py -lt $new.Height;$py++) {for($px=0;$px -lt $new.Width;$px++) {
        $c=$new.GetPixel($px,$py)
        if($c.A -eq 0){$transparent++}elseif($c.A -eq 255){$opaque++}else{$semi++}
        if($c.A -gt 0){
            $l=[Math]::Min($l,$px);$t=[Math]::Min($t,$py);$r=[Math]::Max($r,$px);$b=[Math]::Max($b,$py)
            if($px -eq 0 -or $py -eq 0 -or $px -eq $new.Width-1 -or $py -eq $new.Height-1){$edge++}
        }
    }}
    if($transparent -lt ($new.Width*$new.Height/4) -or $opaque -lt 150 -or $edge -gt 0){throw ('Bad alpha/content/clipping: '+$entry.Path)}
    $newHash=(Get-FileHash -LiteralPath $newPath -Algorithm SHA256).Hash
    $oldHash=(Get-FileHash -LiteralPath $oldPath -Algorithm SHA256).Hash
    if($newHash -eq $oldHash){throw ('No change: '+$entry.Path)}
    $openings=[ModelTextureOpenings]::Count($new)
    if($entry.Path -like '*SlaughterDemon.png' -and $openings -ne 2){throw 'Slaughter Demon must retain both transparent blade holes.'}
    if($entry.Path -like '*Kamutoke.png' -and $openings -lt 4){throw 'Kamutoke hoop openings are not transparent.'}
    if($entry.Path -like '*InvertedSpearOfHeaven.png' -and $openings -lt 1){throw 'Inverted Spear pommel ring is not transparent.'}
    $results += [pscustomobject]@{Path=$entry.Path;Width=$new.Width;Height=$new.Height;PixelFormat=$new.PixelFormat.ToString();Transparent=$transparent;Opaque=$opaque;Antialias=$semi;Bounds=@($l,$t,$r,$b);EdgePixels=$edge;TransparentOpenings=$openings;BeforeSHA256=$oldHash;AfterSHA256=$newHash}
    $x=($i%3)*400;$y=[int][Math]::Floor($i/3.0)*280
    $g.DrawString([IO.Path]::GetFileNameWithoutExtension($entry.Path),$font,[Drawing.Brushes]::White,$x+16,$y+8)
    $g.DrawString('BEFORE',$small,[Drawing.Brushes]::LightGray,$x+28,$y+36)
    $g.DrawString('AFTER',$small,[Drawing.Brushes]::LightGray,$x+210,$y+36)
    $g.DrawImage($old,$x+16,$y+56,160,160)
    $g.DrawImage($new,$x+200,$y+56,160,160)
    $g.FillRectangle([Drawing.Brushes]::DimGray,$x+200,$y+216,64,64)
    $g.DrawImage($new,$x+200,$y+216,64,64)
    $g.DrawString('64px',$small,[Drawing.Brushes]::LightGray,$x+274,$y+236)
    $old.Dispose();$new.Dispose()
}
$sheet.Save((Join-Path $qa 'before-after.png'),[Drawing.Imaging.ImageFormat]::Png)
$g.Dispose();$sheet.Dispose();$font.Dispose();$small.Dispose()
$results | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $qa 'validation.json') -Encoding UTF8
if(-not $Staged) {
    $baseline=Import-Csv -LiteralPath (Join-Path $qa 'inventory-before.csv')
    $expected=@($entries | ForEach-Object {$_.Path})
    $modified=@()
    foreach($file in $baseline) {
        $current=Join-Path $root $file.Path
        if((Get-FileHash -LiteralPath $current -Algorithm SHA256).Hash -ne $file.SHA256){$modified+=$file.Path}
    }
    if(@($modified | Where-Object {$_ -notin $expected}).Count -gt 0 -or $modified.Count -ne $entries.Count){throw 'Unexpected texture changes.'}
    $modified | Set-Content -LiteralPath (Join-Path $qa 'changed-files.txt')
    Write-Output ('Verified '+$entries.Count+' changed textures and '+($baseline.Count-$entries.Count)+' unchanged textures.')
}
Write-Output ('PNG validation passed: '+$entries.Count+' images. Comparison: '+(Join-Path $qa 'before-after.png'))
