---
name: scale-geotiff
description: Scale a GeoTIFF (.tif/.tiff) to 8-bit with gdal_translate so it opens and looks correct in any image viewer (Photos, Preview, Photoshop, browsers) instead of appearing black or washed out. Overwrites the file in place. Use when the user says "scale this geotiff", "this tif looks black/dark", "make this tif viewable", "convert the georef .rgb.tif", "/scale-geotiff [file]", or wants the Windows/PowerShell or Mac/Linux script for doing it themselves.
---

# Scale GeoTIFF

Satellite GeoTIFFs (e.g. `BSG-136-20260926-092203-479183146-L2-georef.rgb.tif`) are
often 16-bit, so ordinary apps show them as black or nearly black. This runs

    gdal_translate -ot Byte -scale <in.tif> <in>-scaled.tif

which stretches each band's min–max range onto 0–255 and keeps the georeferencing,
then replaces the original with the scaled file.

## Bundled scripts (`scripts/`)

| File | Platform | Use |
|---|---|---|
| `scale-geotiff.sh` | Mac / Linux / cloud session | `scripts/scale-geotiff.sh file.tif [more.tif ...]` |
| `scale-geotiff.ps1` | Windows PowerShell | `powershell -ExecutionPolicy Bypass -File scale-geotiff.ps1 file.tif` |
| `scale-geotiff.bat` | Windows | Drag `.tif` files onto it (calls the `.ps1` in the same folder) |

All three accept `.tif`/`.tiff` in any case, handle spaces in paths, and leave the
original untouched if `gdal_translate` fails.

## Steps

1. **Which job?** If the user wants the *script* for their own machine, hand them the
   matching file(s) from `scripts/` and the install note in step 2 — don't run anything.
   Otherwise (they gave Claude a file to convert), continue.
2. **GDAL.** Check `command -v gdal_translate`. If missing, install it:
   - Linux / cloud session: `apt-get install -y gdal-bin` (run `apt-get update` first if that fails)
   - macOS: `brew install gdal`
   - Windows (tell the user): install QGIS from qgis.org or OSGeo4W; the `.ps1` finds
     `gdal_translate` in the usual QGIS/OSGeo4W folders automatically.
3. **Overwrite warning.** The script replaces the input file. If the user hasn't said
   that's fine and may need the original data (16-bit values matter for analysis), copy
   it first (`cp file.tif file-original.tif`) or ask.
4. **Run.** `sh <skill-dir>/scripts/scale-geotiff.sh <file(s)>`. Exit code is non-zero if
   any file was skipped or failed; read the per-file messages.
5. **Verify.** `gdalinfo -mm <file>` should show `Type=Byte` on each band and the same
   `Origin`/`Pixel Size` as before. Send the converted file back to the user if they
   uploaded it.

## Notes

- `-scale` with no values uses each band's own min/max, so colours between bands may
  shift slightly versus a true-colour render. For a fixed stretch, run
  `gdal_translate -ot Byte -scale <src_min> <src_max> 0 255 in.tif out.tif` instead.
- Nodata areas and extreme outliers can compress the useful range; if the result looks
  flat, try `-scale` with explicit percentile bounds from `gdalinfo -stats`.
