"""
BlackSky Gen-3 / China / Low-Cloud KMZ Export
==============================================
One-off (or repeatable) export of the BlackSky catalog to a KMZ: every
Gen-3 scene over China in a given lookback window, below a cloud-cover
threshold. Reuses the catalog search + AOI from catalog_watcher.py.

Browse thumbnails: BlackSky's browseUrl requires the same Authorization
header as the catalog API, so it 401s if opened directly from a KML
Placemark (no viewer sends that header). Instead, thumbnails are
downloaded here, downscaled, and embedded as local JPEGs inside the KMZ
so they display offline with no auth needed. Use --no-thumbnails to skip
this and fall back to a (non-clickable) note instead.

Each scene's thumbnail is also draped on the map as a GroundOverlay over
its real footprint (via gx:LatLonQuad), visible by default as soon as the
KMZ is opened — not just inside the placemark popup. Use --no-raster to
keep the popup thumbnail but skip the map overlay. Note this relies on
local KMZ-embedded images and Google Earth's gx: extension, so it works
in Google Earth (desktop/Pro/mobile/web) but NOT in Google My Maps, which
supports neither embedded images nor gx:LatLonQuad.

Usage:
  python export_kmz.py --lookback P7D --max-cloud 20 --out gen3_china.kmz
"""

import argparse
import io
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image

import catalog_watcher as cw

GEN3_SENSOR_ID = "global-gen3"
THUMBNAIL_WIDTH = 320


def feature_to_kml_polygon(feature: dict) -> str:
    geom = feature.get("geometry", {})
    gtype = geom.get("type")
    coords = geom.get("coordinates")

    def ring_to_coord_text(ring: list) -> str:
        return " ".join(f"{lon},{lat},0" for lon, lat in ring)

    if gtype == "Polygon":
        rings = coords
    elif gtype == "MultiPolygon":
        # flatten to the first polygon's outer ring; scenes are single-footprint
        rings = coords[0] if coords else []
    else:
        bbox = feature.get("bbox", [])
        if len(bbox) != 4:
            return ""
        west, south, east, north = bbox
        rings = [[[west, south], [east, south], [east, north], [west, north], [west, south]]]

    outer = rings[0] if rings else []
    if not outer:
        return ""
    return (
        "<Polygon><outerBoundaryIs><LinearRing><coordinates>"
        + ring_to_coord_text(outer)
        + "</coordinates></LinearRing></outerBoundaryIs></Polygon>"
    )


def feature_to_quad_corners(feature: dict) -> list | None:
    """Return the 4 footprint corners in counter-clockwise order for gx:LatLonQuad."""
    geom = feature.get("geometry", {})
    gtype = geom.get("type")
    coords = geom.get("coordinates")

    if gtype == "Polygon":
        ring = coords[0] if coords else []
    elif gtype == "MultiPolygon":
        ring = coords[0][0] if coords and coords[0] else []
    else:
        bbox = feature.get("bbox", [])
        if len(bbox) != 4:
            return None
        west, south, east, north = bbox
        ring = [[west, south], [east, south], [east, north], [west, north]]

    # drop the closing duplicate point if present
    if len(ring) >= 2 and ring[0] == ring[-1]:
        ring = ring[:-1]
    if len(ring) != 4:
        return None

    # shoelace formula: positive signed area = counter-clockwise already
    signed_area = sum(
        ring[i][0] * ring[(i + 1) % 4][1] - ring[(i + 1) % 4][0] * ring[i][1]
        for i in range(4)
    )
    if signed_area < 0:
        ring = list(reversed(ring))
    return ring


def feature_to_ground_overlay(feature: dict, thumbnails: dict) -> str:
    scene_id = feature["id"]
    if scene_id not in thumbnails:
        return ""
    corners = feature_to_quad_corners(feature)
    if not corners:
        return ""
    coord_text = " ".join(f"{lon},{lat},0" for lon, lat in corners)
    return (
        "<GroundOverlay>"
        f"<name>{escape(scene_id)}</name>"
        "<Icon><href>files/" + escape(scene_id) + ".jpg</href></Icon>"
        f"<gx:LatLonQuad><coordinates>{coord_text}</coordinates></gx:LatLonQuad>"
        "</GroundOverlay>"
    )


def fetch_thumbnail_jpeg(scene_id: str, browse_url: str, width: int = THUMBNAIL_WIDTH) -> bytes | None:
    try:
        r = cw.requests.get(browse_url, headers=cw.HEADERS, timeout=30)
        r.raise_for_status()
        im = Image.open(io.BytesIO(r.content))
        if im.mode != "RGB":
            im = im.convert("RGB")
        w, h = im.size
        if w > width:
            im = im.resize((width, round(h * width / w)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=70)
        return buf.getvalue()
    except Exception as exc:
        print(f"  thumbnail fetch failed for {scene_id}: {exc}")
        return None


def fetch_thumbnails(features: list, max_workers: int = 8) -> dict:
    jobs = {
        f["id"]: f.get("assets", {}).get("browseUrl", {}).get("href", "")
        for f in features
    }
    jobs = {sid: url for sid, url in jobs.items() if url}
    thumbnails: dict = {}
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        future_to_id = {
            pool.submit(fetch_thumbnail_jpeg, sid, url): sid
            for sid, url in jobs.items()
        }
        for i, future in enumerate(as_completed(future_to_id), 1):
            sid = future_to_id[future]
            jpeg = future.result()
            if jpeg:
                thumbnails[sid] = jpeg
            if i % 50 == 0 or i == len(jobs):
                print(f"  thumbnails: {i}/{len(jobs)} fetched")
    return thumbnails


def feature_to_placemark(feature: dict, thumbnails: dict) -> str:
    scene_id = feature["id"]
    props = feature.get("properties", {})
    polygon_kml = feature_to_kml_polygon(feature)
    if not polygon_kml:
        return ""

    description_lines = [
        f"Collected: {props.get('datetime', '?')}",
        f"Vendor/Sensor: {props.get('vendorId', '?')}/{props.get('sensorId', '?')}",
        f"GSD: {props.get('gsd', '?')}",
        f"Cloud: {props.get('cloudPercent', '?')}%",
        f"Off-nadir: {props.get('offNadirAngle', '?')}",
    ]
    description_html = escape("\n".join(description_lines))
    if scene_id in thumbnails:
        description_html = (
            f'<img src="files/{escape(scene_id)}.jpg" width="{THUMBNAIL_WIDTH}"/><br/>'
            + description_html
        )
    else:
        description_html += (
            "<br/>(No embedded thumbnail — BlackSky's browse endpoint requires "
            "authentication, so it can't be opened as a plain link.)"
        )

    return (
        "<Placemark>"
        f"<name>{escape(scene_id)}</name>"
        f"<TimeStamp><when>{escape(props.get('datetime', ''))}</when></TimeStamp>"
        f"<description><![CDATA[{description_html}]]></description>"
        "<styleUrl>#scenePolygon</styleUrl>"
        f"{polygon_kml}"
        "</Placemark>"
    )


def build_kml(features: list, title: str, thumbnails: dict, with_raster: bool) -> str:
    placemarks = "\n".join(feature_to_placemark(f, thumbnails) for f in features)
    overlays = ""
    if with_raster:
        overlays = "\n".join(
            feature_to_ground_overlay(f, thumbnails) for f in features
        )
    # fill=0 (outline-only) when rasters are draped so the tint doesn't wash them out
    poly_fill = "0000a5ff" if with_raster else "4000a5ff"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2" xmlns:gx="http://www.google.com/kml/ext/2.2">
<Document>
<name>{escape(title)}</name>
<Style id="scenePolygon">
  <LineStyle><color>ff00a5ff</color><width>2</width></LineStyle>
  <PolyStyle><color>{poly_fill}</color></PolyStyle>
</Style>
{overlays}
{placemarks}
</Document>
</kml>
"""


def main() -> None:
    ap = argparse.ArgumentParser(description="Export BlackSky Gen-3 China scenes to KMZ")
    ap.add_argument("--lookback", default="P7D", help="ISO8601 duration search window")
    ap.add_argument("--max-cloud", type=float, default=20.0, help="Max cloud percent (exclusive)")
    ap.add_argument("--aoi-file", help="Path to a WKT file with a precise boundary")
    ap.add_argument("--out", default="gen3_china.kmz", help="Output KMZ path")
    ap.add_argument("--no-thumbnails", action="store_true",
                    help="Skip downloading/embedding browse thumbnails")
    ap.add_argument("--no-raster", action="store_true",
                    help="Keep popup thumbnails but skip draping them on the map as GroundOverlays")
    args = ap.parse_args()

    aoi = Path(args.aoi_file).read_text().strip() if args.aoi_file else cw.CHINA_WKT

    features = cw.search_catalog(aoi, args.lookback, 100.0, "ALL", "ALL")
    matched = [
        f for f in features
        if f.get("properties", {}).get("sensorId") == GEN3_SENSOR_ID
        and (f.get("properties", {}).get("cloudPercent") or 0) < args.max_cloud
    ]

    print(f"catalog returned {len(features)} scenes; {len(matched)} match "
          f"Gen-3 + <{args.max_cloud}% cloud over the AOI in {args.lookback}")

    thumbnails: dict = {}
    if not args.no_thumbnails and matched:
        print(f"fetching {len(matched)} browse thumbnails (auth'd, downscaled to "
              f"{THUMBNAIL_WIDTH}px wide)...")
        thumbnails = fetch_thumbnails(matched)
        print(f"embedded {len(thumbnails)}/{len(matched)} thumbnails "
              f"({len(matched) - len(thumbnails)} failed to fetch)")

    title = f"BlackSky Gen-3 China scenes <{args.max_cloud:.0f}% cloud ({args.lookback})"
    kml = build_kml(matched, title, thumbnails, with_raster=not args.no_raster)

    out_path = Path(args.out)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("doc.kml", kml)
        for scene_id, jpeg_bytes in thumbnails.items():
            zf.writestr(f"files/{scene_id}.jpg", jpeg_bytes)

    print(f"wrote {out_path} ({out_path.stat().st_size} bytes, {len(matched)} placemarks, "
          f"{len(thumbnails)} embedded thumbnails)")


if __name__ == "__main__":
    main()
