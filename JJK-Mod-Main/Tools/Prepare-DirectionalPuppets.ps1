param([Parameter(Mandatory = $true)][string]$SourceFolder)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.Drawing;
using System.Collections.Generic;
public static class PuppetAlphaPreparation {
    public static Bitmap Recover(Bitmap source) {
        var b = new Bitmap(source.Width, source.Height, System.Drawing.Imaging.PixelFormat.Format32bppArgb);
        using (var g = Graphics.FromImage(b)) g.DrawImageUnscaled(source, 0, 0);
        int w=b.Width,h=b.Height; var seen=new bool[w*h]; var q=new Queue<int>();
        for(int x=0;x<w;x++){q.Enqueue(x);q.Enqueue((h-1)*w+x);}
        for(int y=0;y<h;y++){q.Enqueue(y*w);q.Enqueue(y*w+w-1);}
        while(q.Count>0){int i=q.Dequeue();if(seen[i])continue;seen[i]=true;int x=i%w,y=i/w;var c=b.GetPixel(x,y);
            // Only the connected neutral checkerboard; enclosed joint highlights remain intact.
            if(Math.Max(c.R,Math.Max(c.G,c.B))-Math.Min(c.R,Math.Min(c.G,c.B))>18 || c.R<95)continue;
            b.SetPixel(x,y,Color.Transparent);
            if(x>0)q.Enqueue(i-1);if(x<w-1)q.Enqueue(i+1);if(y>0)q.Enqueue(i-w);if(y<h-1)q.Enqueue(i+w);
        }
        return b;
    }
}
'@
$taskRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$taskSheets = @{Mechamaru='exec-b838e516-cd00-4959-af5e-467ed6fa12d3.png'; Absolute='exec-545163fc-5a6b-4895-a731-aea6072d11a6.png'; Communication='exec-3cedffc1-221e-45a0-9423-1d9ab150fefd.png'}
$taskEvidence = Join-Path $taskRoot 'QA\CampaignPresentation\Art'
New-Item -ItemType Directory -Path $taskEvidence -Force | Out-Null
foreach ($taskName in $taskSheets.Keys) {
    $taskSource = Join-Path $SourceFolder $taskSheets[$taskName]
    Copy-Item -LiteralPath $taskSource -Destination (Join-Path $taskEvidence ($taskName + '-sheet.png')) -Force
    $taskBitmap = [Drawing.Bitmap]::FromFile($taskSource)
    Write-Output "$taskName sheet $($taskBitmap.Width)x$($taskBitmap.Height), corner alpha $($taskBitmap.GetPixel(0,0).A)"
    if ($taskBitmap.GetPixel(0,0).A -gt 0) {
        $taskPrepared = [PuppetAlphaPreparation]::Recover($taskBitmap)
        $taskBitmap.Dispose(); $taskBitmap = $taskPrepared
    }
    $taskDirections = @('south','east','north')
    for ($taskI=0; $taskI -lt 3; $taskI++) {
        $taskSize = [int][Math]::Floor($taskBitmap.Width/3)
        $taskOut = New-Object Drawing.Bitmap(256,256,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
        $taskGraphics = [Drawing.Graphics]::FromImage($taskOut)
        $taskGraphics.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $taskGraphics.DrawImage($taskBitmap,(New-Object Drawing.Rectangle(0,0,256,256)),(New-Object Drawing.Rectangle(($taskI*$taskSize),0,$taskSize,$taskBitmap.Height)),[Drawing.GraphicsUnit]::Pixel)
        $taskGraphics.Dispose()
        $taskOut.Save((Join-Path $taskRoot ('Textures\JJK\Presentation\' + $taskName + '_' + $taskDirections[$taskI] + '.png')),[Drawing.Imaging.ImageFormat]::Png)
        $taskOut.Dispose()
    }
    $taskBitmap.Dispose()
}
