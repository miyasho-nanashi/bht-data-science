import os
import json

import numpy                         as np
import pandas                        as pd
import geopandas                     as gpd
import folium
from folium.plugins                  import HeatMap, MarkerCluster
from branca.colormap                 import LinearColormap
import streamlit                     as st
from streamlit_folium                import st_folium

import core.HelperTools              as ht
import core.chat                     as chat
from config                          import pdict as CFG


# =============================================================================
# 1) Loading
# =============================================================================
@st.cache_data
def load_areas(file, key):
    """Polygons (PLZ or Bezirk) from WKT csv -> GeoDataFrame (one row per area, EPSG:4326)"""
    df  = pd.read_csv("datasets/" + file, sep=";")
    gdf = gpd.GeoDataFrame(
        df,
        geometry=gpd.GeoSeries.from_wkt(df["geometry"]),
        crs=CFG["crs_geo"]
    )
    # keep only the area key column + geometry; dissolve so each area is one polygon
    gdf = gdf[[key, "geometry"]].dissolve(by=key).reset_index()
    return gdf


@st.cache_data
def load_osm_points(file):
    """OSM csv (written by download_osm.py) -> GeoDataFrame of Points (EPSG:4326)"""
    df = pd.read_csv(
        "datasets/" + file,
        sep=";",
        dtype={"addr:postcode": str}
    )
    df = df.dropna(subset=["lat", "lon"])
    gdf = gpd.GeoDataFrame(
        df,
        geometry=gpd.points_from_xy(df["lon"], df["lat"]),  # x=lon, y=lat
        crs=CFG["crs_geo"]
    )
    return gdf


@ht.timer
def preprop_resid(dfr):
    """Preprocessing plz_einwohner.csv: only PLZ and residents, only Berlin range"""
    d = dfr.loc[:, ["plz", "einwohner"]].rename(columns={"plz": "PLZ", "einwohner": "Einwohner"})
    return d[(d["PLZ"] > 10000) & (d["PLZ"] < 14200)].reset_index(drop=True)


# =============================================================================
# 2) Spatial join and category filter
# =============================================================================
def assign_area(gdf_points, gdf_areas, key):
    """Spatial join: adds column <key> (PLZ / Bezirk) to every point."""
    joined = gpd.sjoin(gdf_points, gdf_areas[[key, "geometry"]], how="left", predicate="within")
    # points on a border can match twice — keep only first match
    joined = joined[~joined.index.duplicated(keep="first")]
    joined = joined.drop(columns=["index_right"], errors="ignore")
    return joined


def _split_values(series):
    """'italian;pizza' -> ['italian', 'pizza']"""
    return series.fillna("").astype(str).str.split(";").apply(
        lambda v: [x.strip() for x in v if x.strip()]
    )


def category_options(gdf, col, n=10):
    """The n most frequent values of a (multi-valued) attribute for the category menu."""
    if col not in gdf.columns:
        return []
    exploded = _split_values(gdf[col]).explode()
    exploded = exploded[exploded != ""]
    if exploded.empty:
        return []
    return exploded.value_counts().head(n).index.tolist()


def filter_category(gdf, col, category):
    """Keeps objects that have <category> among their values."""
    if category == "All":
        return gdf
    mask = _split_values(gdf[col]).apply(lambda vals: category in vals)
    return gdf[mask]


def filter_access(gdf, accepted):
    """Keeps toilets whose 'access' value is in <accepted> ("all" = no filter).
    None in <accepted> keeps objects without access tag."""
    if accepted == "all" or "access" not in gdf.columns:
        return gdf
    acc = gdf["access"].astype("string").str.strip().str.lower()
    keep = acc.isin([v for v in accepted if v is not None])
    if None in accepted:
        keep = keep | acc.isna() | (acc == "")
    return gdf[keep.fillna(False)]


# =============================================================================
# 3) Indicators
# =============================================================================
def least_served(agg, gdf_points, key, top_n, uncertain_min):
    """Ranking of least-served areas (lowest value first) with data-quality flag."""
    t = pd.DataFrame(agg.drop(columns="geometry")).dropna(subset=["value"])
    if "access" in gdf_points.columns:
        acc = gdf_points["access"].astype("string").str.strip()
        share = (acc.isna() | (acc == "")).groupby(gdf_points[key]).mean()
        share.index = share.index.astype(t[key].dtype)
        t["share_no_access"] = t[key].map(share)
    else:
        t["share_no_access"] = np.nan

    def flag(r):
        if r["count"] == 0:
            return "No toilet mapped - check on site"
        if r["share_no_access"] >= uncertain_min:
            return "Uncertain - many toilets without access tag"
        return "Probably a real gap"

    t["Assessment"] = t.apply(flag, axis=1)
    t = t.sort_values(["value", "count"]).head(top_n).reset_index(drop=True)
    t.index = t.index + 1
    return t[[key, "count", "Einwohner", "area_km2", "value", "share_no_access", "Assessment"]]


def residents_by_area(df_res, gdf_plz, gdf_dis, key):
    """Residents per PLZ or per Bezirk."""
    if key == "PLZ":
        merged = gdf_plz[["PLZ"]].merge(
            df_res[["PLZ", "Einwohner"]],
            on="PLZ", how="left"
        )
        return merged[["PLZ", "Einwohner"]].fillna(0)
    else:
        # assign each PLZ centroid to a Bezirk, then sum residents
        plz_metric = gdf_plz.to_crs(CFG["crs_metric"]).copy()
        plz_metric["geometry"] = plz_metric.geometry.centroid
        plz_metric = plz_metric.to_crs(CFG["crs_geo"])
        plz_with_res = plz_metric.merge(df_res[["PLZ", "Einwohner"]], on="PLZ", how="left")
        joined = gpd.sjoin_nearest(
            plz_with_res[["PLZ", "Einwohner", "geometry"]],
            gdf_dis[["Bezirk", "geometry"]],
            how="left"
        )
        result = joined.groupby("Bezirk", as_index=False)["Einwohner"].sum()
        return result[["Bezirk", "Einwohner"]]


def aggregate(gdf_points, gdf_areas, key, indicator, residents):
    """One row per area (also empty areas = 0) with columns: count, area_km2, Einwohner, value."""
    # count points per area
    counts = gdf_points.dropna(subset=[key]).groupby(key).size().reset_index(name="count")

    # start from polygons so empty areas get 0
    agg = gdf_areas[[key, "geometry"]].merge(counts, on=key, how="left")
    agg["count"] = agg["count"].fillna(0).astype(int)

    # area in km² (must use metric CRS)
    agg_metric = agg.to_crs(CFG["crs_metric"])
    agg["area_km2"] = agg_metric.geometry.area / 1e6

    # residents
    agg = agg.merge(residents, on=key, how="left")
    agg["Einwohner"] = agg["Einwohner"].fillna(0)

    # compute indicator value
    if indicator == "Number":
        agg["value"] = agg["count"].astype(float)
    elif indicator == "Number per km2":
        agg["value"] = agg["count"] / agg["area_km2"]
    else:  # per 10,000 residents
        mask = agg["Einwohner"] >= CFG["min_residents"]
        agg["value"] = np.where(mask, agg["count"] / agg["Einwohner"] * 10000, np.nan)

    return agg


# =============================================================================
# 4) Data quality
# =============================================================================
def quality_report(gdf_points, gdf_areas, subcat=None):
    """Automatic checks of one OSM file. Returns DataFrame with columns Check / Result."""
    rows = []
    n = len(gdf_points)
    rows.append(("Total objects", n))

    # share without name
    no_name = gdf_points["name"].isna().sum() if "name" in gdf_points.columns else n
    rows.append(("Without name (%)", f"{no_name / n * 100:.1f}%" if n else "n/a"))

    # share without subcat
    if subcat and subcat in gdf_points.columns:
        no_sub = gdf_points[subcat].isna().sum()
        rows.append((f"Without '{subcat}' (%)", f"{no_sub / n * 100:.1f}%"))

    # near-duplicates: same name, within dup_distance_m metres
    named = gdf_points.dropna(subset=["name"]).copy() if "name" in gdf_points.columns else gpd.GeoDataFrame()
    if len(named) > 1:
        named_m = named.to_crs(CFG["crs_metric"])
        dup_count = 0
        from shapely.ops import unary_union
        # use spatial index for speed
        sindex = named_m.sindex
        seen = set()
        for idx, row in named_m.iterrows():
            if idx in seen:
                continue
            candidates = list(sindex.intersection(row.geometry.buffer(CFG["dup_distance_m"]).bounds))
            for cidx in candidates:
                other_idx = named_m.index[cidx]
                if other_idx == idx or other_idx in seen:
                    continue
                if (named_m.loc[other_idx, "name"] == row["name"] and
                        row.geometry.distance(named_m.loc[other_idx].geometry) < CFG["dup_distance_m"]):
                    dup_count += 1
                    seen.add(other_idx)
        rows.append(("Near-duplicates (same name, <10 m)", dup_count))

    # points outside Berlin (PLZ is NaN after spatial join)
    if "PLZ" in gdf_points.columns:
        outside = gdf_points["PLZ"].isna().sum()
        rows.append(("Points outside Berlin", outside))

    # implausible coordinates
    lat_ok = gdf_points["lat"].between(*CFG["berlin_lat"]) if "lat" in gdf_points.columns else pd.Series(True, index=gdf_points.index)
    lon_ok = gdf_points["lon"].between(*CFG["berlin_lon"]) if "lon" in gdf_points.columns else pd.Series(True, index=gdf_points.index)
    implausible = (~(lat_ok & lon_ok)).sum()
    rows.append(("Implausible coordinates", implausible))

    # addr:postcode consistency
    if "addr:postcode" in gdf_points.columns and "PLZ" in gdf_points.columns:
        has_post = gdf_points["addr:postcode"].notna()
        rows.append(("Has addr:postcode (%)", f"{has_post.sum() / n * 100:.1f}%" if n else "n/a"))
        if has_post.sum() > 0:
            match = (gdf_points.loc[has_post, "addr:postcode"].astype(str) ==
                     gdf_points.loc[has_post, "PLZ"].astype(str))
            rows.append(("addr:postcode matches spatial join (%)",
                         f"{match.sum() / has_post.sum() * 100:.1f}%"))

    # PLZ areas without any object
    if "PLZ" in gdf_points.columns:
        covered = set(gdf_points["PLZ"].dropna().astype(str).unique())
        all_plz = set(gdf_areas["PLZ"].astype(str).unique()) if "PLZ" in gdf_areas.columns else set()
        rows.append(("PLZ areas with zero objects", len(all_plz - covered)))

    return pd.DataFrame(rows, columns=["Check", "Result"])


# =============================================================================
# 5) Map
# =============================================================================
def make_map(gdf_points, gdf_agg, maptype, key="PLZ", colors=("yellow", "red"), caption="Value"):
    """Folium map: choropleth, heatmap, or marker clusters."""
    m = folium.Map(location=[52.52, 13.40], zoom_start=10, tiles="OpenStreetMap")

    if maptype == "Choropleth":
        valid = gdf_agg["value"].dropna()
        if valid.empty:
            return m
        vmin, vmax = valid.min(), valid.max()
        if vmin == vmax:
            vmax = vmin + 1

        colormap = LinearColormap(list(colors), vmin=vmin, vmax=vmax, caption=caption)

        def style_fn(feature):
            val = feature["properties"].get("value")
            if val is None or (isinstance(val, float) and np.isnan(val)):
                return {"fillColor": "#cccccc", "color": "#999999",
                        "weight": 0.5, "fillOpacity": 0.5}
            return {"fillColor": colormap(val), "color": "#555555",
                    "weight": 0.5, "fillOpacity": 0.7}

        folium.GeoJson(
            gdf_agg[[key, "value", "count", "geometry"]].to_json(),
            style_function=style_fn,
            tooltip=folium.GeoJsonTooltip(fields=[key, "count", "value"],
                                          aliases=[key, "Count", caption])
        ).add_to(m)
        colormap.add_to(m)

    elif maptype == "Heatmap":
        pts = gdf_points.dropna(subset=["lat", "lon"])
        if not pts.empty:
            HeatMap([[row.lat, row.lon] for _, row in pts.iterrows()],
                    radius=10, blur=15).add_to(m)

    else:  # Point map (clusters)
        cluster = MarkerCluster().add_to(m)
        for _, row in gdf_points.dropna(subset=["lat", "lon"]).iterrows():
            name = row.get("name", "") if "name" in row.index else ""
            folium.Marker(
                location=[row["lat"], row["lon"]],
                tooltip=str(name) if pd.notna(name) else "unnamed"
            ).add_to(cluster)

    return m


# =============================================================================
# 6) Streamlit app
# =============================================================================
@st.cache_data(show_spinner="Loading data and assigning areas ...")
def prepare_source(label, pdict):
    """Loads one OSM source, assigns PLZ and Bezirk, runs quality check."""
    cfg = pdict["sources"][label]
    plz = load_areas(pdict["file_plz"], "PLZ")
    dis = load_areas(pdict["file_dis"], "Bezirk")
    pts = load_osm_points(cfg["file"])
    pts = assign_area(pts, plz, "PLZ")
    pts = assign_area(pts, dis, "Bezirk")
    return pts, plz, dis, quality_report(pts, plz, cfg["subcat"])


def _download_date(pdict, label):
    path = "datasets/" + pdict["file_info"]
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f).get(label, "unknown")
    return "unknown"


@ht.timer
def make_streamlit_app(pdict, df_residents):
    """Makes Streamlit App: public toilet coverage checker for Berlin"""
    st.set_page_config(page_title="Public Toilets Berlin", layout="wide")
    st.title("Public toilets in Berlin: supply and gaps")

    # ---- Fixed to public toilets (Part B use case) --------------------------
    src = pdict["app_source"]
    cfg = pdict["sources"][src]
    if not os.path.exists("datasets/" + cfg["file"]):
        st.error(f"File datasets/{cfg['file']} not found. Run:  python download_osm.py \"{src}\"")
        return
    pts, plz, dis, quality = prepare_source(src, pdict)

    # ---- Accessibility filter -----------------------------------------------
    modes = list(pdict["access_modes"].keys())
    cat = st.sidebar.radio(
        "Which toilets?", modes,
        index=modes.index(pdict["access_default"]),
        help="OSM tag 'access'. About one third of toilets have no access tag: "
             "'Public only' underestimates supply, 'All' overestimates it."
    )

    # ---- Other menus with toilet-appropriate defaults -----------------------
    area_names = list(pdict["areas"].keys())
    area_label = st.sidebar.selectbox("Compare by", area_names,
                                      index=area_names.index("District (Bezirk)"))
    ind   = st.sidebar.selectbox("Indicator", pdict["indicators"],
                                 index=pdict["indicators"].index("Number per 10,000 residents"),
                                 format_func=lambda x: pdict["indicator_labels"][x])
    mtype = st.sidebar.selectbox("Map", pdict["maptypes"],
                                 format_func=lambda x: pdict["maptype_labels"][x])

    key      = pdict["areas"][area_label]
    gdf_poly = plz if key == "PLZ" else dis

    pts_f = filter_access(pts, pdict["access_modes"][cat])
    if pts_f.empty:
        st.warning("No objects for this selection.")
        return

    residents = residents_by_area(df_residents, plz, dis, key)
    agg       = aggregate(pts_f, gdf_poly, key, ind, residents)

    # ---- Key figures --------------------------------------------------------
    c1, c2, c3 = st.columns(3)
    c1.metric("Objects shown", len(pts_f))
    c2.metric("Areas without any object", f"{(agg['count'] == 0).sum()} of {len(agg)}")
    if agg["value"].notna().any():
        low = agg.loc[agg["value"].idxmin()]
        c3.metric("Least served area", f"{low[key]}", f"{low['value']:.2f}", delta_color="off")

    # ---- Map (red = gap, green = well served) --------------------------------
    colors  = pdict["gap_colors"]
    caption = pdict["indicator_labels"][ind]
    m = make_map(pts_f, agg, mtype, key=key, colors=colors, caption=caption)
    st_folium(m, width=1000, height=600, returned_objects=[])
    st.caption(f"© OpenStreetMap contributors (ODbL) | Data downloaded: {_download_date(pdict, src)}")

    # ---- Least served areas (always visible) --------------------------------
    st.subheader("Least served areas — candidates for new public toilets")
    gaps = least_served(agg, pts_f, key, pdict["gap_top_n"][key], pdict["gap_uncertain_min"])
    st.dataframe(
        gaps.style.format({"value": "{:.2f}", "area_km2": "{:.1f}",
                           "Einwohner": "{:,.0f}", "share_no_access": "{:.0%}"}, na_rep="-"),
        use_container_width=True
    )
    st.caption(
        f"Rank 1 = lowest value. Areas with fewer than {pdict['min_residents']} residents are excluded. "
        "'share_no_access' = share of shown toilets without OSM access tag. "
        "A low value is not proof of a gap: OSM coverage is less complete in outer districts."
    )

    # ---- Top 3 and full data table ------------------------------------------
    with st.expander("Top 3 areas and full data table"):
        table = pd.DataFrame(agg.drop(columns="geometry")).sort_values("value", ascending=False)
        st.dataframe(table.head(3), use_container_width=True)
        st.dataframe(table, use_container_width=True)
        csv = table.to_csv(index=False, sep=";").encode("utf-8")
        st.download_button("Download CSV", csv, file_name=f"toilets_{key}.csv", mime="text/csv")

    # ---- Data quality -------------------------------------------------------
    with st.expander("Data quality"):
        st.dataframe(quality, hide_index=True, use_container_width=True)

    # ---- Chat assistant (provided) ------------------------------------------
    ctx = chat.build_context(src, cat, area_label, ind, mtype, key, pts_f, agg, quality)
    chat.render_chat(ctx, pdict)
