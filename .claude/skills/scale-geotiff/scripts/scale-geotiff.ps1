<#
.SYNOPSIS
  Scales a GeoTIFF to 8-bit (Byte) so it opens and looks correct in any application.
  OVERWRITES the original file.

.EXAMPLE
  .\scale-geotiff.ps1 BSG-136-20260926-092203-479183146-L2-georef.rgb.tif
#>
param(
    [Parameter(Position = 0)]
    [string]$File
)

$ErrorActionPreference = 'Stop'

if (-not $File) {
    Write-Host "This script scales a provided GeoTIFF file so that it can be opened in any application and it will look correct."
    Write-Host "It will overwrite the GeoTIFF file."
    Write-Host "Usage: .\scale-geotiff.ps1 BSG-136-20260926-092203-479183146-L2-georef.rgb.tif"
    exit 1
}

if (-not (Test-Path -LiteralPath $File -PathType Leaf)) {
    Write-Host "File not found: $File"
    exit 1
}

$fullPath = (Resolve-Path -LiteralPath $File).Path
$ext = [System.IO.Path]::GetExtension($fullPath).ToLower()
if ($ext -ne '.tif' -and $ext -ne '.tiff') {
    Write-Host "Must provide a tif file as input"
    exit 1
}

# Find gdal_translate: on PATH first, then common QGIS / OSGeo4W install locations.
$gdal = Get-Command gdal_translate -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty Source
if (-not $gdal) {
    $candidates = @('C:\OSGeo4W\bin\gdal_translate.exe', 'C:\OSGeo4W64\bin\gdal_translate.exe')
    $candidates += Get-ChildItem 'C:\Program Files\QGIS*\bin\gdal_translate.exe' -ErrorAction SilentlyContinue |
                   Select-Object -ExpandProperty FullName
    $gdal = $candidates | Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
}
if (-not $gdal) {
    Write-Host "gdal_translate not found. Install QGIS (https://qgis.org) or OSGeo4W, then try again."
    exit 1
}

$dir = [System.IO.Path]::GetDirectoryName($fullPath)
$base = [System.IO.Path]::GetFileNameWithoutExtension($fullPath)
$newFile = Join-Path $dir "$base-scaled.tif"

& $gdal -ot Byte -scale $fullPath $newFile
if ($LASTEXITCODE -ne 0) {
    Write-Host "gdal_translate failed; original file left unchanged."
    if (Test-Path -LiteralPath $newFile) { Remove-Item -LiteralPath $newFile -Force }
    exit 1
}

Move-Item -LiteralPath $newFile -Destination $fullPath -Force
Write-Host "Done: $fullPath"
