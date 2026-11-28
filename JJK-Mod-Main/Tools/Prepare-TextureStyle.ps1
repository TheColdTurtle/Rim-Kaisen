#Requires -PSEdition Desktop
param([switch]$StageOnly)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
public static class JjkStyleTexture {
    public static Rectangle Bounds(Bitmap bmp, int alpha) {
        int l=bmp.Width,t=bmp.Height,r=-1,b=-1;
        for(int y=0;y<bmp.Height;y++)for(int x=0;x<bmp.Width;x++)
            if(bmp.GetPixel(x,y).A>=alpha){l=Math.Min(l,x);t=Math.Min(t,y);r=Math.Max(r,x);b=Math.Max(b,y);}
        if(r<l||b<t)throw new Exception("Empty sprite");
        return Rectangle.FromLTRB(l,t,r+1,b+1);
    }
    public static void Extract(string atlasPath, int cols, int rows, int index, string originalPath, string outputPath) {
        using(var atlas=new Bitmap(atlasPath))
        using(var original=new Bitmap(originalPath)) {
            int col=index%cols,row=index/cols;
            int x0=(int)Math.Round(col*atlas.Width/(double)cols),y0=(int)Math.Round(row*atlas.Height/(double)rows);
            int x1=(int)Math.Round((col+1)*atlas.Width/(double)cols),y1=(int)Math.Round((row+1)*atlas.Height/(double)rows);
            using(var cell=atlas.Clone(new Rectangle(x0,y0,x1-x0,y1-y0),PixelFormat.Format32bppArgb)) {
                // Imagegen supplies alpha. Discard low-opacity halos and make solid artwork opaque.
                // No white/color-key removal: white fur, bandages and highlights remain intact.
                for(int y=0;y<cell.Height;y++)for(int x=0;x<cell.Width;x++) {
                    var c=cell.GetPixel(x,y);
                    cell.SetPixel(x,y,c.A<200?Color.Transparent:Color.FromArgb(255,c.R,c.G,c.B));
                }
                Rectangle src=Bounds(cell,200), old=Bounds(original,200);
                if(src.Left<5||src.Top<5||src.Right>cell.Width-5||src.Bottom>cell.Height-5)
                    throw new Exception("Sprite touches atlas cell edge: "+outputPath);
                float maxExtent=Math.Max(old.Width,old.Height);
                float scale=maxExtent/Math.Max(src.Width,src.Height);
                float dw=src.Width*scale,dh=src.Height*scale;
                float cx=old.Left+old.Width/2f,cy=old.Top+old.Height/2f;
                using(var result=new Bitmap(original.Width,original.Height,PixelFormat.Format32bppArgb)) {
                    using(var g=Graphics.FromImage(result)) {
                        g.CompositingMode=CompositingMode.SourceCopy;
                        g.InterpolationMode=InterpolationMode.HighQualityBicubic;
                        g.PixelOffsetMode=PixelOffsetMode.HighQuality;
                        g.DrawImage(cell,new RectangleF(cx-dw/2,cy-dh/2,dw,dh),src,GraphicsUnit.Pixel);
                    }
                    // Bicubic ringing can create tiny alpha outside the contour.
                    for(int y=0;y<result.Height;y++)for(int x=0;x<result.Width;x++) {
                        var c=result.GetPixel(x,y);
                        if(c.A<8)result.SetPixel(x,y,Color.Transparent);
                    }
                    result.Save(outputPath,ImageFormat.Png);
                }
            }
        }
    }
}
'@
$root=Split-Path $PSScriptRoot -Parent
$qa=Join-Path $root 'QA\TextureStyle20261128'
$entries=@()
$weapons=@('DragonBone','SlaughterDemon','InvertedSpearOfHeaven','SplitSoulKatana','NobaraHammer','PlayfulCloud')
for($i=0;$i -lt $weapons.Count;$i++) {
    $entries+=@{Path=('Textures\Things\Item\Equipment\CursedTools\'+$weapons[$i]+'.png');Atlas='weapons-atlas.png';Columns=3;Rows=2;Index=$i}
}
$i=0
foreach($animal in @('DivineDog','Rabbit','Toad')) {
    foreach($direction in @('east','north','south')) {
        $entries+=@{Path=('Textures\Things\Pawn\Shikigami\'+$animal+'\'+$animal+'_'+$direction+'.png');Atlas='animals-atlas.png';Columns=3;Rows=3;Index=$i}
        $i++
    }
}
# Prepare and validate every file before changing any runtime texture.
foreach($entry in $entries) {
    $target=Join-Path $root $entry.Path
    $backup=Join-Path $qa ('before\'+$entry.Path)
    $staged=Join-Path $qa ('staged\'+$entry.Path)
    New-Item -ItemType Directory -Force -Path (Split-Path $backup),(Split-Path $staged) | Out-Null
    if(-not(Test-Path -LiteralPath $backup)){Copy-Item -LiteralPath $target -Destination $backup}
    [JjkStyleTexture]::Extract((Join-Path $qa ('generated\'+$entry.Atlas)),$entry.Columns,$entry.Rows,$entry.Index,$backup,$staged)
}
if(-not $StageOnly) {
    foreach($entry in $entries){Copy-Item -LiteralPath (Join-Path $qa ('staged\'+$entry.Path)) -Destination (Join-Path $root $entry.Path) -Force}
}
$entries | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $qa 'manifest.json') -Encoding UTF8
Write-Output ('Prepared '+$entries.Count+' textures. StageOnly='+$StageOnly)
