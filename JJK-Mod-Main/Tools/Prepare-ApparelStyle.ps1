#Requires -PSEdition Desktop
param(
    [switch]$Apply,
    [string]$ReferenceRoot = 'D:\Modding\Rimworld\Rimworld Textures'
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = Split-Path $PSScriptRoot -Parent
$qa = Join-Path $root 'QA\ApparelStyle'
$target = Join-Path $root 'Textures\Things\Item\Equipment\CursedApparel'
$before = Join-Path $qa 'before'
$previous = Join-Path $qa 'before-revision'
$staged = Join-Path $qa 'staged-revision'
New-Item -ItemType Directory -Force $previous,$staged | Out-Null

# Use the existing atlas cropper to retain each inventory sprite's size and center.
$extractor = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'Prepare-ModelAccurateTextures.ps1'))
$source = [regex]::Match($extractor, "(?s)@'\r?\n(.*?)\r?\n'@").Groups[1].Value
$wornSource = @'
public static class WornApparelStyle {
    static double Tone(Color color) { return color.R * 0.24 + color.G * 0.66 + color.B * 0.10; }
    static int Byte(double value) { return (int)Math.Max(0, Math.Min(255, Math.Round(value))); }
    static Color InkAndFill(Color color) {
        double tone = Tone(color);
        // Keep the dark contour, lift dark cloth, and flatten the brighter planes.
        double fill = Math.Min(1, Math.Max(0, (tone - 22) / 23));
        double shade = 10 * fill - Math.Max(0, tone - 75) * 0.12;
        double chroma = 0.8 + 0.12 * fill;
        return Color.FromArgb(color.A,
            Byte(tone + (color.R - tone) * chroma + shade),
            Byte(tone + (color.G - tone) * chroma + shade),
            Byte(tone + (color.B - tone) * chroma + shade));
    }

    static void DrawUniformBacking(Bitmap output, string bodyPath) {
        using (var body = new Bitmap(bodyPath))
        using (var mask = new Bitmap(output.Width, output.Height, PixelFormat.Format32bppArgb)) {
            using (var graphics = Graphics.FromImage(mask)) {
                graphics.CompositingMode = CompositingMode.SourceCopy;
                graphics.InterpolationMode = InterpolationMode.HighQualityBicubic;
                graphics.PixelOffsetMode = PixelOffsetMode.HighQuality;
                graphics.DrawImage(body, new Rectangle(0, 0, mask.Width, mask.Height));
            }
            // Fill any exposed body around the uniform while keeping its collar and seams.
            for (int y = 0; y < mask.Height; y++) {
                for (int x = 0; x < mask.Width; x++) {
                    Color pixel = mask.GetPixel(x, y);
                    if (pixel.A == 0) continue;
                    double light = Tone(pixel);
                    double fill = Math.Min(1, Math.Max(0, (light - 18) / 105));
                    output.SetPixel(x, y, Color.FromArgb(pixel.A,
                        Byte(16 + 24 * fill), Byte(17 + 25 * fill), Byte(23 + 33 * fill)));
                }
            }
        }
    }

    public static void Render(string original, string destination, string bodyPath, string sideGarment) {
        using(var input=new Bitmap(original))
        using(var output=new Bitmap(input.Width,input.Height,PixelFormat.Format32bppArgb))
        using(var garment=new Bitmap(input.Width,input.Height,PixelFormat.Format32bppArgb)) {
            Rectangle bounds = ModelAccurateTexture.Bounds(input);
            RectangleF sleeve = RectangleF.Empty;
            Color sleeveShade = Color.Empty;
            switch (sideGarment) {
                case "CursedRobe":
                    sleeve = new RectangleF(0.18f, 0.10f, 0.35f, 0.32f);
                    sleeveShade = Color.FromArgb(103, 96, 87);
                    break;
                case "CursedVest":
                    sleeve = new RectangleF(0.16f, 0.15f, 0.47f, 0.41f);
                    sleeveShade = Color.FromArgb(48, 44, 51);
                    break;
                case "TokyoUniform":
                    sleeve = new RectangleF(0.06f, 0.21f, 0.37f, 0.39f);
                    sleeveShade = Color.FromArgb(41, 43, 58);
                    break;
            }
            for (int y = 0; y < input.Height; y++) {
                for (int x = 0; x < input.Width; x++) {
                    Color pixel = input.GetPixel(x, y);
                    if (pixel.A == 0) continue;
                    Color ink = InkAndFill(pixel);
                    float u = (x - bounds.Left) / (float)bounds.Width;
                    float v = (y - bounds.Top) / (float)bounds.Height;
                    // On the side view, an opaque black armhole reads like a hole in the pawn.
                    if (sleeve.Contains(u, v) && Tone(pixel) < 27) {
                        float dx = (u - sleeve.X) / sleeve.Width * 2 - 1;
                        float dy = (v - sleeve.Y) / sleeve.Height * 2 - 1;
                        double blend = Math.Max(0, Math.Min(1, (1 - dx * dx - dy * dy) * 3));
                        if (x > 3 && x < input.Width - 4 && input.GetPixel(x - 4, y).A >= 200
                            && input.GetPixel(x + 4, y).A >= 200) {
                            ink = Color.FromArgb(ink.A, Byte(ink.R + (sleeveShade.R - ink.R) * blend),
                                Byte(ink.G + (sleeveShade.G - ink.G) * blend),
                                Byte(ink.B + (sleeveShade.B - ink.B) * blend));
                        }
                    }
                    garment.SetPixel(x, y, ink);
                }
            }
            if (String.IsNullOrEmpty(bodyPath)) {
                garment.Save(destination, ImageFormat.Png);
                return;
            }
            DrawUniformBacking(output, bodyPath);
            using (var graphics = Graphics.FromImage(output)) graphics.DrawImageUnscaled(garment, 0, 0);
            output.Save(destination,ImageFormat.Png);
        }
    }
    public static void Verify(string original,string candidate,bool worn) {
        using(var a=new Bitmap(original))using(var b=new Bitmap(candidate)) {
            if(a.Size!=b.Size)throw new Exception("Dimensions changed: "+candidate);
            if(b.PixelFormat!=PixelFormat.Format32bppArgb)throw new Exception("Expected RGBA: "+candidate);
            int visible=0,transparent=0,changed=0;
            for(int y=0;y<a.Height;y++)for(int x=0;x<a.Width;x++) {
                Color old=a.GetPixel(x,y), updated=b.GetPixel(x,y);
                if(worn&&old.A!=updated.A)throw new Exception("Worn alpha changed: "+candidate);
                if(updated.A==255)visible++;
                if(updated.A==0)transparent++;
                if(old.ToArgb()!=updated.ToArgb())changed++;
            }
            if(visible==0||transparent==0||changed==0)throw new Exception("Invalid or unchanged sprite: "+candidate);
        }
    }
}
'@
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition ($source + [Environment]::NewLine + $wornSource)
$iconOrder = @('CursedCoat','CursedRobe','CursedVest','KyotoUniform','TokyoUniform',
    'SorcerersSash','CursedHelmet','SixEyesCover','SorcererCap')
$files = @(Get-ChildItem -LiteralPath $target -File -Filter '*.png')
foreach($file in $files) {
    $original = Join-Path $before $file.Name
    $backup = Join-Path $previous $file.Name
    if(!(Test-Path -LiteralPath $backup)){ Copy-Item -LiteralPath $file.FullName -Destination $backup }
    $candidate = Join-Path $staged $file.Name
    $worn = $file.BaseName -like '*_Worn_*'
    $bodyPath = ''
    if($worn){
        if($file.BaseName -match '^(TokyoUniform|KyotoUniform)_Worn_(?<body>[^_]+)_(?<dir>[^_]+)$'){
            $bodyFolder = if($Matches.body -eq 'Child'){
                'Sorted\Pawns\Pawn\Humanlike\Bodies'
            } else {
                'Game art source - RimWorld\Things\Pawn\Humanlike\Bodies'
            }
            $bodyPath = Join-Path (Join-Path $ReferenceRoot $bodyFolder) ("Naked_{0}_{1}.png" -f $Matches.body,$Matches.dir)
        }
        $sideGarment = if($file.BaseName.EndsWith('_east')){ ($file.BaseName -split '_')[0] } else { '' }
        [WornApparelStyle]::Render($original,$candidate,$bodyPath,$sideGarment)
    }else{
        $index = [Array]::IndexOf($iconOrder,$file.BaseName)
        if($index -lt 0){ throw "Unknown apparel icon: $($file.Name)" }
        [ModelAccurateTexture]::Extract((Join-Path $qa 'inventory-atlas-v2.png'),3,3,$index,$original,$candidate)
    }
    [WornApparelStyle]::Verify($backup,$candidate,($worn -and !$bodyPath))
}
$preview = [Drawing.Bitmap]::new(1080,960)
$graphics = [Drawing.Graphics]::FromImage($preview)
$graphics.Clear([Drawing.Color]::FromArgb(77,83,78))
$font = [Drawing.Font]::new('Arial',11)
for($i=0;$i -lt $iconOrder.Count;$i++){
    $name=$iconOrder[$i]
    $x=($i%3)*360
    $y=[Math]::Floor($i/3)*320
    $graphics.DrawString($name,$font,[Drawing.Brushes]::White,$x+12,$y+8)
    $graphics.DrawString('Before',$font,[Drawing.Brushes]::White,$x+12,$y+28)
    $graphics.DrawString('After',$font,[Drawing.Brushes]::White,$x+192,$y+28)
    $wornName="${name}_Worn_Male_south.png"
    if(!(Test-Path -LiteralPath (Join-Path $previous $wornName))){$wornName="${name}_Worn_south.png"}
    foreach($side in 0,1){
        $sourceFolder=@($previous,$staged)[$side]
        $icon=[Drawing.Bitmap]::new((Join-Path $sourceFolder "$name.png"))
        $overlay=[Drawing.Bitmap]::new((Join-Path $sourceFolder $wornName))
        $graphics.DrawImage($icon,[int]($x+$side*180+12),[int]($y+48),150,150)
        $graphics.DrawImage($overlay,[int]($x+$side*180+12),[int]($y+193),120,120)
        $icon.Dispose()
        $overlay.Dispose()
    }
}
$graphics.Dispose()
$font.Dispose()
$preview.Save((Join-Path $qa 'apparel-revision.png'),[Drawing.Imaging.ImageFormat]::Png)
$preview.Dispose()
if($Apply){
    foreach($file in $files){
        $candidate = Join-Path $staged $file.Name
        Copy-Item -LiteralPath $candidate -Destination $file.FullName -Force
        if((Get-FileHash -LiteralPath $file.FullName).Hash -ne (Get-FileHash -LiteralPath $candidate).Hash){
            throw "Copy verification failed: $($file.Name)"
        }
    }
}
Write-Output "Verified $($files.Count) apparel PNGs. Applied: $Apply"
