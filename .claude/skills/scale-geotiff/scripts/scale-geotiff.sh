#!/bin/sh
# Scales GeoTIFF files to 8-bit (Byte) so they open and look correct in any app.
# OVERWRITES each input file. Requires gdal_translate (GDAL).

if [ "$#" -lt 1 ]; then
    echo "This script scales a provided Geotiff file so that it can be opened in any application and it will look correct."
    echo "It will overwrite the Geotiff file."
    echo "Usage: $0 BSG-136-20260926-092203-479183146-L2-georef.rgb.tif [more.tif ...]"
    exit 1
fi

if ! command -v gdal_translate >/dev/null 2>&1; then
    echo "gdal_translate not found. Install GDAL (macOS: brew install gdal; Debian/Ubuntu: apt-get install gdal-bin)."
    exit 1
fi

status=0
for filename in "$@"; do
    ext=$(printf '%s' "${filename##*.}" | tr '[:upper:]' '[:lower:]')
    if [ "$ext" != "tif" ] && [ "$ext" != "tiff" ]; then
        echo "Skipping $filename: must be a tif file"
        status=1; continue
    fi
    if [ ! -f "$filename" ]; then
        echo "Skipping $filename: file not found"
        status=1; continue
    fi
    new_filename="${filename%.*}-scaled.tif"
    if gdal_translate -q -ot Byte -scale "$filename" "$new_filename"; then
        mv "$new_filename" "$filename"
        echo "Done: $filename"
    else
        rm -f "$new_filename"
        echo "gdal_translate failed on $filename; original left unchanged."
        status=1
    fi
done
exit $status
