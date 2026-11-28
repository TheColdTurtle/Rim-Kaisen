#Requires -PSEdition Desktop
param([switch]$Apply)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = Split-Path $PSScriptRoot -Parent
$qa = Join-Path $root 'QA\CursedSpiritExpansion'
$target = Join-Path $root 'Textures\Things\Pawn\Curse'
$extractor = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'Prepare-ModelAccurateTextures.ps1'))
$source = [regex]::Match($extractor, "(?s)@'\r?\n(.*?)\r?\n'@").Groups[1].Value
$cleanup = @'
public static class CurseAtlasCell {
    public static Bitmap Isolate(Bitmap cell) {
        int w=cell.Width,h=cell.Height;
        var valid=new bool[w*h];
        var visited=new bool[w*h];
        for(int y=0;y<h;y++) for(int x=0;x<w;x++) valid[y*w+x]=cell.GetPixel(x,y).A>=200;
        var largest=new System.Collections.Generic.List<int>();
        var component=new System.Collections.Generic.List<int>();
        for(int start=0;start<valid.Length;start++) {
            if(!valid[start]||visited[start]) continue;
            component.Clear(); component.Add(start); visited[start]=true;
            for(int index=0;index<component.Count;index++) {
                int point=component[index],x=point%w,y=point/w;
                for(int oy=-1;oy<=1;oy++) for(int ox=-1;ox<=1;ox++) {
                    int nx=x+ox,ny=y+oy;
                    if(nx<0||ny<0||nx>=w||ny>=h) continue;
                    int neighbor=ny*w+nx;
                    if(!valid[neighbor]||visited[neighbor]) continue;
                    visited[neighbor]=true; component.Add(neighbor);
                }
            }
            if(component.Count>largest.Count) {
                var previous=largest; largest=component; component=previous;
            }
        }
        if(largest.Count<400)throw new Exception("No coherent sprite found");
        var result=new Bitmap(w+24,h+24,PixelFormat.Format32bppArgb);
        foreach(int point in largest)
            result.SetPixel(point%w+12,point/w+12,cell.GetPixel(point%w,point/w));
        return result;
    }

    public static void RemoveLightFringe(Bitmap sprite, bool removeBakedMatte, bool cleanWingGaps) {
        const int edgeDepth = 3;
        const int searchRadius = 5;
        int width = sprite.Width, height = sprite.Height;
        var pixels = new Color[width, height];
        var depth = new int[width, height];
        var outside = new System.Collections.Generic.Queue<int>();
        for (int y = 0; y < height; y++) {
            for (int x = 0; x < width; x++) {
                Color pixel = sprite.GetPixel(x,y);
                // Torn wing cutouts can contain enclosed patches of neutral white matte.
                if (cleanWingGaps && pixel.A > 0 && IsMatte(pixel, 12)) {
                    pixel = Color.FromArgb(0, 0, 0, 0);
                    sprite.SetPixel(x, y, pixel);
                }
                pixels[x,y] = pixel;
                depth[x,y] = pixels[x,y].A < 32 ? 0 : edgeDepth + searchRadius + 1;
                if (removeBakedMatte && depth[x,y] == 0) outside.Enqueue(y * width + x);
            }
        }
        // White source matte sometimes fills entire gaps, beyond the antialiasing band.
        while (outside.Count > 0) {
            int point = outside.Dequeue();
            int x = point % width, y = point / width;
            for (int dy = -1; dy <= 1; dy++) {
                for (int dx = -1; dx <= 1; dx++) {
                    int nx = x + dx, ny = y + dy;
                    if (nx < 0 || nx >= width || ny < 0 || ny >= height || depth[nx,ny] == 0) continue;
                    if (!IsMatte(pixels[nx,ny], 24)) continue;
                    pixels[nx,ny] = Color.FromArgb(0, 0, 0, 0);
                    sprite.SetPixel(nx, ny, pixels[nx,ny]);
                    depth[nx,ny] = 0;
                    outside.Enqueue(ny * width + nx);
                }
            }
        }
        for (int layer = 1; layer <= edgeDepth + searchRadius; layer++) {
            for (int y = 1; y < height - 1; y++) {
                for (int x = 1; x < width - 1; x++) {
                    if (depth[x,y] != edgeDepth + searchRadius + 1) continue;
                    for (int dy = -1; dy <= 1; dy++) {
                        for (int dx = -1; dx <= 1; dx++) {
                            if (depth[x+dx,y+dy] == layer - 1) depth[x,y] = layer;
                        }
                    }
                }
            }
        }
        for (int y = 1; y < height - 1; y++) {
            for (int x = 1; x < width - 1; x++) {
                Color pixel = pixels[x,y];
                int darkestChannel = Math.Min(pixel.R, Math.Min(pixel.G, pixel.B));
                int brightestChannel = Math.Max(pixel.R, Math.Max(pixel.G, pixel.B));
                // Limit correction to pale matte colors at the transparency boundary.
                if (pixel.A == 0 || depth[x,y] > edgeDepth ||
                    darkestChannel < 140 || brightestChannel - darkestChannel > 52) continue;

                Color contour = pixel;
                int bestDistance = searchRadius * searchRadius + 1;
                for (int dy = -searchRadius; dy <= searchRadius; dy++) {
                    for (int dx = -searchRadius; dx <= searchRadius; dx++) {
                        int nx = x + dx, ny = y + dy, distance = dx * dx + dy * dy;
                        if (distance >= bestDistance || nx < 0 || nx >= width ||
                            ny < 0 || ny >= height || depth[nx,ny] <= depth[x,y]) continue;
                        Color candidate = pixels[nx,ny];
                        int peak = Math.Max(candidate.R, Math.Max(candidate.G, candidate.B));
                        if (candidate.A < 190 || peak > Math.Min(110, darkestChannel - 40)) continue;
                        contour = candidate;
                        bestDistance = distance;
                    }
                }
                if (bestDistance <= searchRadius * searchRadius) {
                    sprite.SetPixel(x, y, Color.FromArgb(pixel.A, contour.R, contour.G, contour.B));
                }
            }
        }
    }

    private static bool IsMatte(Color pixel, int maxChroma) {
        int low = Math.Min(pixel.R, Math.Min(pixel.G, pixel.B));
        int high = Math.Max(pixel.R, Math.Max(pixel.G, pixel.B));
        return low >= 180 && high - low <= maxChroma;
    }
}
'@
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition ($source + [Environment]::NewLine + $cleanup)
$before = Join-Path $qa 'before'
$staged = Join-Path $qa 'staged'
New-Item -ItemType Directory -Force $before,$staged | Out-Null
$atlases = @(
    @{ File='mature-bosses'; Rows=@(0,512,1024); Names=@('Dagon','FingerBearer'); Fits=@('Dagon','FingerBearer') }
    @{ File='wombs'; Rows=@(0,377,684,939,1448); Names=@('CursedWomb','FingerBearerWomb','NaoyaWomb','Naoya'); Fits=@('CursedWomb','CursedWomb','CursedWomb','Dagon') }
    @{ File='grades'; Rows=@(0,324,647,972,1295,1619); Names=@('FlyHead','Centipede','Grasshopper','SixLimbs','WingedMask'); Fits=@('Grade4','Grade3','Grade2','Grade1','Special') }
    @{ File='grades-b'; Rows=@(0,310,650,970,1250,1619); Names=@('SkullImp','Wasp','Shellback','CoiledWorm','StoneMantle'); Fits=@('Grade4','Grade3','Grade2','Grade1','Special') }
)
$directions = @('east','north','south')
$files = @()
foreach($spec in $atlases){
    $atlas = [Drawing.Bitmap]::new((Join-Path $qa ($spec.File+'.png')))
    try {
        for($row=0;$row -lt $spec.Names.Count;$row++){
            for($col=0;$col -lt $directions.Count;$col++){
                $direction=$directions[$col]
                $name="$($spec.Names[$row])_${direction}.png"
                $fit="$($spec.Fits[$row])_${direction}.png"
                $original=Join-Path $target $fit
                $backup=Join-Path $before $fit
                if($name -eq $fit -and !(Test-Path -LiteralPath $backup)){
                    Copy-Item -LiteralPath $original -Destination $backup
                }
                if(Test-Path -LiteralPath $backup){ $original=$backup }
                $x=[int][Math]::Round($col*$atlas.Width/3)
                $right=[int][Math]::Round(($col+1)*$atlas.Width/3)
                $rect=[Drawing.Rectangle]::new($x,$spec.Rows[$row],$right-$x,$spec.Rows[$row+1]-$spec.Rows[$row])
                $cell=$atlas.Clone($rect,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
                try {
                    $isolated=[CurseAtlasCell]::Isolate($cell)
                    try {
                        $work=Join-Path $qa 'working-cell.png'
                        $isolated.Save($work,[Drawing.Imaging.ImageFormat]::Png)
                    } finally { $isolated.Dispose() }
                    $candidate=Join-Path $staged $name
                    [ModelAccurateTexture]::Extract($work,1,1,0,$original,$candidate)
                    $extracted=[Drawing.Bitmap]::new($candidate)
                    try { $sprite=[Drawing.Bitmap]::new($extracted) }
                    finally { $extracted.Dispose() }
                    try {
                        $isVariant = $spec.File.StartsWith('grades')
                        $hasWingGaps = $spec.Names[$row] -eq 'WingedMask'
                        [CurseAtlasCell]::RemoveLightFringe($sprite, $isVariant, $hasWingGaps)
                        $bounds=[ModelAccurateTexture]::Bounds($sprite)
                        if($bounds.Left -le 0 -or $bounds.Top -le 0 -or $bounds.Right -ge $sprite.Width -or $bounds.Bottom -ge $sprite.Height){
                            throw "Sprite clipped: $name"
                        }
                        $sprite.Save($candidate,[Drawing.Imaging.ImageFormat]::Png)
                    } finally { $sprite.Dispose() }
                    $files+=$name
                } finally { $cell.Dispose() }
            }
        }
    } finally { $atlas.Dispose() }
}
$iconFolder = Join-Path $root 'Textures\UI\Icons\CursedTechniques'
$iconName = 'TimeCellMoonPalace.png'
$iconSource = [Drawing.Bitmap]::new((Join-Path $qa 'palace.png'))
try {
    $isolated = [CurseAtlasCell]::Isolate($iconSource)
    try {
        $work = Join-Path $qa 'working-cell.png'
        $isolated.Save($work,[Drawing.Imaging.ImageFormat]::Png)
        [ModelAccurateTexture]::Extract($work,1,1,0,(Join-Path $iconFolder 'ProjectionSorcery.png'),(Join-Path $staged $iconName))
    } finally { $isolated.Dispose() }
} finally { $iconSource.Dispose() }
if($Apply){
    foreach($name in $files){ Copy-Item -LiteralPath (Join-Path $staged $name) -Destination (Join-Path $target $name) -Force }
    Copy-Item -LiteralPath (Join-Path $staged $iconName) -Destination (Join-Path $iconFolder $iconName) -Force
}
Write-Output "Verified $($files.Count) directional spirit sprites and the domain icon. Applied: $Apply"
