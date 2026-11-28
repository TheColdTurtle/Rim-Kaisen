#Requires -PSEdition Desktop
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$root=Split-Path $PSScriptRoot -Parent
$qa=Join-Path $root 'QA\ModelAccuracy20261128'
$models=Get-Content -LiteralPath (Join-Path $qa 'model-index-v51.json') -Raw | ConvertFrom-Json
$cache=@{}
$font=New-Object Drawing.Font 'Arial',11
$pen=New-Object Drawing.Pen ([Drawing.Color]::FromArgb(130,25,25,25)),0.6
$index=0
foreach($model in $models) {
    if($model.faces.Count -eq 0){continue}
    if($index%4 -eq 0){
        $sheet=New-Object Drawing.Bitmap 900,1440
        $g=[Drawing.Graphics]::FromImage($sheet)
        $g.Clear([Drawing.Color]::FromArgb(77,81,83));$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
    }
    $row=$index%4
    for($view=0;$view -lt 3;$view++) {
        $polys=@()
        foreach($face in $model.faces) {
            $key=$face.texture+'|'+($face.uv -join ',')
            if(-not $cache.ContainsKey($key)) {
                if(-not $cache.ContainsKey($face.texture)){$cache[$face.texture]=[Drawing.Bitmap]::FromFile($face.texture)}
                $tex=$cache[$face.texture];$rr=0;$gg=0;$bb=0;$aa=0;$count=0
                for($sy=0;$sy -lt 4;$sy++){for($sx=0;$sx -lt 4;$sx++){
                    $u=($face.uv[0]+($face.uv[2]-$face.uv[0])*($sx+0.5)/4)*$tex.Width/16
                    $v=($face.uv[1]+($face.uv[3]-$face.uv[1])*($sy+0.5)/4)*$tex.Height/16
                    $c=$tex.GetPixel([Math]::Max(0,[Math]::Min($tex.Width-1,[int]$u)),[Math]::Max(0,[Math]::Min($tex.Height-1,[int]$v)))
                    if($c.A -gt 40){$rr+=$c.R;$gg+=$c.G;$bb+=$c.B;$aa+=$c.A;$count++}
                }}
                if($count){$cache[$key]=[Drawing.Color]::FromArgb(255,[int]($rr/$count),[int]($gg/$count),[int]($bb/$count))}else{$cache[$key]=[Drawing.Color]::Transparent}
            }
            $color=$cache[$key];if($color.A -eq 0){continue}
            $pts=@();$depth=0
            foreach($p in $face.points) {
                if($view -eq 0){$pts+=,@([double]$p[2],-[double]$p[1]);$depth+=$p[0]}
                elseif($view -eq 1){$pts+=,@([double]$p[0],-[double]$p[1]);$depth+=$p[2]}
                else{$pts+=,@([double]$p[0],-[double]$p[2]);$depth+=$p[1]}
            }
            $polys+=@{Points=$pts;Depth=$depth/4;Color=$color}
        }
        $all=@($polys | ForEach-Object {$_.Points | ForEach-Object {,$_}})
        $minX=($all | ForEach-Object {$_[0]} | Measure-Object -Minimum).Minimum
        $maxX=($all | ForEach-Object {$_[0]} | Measure-Object -Maximum).Maximum
        $minY=($all | ForEach-Object {$_[1]} | Measure-Object -Minimum).Minimum
        $maxY=($all | ForEach-Object {$_[1]} | Measure-Object -Maximum).Maximum
        $scale=[Math]::Min(260/[Math]::Max(0.001,$maxX-$minX),300/[Math]::Max(0.001,$maxY-$minY))
        $ox=$view*300+150-($minX+$maxX)/2*$scale;$oy=$row*360+190-($minY+$maxY)/2*$scale
        foreach($poly in ($polys | Sort-Object Depth)) {
            $points=[Drawing.PointF[]]@($poly.Points | ForEach-Object {New-Object Drawing.PointF ([single]($ox+$_[0]*$scale)),([single]($oy+$_[1]*$scale))})
            $brush=New-Object Drawing.SolidBrush $poly.Color
            $g.FillPolygon($brush,$points);$g.DrawPolygon($pen,$points);$brush.Dispose()
        }
        $g.DrawString(($model.name+' '+@('from X','from Z','from Y')[$view]),$font,[Drawing.Brushes]::White,($view*300+8),($row*360+8))
    }
    $index++
    if($index%4 -eq 0){
        $dest=Join-Path $qa ('model-views-'+([int]($index/4)-1)+'.png')
        $sheet.Save($dest,[Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$sheet.Dispose();Write-Output $dest
    }
}
if($index%4 -ne 0){$dest=Join-Path $qa ('model-views-'+[int][Math]::Floor($index/4)+'.png');$sheet.Save($dest,[Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$sheet.Dispose();Write-Output $dest}
foreach($value in $cache.Values){if($value -is [Drawing.Bitmap]){$value.Dispose()}}
$font.Dispose();$pen.Dispose()
