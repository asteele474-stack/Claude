"""
BlackSky Gen-3 / China / Low-Cloud KMZ Export
==============================================
One-off (or repeatable) export of the BlackSky catalog to a KMZ: every
Gen-3 scene over China in a given lookback window, below a cloud-cover
threshold. Reuses the catalog search + AOI from catalog_watcher.py.

Usage:
  python export_kmz.py --lookback P7D --max-cloud 20 --out gen3_china.kmz
"""

import argparse
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import catalog_watcher as cw

GEN3_SENSOR_ID = "global-gen3"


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


def feature_to_placemark(feature: dict) -> str:
    scene_id = feature["id"]
    props = feature.get("properties", {})
    polygon_kml = feature_to_kml_polygon(feature)
    if not polygon_kml:
        return ""

    browse_url = feature.get("assets", {}).get("browseUrl", {}).get("href", "")
    description_lines = [
        f"Collected: {props.get('datetime', '?')}",
        f"Vendor/Sensor: {props.get('vendorId', '?')}/{props.get('sensorId', '?')}",
        f"GSD: {props.get('gsd', '?')}",
        f"Cloud: {props.get('cloudPercent', '?')}%",
        f"Off-nadir: {props.get('offNadirAngle', '?')}",
    ]
    if browse_url:
        description_lines.append(f'<a href="{escape(browse_url)}">Browse thumbnail</a>')
    description = escape("\n".join(description_lines[:-1])) + (
        f"<br/>{description_lines[-1]}" if browse_url else ""
    )

    return (
        "<Placemark>"
        f"<name>{escape(scene_id)}</name>"
        f"<TimeStamp><when>{escape(props.get('datetime', ''))}</when></TimeStamp>"
        f"<description><![CDATA[{chr(10).join(description_lines)}]]></description>"
        "<styleUrl>#scenePolygon</styleUrl>"
        f"{polygon_kml}"
        "</Placemark>"
    )


def build_kml(features: list, title: str) -> str:
    placemarks = "\n".join(feature_to_placemark(f) for f in features)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
<Document>
<name>{escape(title)}</name>
<Style id="scenePolygon">
  <LineStyle><color>ff00a5ff</color><width>2</width></LineStyle>
  <PolyStyle><color>4000a5ff</color></PolyStyle>
</Style>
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

    title = f"BlackSky Gen-3 China scenes <{args.max_cloud:.0f}% cloud ({args.lookback})"
    kml = build_kml(matched, title)

    out_path = Path(args.out)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("doc.kml", kml)

    print(f"wrote {out_path} ({out_path.stat().st_size} bytes, {len(matched)} placemarks)")


if __name__ == "__main__":
    main()
