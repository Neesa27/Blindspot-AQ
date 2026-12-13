import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
import numpy as np
import pandas as pd
from config import BOX

def array(points):
    return np.array(points, dtype=float).reshape(-1, 2)

def km(lat, lon, pts):
    dy = (pts[:, 0] - lat) * 111
    dx = (pts[:, 1] - lon) * 111 * np.cos(np.radians(lat))
    return np.hypot(dx, dy)

# Schools, industry and roads
schools, industry, roads = [], [], []
hospitals = []
for el in json.loads(Path("data/osm.json").read_text())["elements"]:
    tags = el.get("tags", {})
    if "geometry" in el:
        roads += [(p["lat"], p["lon"]) for p in el["geometry"]]
        continue
    c = el.get("center", el)
    if tags.get("amenity") == "school":
        schools.append((c["lat"], c["lon"]))
    if tags.get("landuse") == "industrial":
        industry.append((c["lat"], c["lon"]))
    if tags.get("amenity") == "hospital":
        hospitals.append((c["lat"], c["lon"]))

# Kilns, from either file type
if Path("data/kilns.csv").exists():
    df = pd.read_csv("data/kilns.csv")
    lat_col = next(c for c in df.columns if c.lower().startswith("lat"))
    lon_col = next(c for c in df.columns if c.lower().startswith("lon"))
    kilns = df[[lat_col, lon_col]].dropna().values.tolist()
else:
    geo = json.loads(Path("data/kilns.geojson").read_text())
    kilns = [(f["geometry"]["coordinates"][1], f["geometry"]["coordinates"][0])
             for f in geo["features"]]

# Count only fixed monitors that reported in the last 30 days
cutoff = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
monitors = []
for m in json.loads(Path("data/monitors.json").read_text())["results"]:
    last = m.get("datetimeLast")
    if last and last["utc"] >= cutoff and not m.get("isMobile"):
        monitors.append((m["coordinates"]["latitude"], m["coordinates"]["longitude"]))
if Path("data/extra_monitors.csv").exists():
    monitors += pd.read_csv("data/extra_monitors.csv")[["lat", "lon"]].values.tolist()

schools, industry, roads = array(schools), array(industry), array(roads)
kilns, monitors = array(kilns), array(monitors)

hospitals = array(hospitals)
pd.DataFrame(hospitals, columns=["lat", "lon"]).to_csv("data/hospitals.csv", index=False)
print(f"hospitals {len(hospitals)}")
pd.DataFrame(schools, columns=["lat", "lon"]).to_csv("data/schools.csv", index=False)
pd.DataFrame(kilns, columns=["lat", "lon"]).to_csv("data/kilns_used.csv", index=False)
rows = []
for lat in np.arange(BOX["south"] + 0.01, BOX["north"], 0.02):
    for lon in np.arange(BOX["west"] + 0.01, BOX["east"], 0.02):
        n_kilns = int((km(lat, lon, kilns) <= 2).sum())
        n_ind = int((km(lat, lon, industry) <= 2).sum())
        n_schools = int((km(lat, lon, schools) <= 2).sum())
        road = bool((km(lat, lon, roads) <= 1).any())
        gap_km = float(km(lat, lon, monitors).min()) if len(monitors) else 20.0

        source = (min(n_kilns, 5) / 5 + road + min(n_ind, 3) / 3) / 3
        n_hospitals = int((km(lat, lon, hospitals) <= 2).sum())
        school = min(n_schools, 5) / 5
        hospital = min(n_hospitals, 3) / 3
        people = 0.6 * school + 0.4 * hospital
        gap = min(gap_km, 20) / 20
        rows.append(dict(lat=lat, lon=lon, kilns=n_kilns, industry=n_ind,
                         road=road, schools=n_schools, hospitals=n_hospitals,
                         monitor_km=gap_km, score=source * (0.2 + 0.8 * people) * gap))

pd.DataFrame(rows).to_csv("data/grid.csv", index=False)
pd.DataFrame(monitors, columns=["lat", "lon"]).to_csv("data/monitors_used.csv", index=False)
print(f"kilns {len(kilns)}, schools {len(schools)}, active monitors {len(monitors)}")