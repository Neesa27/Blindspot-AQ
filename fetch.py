import json
import requests
from config import BOX

s, w, n, e = BOX["south"], BOX["west"], BOX["north"], BOX["east"]

query = f"""
[out:json][timeout:180];
(
  nwr["amenity"="school"]({s},{w},{n},{e});
  nwr["landuse"="industrial"]({s},{w},{n},{e});
  nwr["amenity"="hospital"]({s},{w},{n},{e});
);
out center;
way["highway"~"^(motorway|trunk|primary)$"]({s},{w},{n},{e});
out geom;
"""
r = requests.post("https://overpass-api.de/api/interpreter",
                  data={"data": query},
                  headers={"User-Agent": "blindspot-map student project"},
                  timeout=200)
r.raise_for_status()
with open("data/osm.json", "w") as f:
    json.dump(r.json(), f)

# Search wider than the area, so a monitor just outside it still counts
with open("key.txt") as f:
    key = f.read().strip()
r = requests.get("https://api.openaq.org/v3/locations",
                 params={"bbox": f"{w-0.5:.4f},{s-0.5:.4f},{e+0.5:.4f},{n+0.5:.4f}",
                         "limit": 1000},
                 headers={"X-API-Key": key}, timeout=60)
r.raise_for_status()
with open("data/monitors.json", "w") as f:
    json.dump(r.json(), f)

print("Done")