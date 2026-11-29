"""
Downloads one csv file per OSM data source defined in config.py (Task 1).

Usage:
    python download_osm.py                 # all sources
    python download_osm.py Restaurants     # only one source (menu label)

The app never calls the Overpass API itself: run this script once, commit the csv files.
"""
import os
import sys
import json
import datetime

import urllib3
import pandas as pd
import osmnx as ox

from config import pdict

# macOS Python 3.12 venv doesn't trust the network proxy certificate chain.
# curl (system SSL) works fine. For this one-time download script we disable
# SSL verification; the app itself never calls the network.
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
ox.settings.requests_kwargs = {"verify": False}

# Columns that are kept (if they exist for the downloaded objects)
KEEP = ["name", "cuisine", "brand", "operator", "access", "opening_hours", "wheelchair", "addr:postcode"]


def download_source(label, cfg):
    """Downloads all OSM objects of one source and stores them as csv (one point per object)"""
    print("Downloading:", label, cfg["tags"])
    gdf = ox.features_from_place("Berlin, Germany", tags=cfg["tags"])

    # Reset multi-index (element_type, osmid) into plain columns
    gdf = gdf.reset_index()
    osm_type_col = gdf.columns[0]   # "element_type" or similar depending on osmnx version
    osm_id_col   = gdf.columns[1]   # "osmid"
    gdf = gdf.rename(columns={osm_type_col: "osm_type", osm_id_col: "osm_id"})

    # Compute centroid: reproject to metric CRS, take centroid, back to WGS84
    gdf_metric = gdf.to_crs(pdict["crs_metric"])
    gdf["lat"] = gdf_metric.geometry.centroid.to_crs(pdict["crs_geo"]).y
    gdf["lon"] = gdf_metric.geometry.centroid.to_crs(pdict["crs_geo"]).x

    # Ensure all expected columns exist (many tags are absent for most objects)
    for col in KEEP + [cfg["subcat"]]:
        if col not in gdf.columns:
            gdf[col] = pd.NA

    # Keep only the useful columns, drop duplicates, save
    keep_cols = ["osm_type", "osm_id", "name", "lat", "lon"] + [c for c in KEEP if c != "name"]
    # subcat column may already be in KEEP; add only if not
    if cfg["subcat"] not in keep_cols:
        keep_cols.append(cfg["subcat"])
    # only keep columns that actually exist
    keep_cols = [c for c in keep_cols if c in gdf.columns]
    out = gdf[keep_cols].drop_duplicates(subset=["osm_type", "osm_id"])
    os.makedirs("datasets", exist_ok=True)
    out.to_csv("datasets/" + cfg["file"], sep=";", index=False, encoding="utf-8")
    print(f"  → {len(out)} objects saved to datasets/{cfg['file']}")


def write_info(label):
    """Remember the download date per source (shown in the app)"""
    path = "datasets/" + pdict["file_info"]
    info = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            info = json.load(f)
    info[label] = datetime.date.today().isoformat()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2)


if __name__ == "__main__":
    labels = sys.argv[1:] or list(pdict["sources"].keys())
    for label in labels:
        download_source(label, pdict["sources"][label])
        write_info(label)
