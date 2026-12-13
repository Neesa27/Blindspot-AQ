import folium
import numpy as np
import pandas as pd
from config import BOX

grid = pd.read_csv("data/grid.csv")
centre = [(BOX["south"] + BOX["north"]) / 2, (BOX["west"] + BOX["east"]) / 2]
m = folium.Map(location=centre, zoom_start=11)

def describe(r):
    return (f"Kilns within 2 km: {r.kilns}<br>Industrial areas: {r.industry}<br>"
            f"Major road within 1 km: {'yes' if r.road else 'no'}<br>"
            f"Schools within 2 km: {r.schools}<br>"
            f"Nearest active monitor: {r.monitor_km:.1f} km")

for r in grid[grid.score > 0].itertuples():
    folium.Rectangle([[r.lat - 0.01, r.lon - 0.01], [r.lat + 0.01, r.lon + 0.01]],
                     stroke=False, fill=True, fill_color="red",
                     fill_opacity=min(0.1 + r.score, 0.8),
                     popup=describe(r)).add_to(m)

# Top 10, at least 4 km apart
top = []
for r in grid[grid.score > 0].sort_values("score", ascending=False).itertuples():
    far = all(np.hypot((r.lat - t.lat) * 111,
                       (r.lon - t.lon) * 111 * np.cos(np.radians(r.lat))) >= 4
              for t in top)
    if far:
        top.append(r)
    if len(top) == 10:
        break

for i, r in enumerate(top, 1):
    folium.Marker([r.lat, r.lon], tooltip=f"Priority {i}", popup=describe(r)).add_to(m)

for r in pd.read_csv("data/monitors_used.csv").itertuples():
    folium.CircleMarker([r.lat, r.lon], radius=8, color="blue", fill=True,
                        tooltip="Active monitor").add_to(m)

note = ("<div style='position:fixed;bottom:20px;left:10px;z-index:9999;"
        "background:white;color:black;padding:8px;max-width:260px;font-size:12px'>"
        "Darker red = higher priority for a monitor. This is a screening "
        "estimate, not a pollution measurement. Data: OpenStreetMap, OpenAQ, "
        "kiln map (see README).</div>")
m.get_root().html.add_child(folium.Element(note))
m.save("docs/index.html")

pd.DataFrame(top).drop(columns="Index", errors="ignore").to_csv("docs/top10.csv", index=False)

places = "\n".join(f"{i}. {r.lat:.3f}, {r.lon:.3f} ({r.schools} schools, "
                   f"nearest monitor {r.monitor_km:.1f} km)"
                   for i, r in enumerate(top, 1))
letter = ("To the Regional Officer, Pollution Control Board\n\n"
          "I request temporary air monitoring at these locations. A screening "
          "of public data shows nearby pollution sources and schools:\n\n"
          f"{places}\n\nThis is not a measurement of pollution.\n\n[Your name]\n")
with open("docs/letter.txt", "w") as f:
    f.write(letter)
print("Map saved to docs/index.html")