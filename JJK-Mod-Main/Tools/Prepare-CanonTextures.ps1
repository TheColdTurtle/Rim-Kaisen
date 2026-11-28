#Requires -PSEdition Desktop
param([string]$GeneratedRoot = (Join-Path (Split-Path $PSScriptRoot -Parent) 'QA\TextureAccuracy\generated'))
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
public static class CanonTexturePreparation {
    // Remove only connected background regions. Enclosed white blade highlights stay opaque.
    public static void Prepare(string source, string destination, int[] holes) {
        using (var original = new Bitmap(source))
        using (var cutout = new Bitmap(original.Width, original.Height, PixelFormat.Format32bppArgb)) {
            int w=original.Width,h=original.Height;
            using(var g=Graphics.FromImage(cutout)) g.DrawImageUnscaled(original,0,0);
            var visited=new bool[w*h]; var queue=new Queue<int>();
            for(int x=0;x<w;x++){queue.Enqueue(x);queue.Enqueue((h-1)*w+x);}
            for(int y=0;y<h;y++){queue.Enqueue(y*w);queue.Enqueue(y*w+w-1);}
            for(int i=0;i<holes.Length;i+=2) queue.Enqueue(holes[i+1]*w+holes[i]);
            while(queue.Count>0){
                int i=queue.Dequeue(); if(visited[i])continue;visited[i]=true;
                int x=i%w,y=i/w;Color c=original.GetPixel(x,y);
                if(c.R<185 || c.G<185 || c.B<185 || Math.Max(c.R,Math.Max(c.G,c.B))-Math.Min(c.R,Math.Min(c.G,c.B))>25)continue;
                cutout.SetPixel(x,y,Color.Transparent);
                if(x>0)queue.Enqueue(i-1);if(x<w-1)queue.Enqueue(i+1);
                if(y>0)queue.Enqueue(i-w);if(y<h-1)queue.Enqueue(i+w);
            }
            int l=w,t=h,r=0,b=0;
            for(int y=0;y<h;y++)for(int x=0;x<w;x++)if(cutout.GetPixel(x,y).A>0){l=Math.Min(l,x);r=Math.Max(r,x);t=Math.Min(t,y);b=Math.Max(b,y);}
            if(l>=r || t>=b)throw new Exception("Empty texture: "+source);
            using(var result=new Bitmap(256,256,PixelFormat.Format32bppArgb)){
                float scale=Math.Min(224f/(r-l+1),224f/(b-t+1));float dw=(r-l+1)*scale,dh=(b-t+1)*scale;
                using(var g=Graphics.FromImage(result)){
                    g.CompositingMode=CompositingMode.SourceCopy;
                    g.InterpolationMode=InterpolationMode.HighQualityBicubic;
                    g.PixelOffsetMode=PixelOffsetMode.HighQuality;
                    g.DrawImage(cutout,new RectangleF((256-dw)/2,(256-dh)/2,dw,dh),new RectangleF(l,t,r-l+1,b-t+1),GraphicsUnit.Pixel);
                }
                result.Save(destination,ImageFormat.Png);
            }
        }
    }
}
'@
$root = Split-Path $PSScriptRoot -Parent
$target = Join-Path $root 'Textures\Things\Item\Equipment\CursedTools'
$backup = Join-Path $root 'QA\TextureAccuracy\before'
New-Item -ItemType Directory -Force -Path $backup | Out-Null
$entries = @(
    @{Name='FesteringBlade'; File='exec-0ae753e6-b4eb-47ee-b0ac-1749ecb3f93c.png'; Holes=@()},
    @{Name='MeiMeiAxe'; File='exec-053f7b6f-b083-4808-bc55-72b14b5731ec.png'; Holes=@(1008,628)},
    @{Name='Kamutoke'; File='exec-19b8521e-4fac-434e-8d84-d206aa31ff8e.png'; Holes=@(710,540,710,660)},
    @{Name='Hiten'; File='exec-eee150d6-1259-473c-a12e-72156d11e31a.png'; Holes=@()},
    @{Name='KusakabeKatana'; File='exec-f28d1f22-1327-4335-9853-319060c18cbb.png'; Holes=@()},
    @{Name='OkkotsuKatana'; File='exec-113638e3-e6c1-4cce-a07f-0e21f9959b56.png'; Holes=@()}
)
foreach($entry in $entries) {
    $destination = Join-Path $target ($entry.Name + '.png')
    $original = Join-Path $backup ($entry.Name + '.png')
    if(-not (Test-Path -LiteralPath $original)){Copy-Item -LiteralPath $destination -Destination $original}
    [CanonTexturePreparation]::Prepare((Join-Path $GeneratedRoot $entry.File),$destination,[int[]]$entry.Holes)
    Write-Output ('Prepared ' + $entry.Name)
}
