"""
Small helpers for the SDMV labs. Import with:

    import sys; sys.path.append("../src")
    from sdmv_helpers import read_gpx, track_km

Nothing here is assessed; it saves you writing plumbing.
"""
import math
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd

_NS = {"g": "http://www.topografix.com/GPX/1/1"}
# Watches name the same sensors differently inside <extensions>. Add a name here if you meet a new one.
_HR_TAGS = ("hr", "heartrate")
_CAD_TAGS = ("cad", "cadence")


def _find_any(ext, names):
    if ext is None:
        return np.nan
    for n in names:
        el = ext.find(f"g:{n}", _NS)
        if el is None:
            el = ext.find(n)            # files without a namespace
        if el is not None:
            return float(el.text)
    return np.nan


def read_gpx(path):
    """Read a GPX track into a DataFrame with columns time, lat, lon, ele_m, hr_bpm, cadence_spm.

    Works for both Wyvern watches. A sensor value the watch did not write becomes NaN;
    a value it wrote as 0 stays 0 (deciding what a 0 means is your job).
    """
    root = ET.parse(path).getroot()
    pts = root.findall(".//g:trkpt", _NS) or root.findall(".//trkpt")
    rows = []
    for p in pts:
        t = p.find("g:time", _NS) if p.find("g:time", _NS) is not None else p.find("time")
        e = p.find("g:ele", _NS) if p.find("g:ele", _NS) is not None else p.find("ele")
        ext = p.find("g:extensions", _NS) if p.find("g:extensions", _NS) is not None else p.find("extensions")
        rows.append({"time": pd.Timestamp(t.text), "lat": float(p.get("lat")), "lon": float(p.get("lon")),
                     "ele_m": float(e.text) if e is not None else np.nan,
                     "hr_bpm": _find_any(ext, _HR_TAGS), "cadence_spm": _find_any(ext, _CAD_TAGS)})
    return pd.DataFrame(rows)


def haversine_m(lat1, lon1, lat2, lon2):
    """Great-circle distance in metres between arrays of points."""
    r = 6_371_000.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dphi, dlmb = p2 - p1, np.radians(lon2) - np.radians(lon1)
    a = np.sin(dphi / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dlmb / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


def track_km(df):
    """Total distance of a track (DataFrame with lat and lon, in time order), in km."""
    d = haversine_m(df.lat.values[:-1], df.lon.values[:-1], df.lat.values[1:], df.lon.values[1:])
    return float(d.sum()) / 1000
