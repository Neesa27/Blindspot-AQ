import folium
import numpy as np
import pandas as pd
from config import BOX, CITY, CONTACT

grid = pd.read_csv("data/grid.csv")
centre = [(BOX["south"] + BOX["north"]) / 2, (BOX["west"] + BOX["east"]) / 2]
m = folium.Map(location=centre, zoom_start=11)

def describe(r):
    return (f"Kilns within 2 km: {r.kilns}<br>Industrial areas: {r.industry}<br>"
            f"Major road within 1 km: {'yes' if r.road else 'no'}<br>"
            f"Schools within 2 km: {r.schools}<br>"
            f"Hospitals within 2 km: {r.hospitals}<br>"
            f"Nearest active monitor: {r.monitor_km:.1f} km")

shades = ["#fcbba1", "#fc9272", "#fb6a4a", "#de2d26", "#99000d"]
red = grid[grid.score > 0].copy()
red["level"] = np.ceil(red.score.rank(pct=True) * 5).astype(int) - 1
for r in red.itertuples():
    folium.Rectangle([[r.lat - 0.01, r.lon - 0.01], [r.lat + 0.01, r.lon + 0.01]],
                     stroke=False, fill=True, fill_color=shades[r.level],
                     fill_opacity=0.65, popup=describe(r)).add_to(m)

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
    gmap = f"https://www.google.com/maps/search/?api=1&query={r.lat:.3f},{r.lon:.3f}"
    info = (f"<b>Priority {i}</b><br>{describe(r)}<br><br>"
            f"<a href='{gmap}' target='_blank'>Open in Google Maps</a>")
    folium.Marker([r.lat, r.lon], tooltip=f"Priority {i}",
                  popup=folium.Popup(info, max_width=250)).add_to(m)

for r in pd.read_csv("data/monitors_used.csv").itertuples():
    folium.CircleMarker([r.lat, r.lon], radius=8, color="blue", fill=True,
                        tooltip="Active monitor").add_to(m)

for r in pd.read_csv("data/hospitals.csv").itertuples():
    folium.CircleMarker([r.lat, r.lon], radius=4, color="green", fill=True,
                        tooltip="Hospital").add_to(m)
for r in pd.read_csv("data/schools.csv").itertuples():
    folium.CircleMarker([r.lat, r.lon], radius=4, color="purple", fill=True,
                        tooltip="School").add_to(m)
k = pd.read_csv("data/kilns_used.csv")
k = k[k.lat.between(BOX["south"], BOX["north"]) & k.lon.between(BOX["west"], BOX["east"])]
print(f"kilns on map: {len(k)}")
for r in k.itertuples():
    folium.CircleMarker([r.lat, r.lon], radius=3, color="black", fill=True,
                        tooltip="Kiln").add_to(m)

note = ("<div style='position:fixed;bottom:20px;left:10px;z-index:9999;"
        "background:white;color:black;padding:8px;max-width:260px;font-size:12px'>"
        "<b style='color:green'>&#9679;</b> Hospital<br>"
        "<b style='color:purple'>&#9679;</b> School<br>"
        "<b style='color:black'>&#9679;</b> Kiln<br>"
        "<b style='color:blue'>&#9675;</b> Active monitor<br>"
        "Blue pin: top 10 priority<br>"
        "Darker red = higher priority compared to other squares. This is a screening "
        "estimate, not a pollution measurement. Data: OpenStreetMap, OpenAQ, "
        "kiln map (see README).</div>")
m.get_root().html.add_child(folium.Element(note))
from urllib.parse import quote

EMAIL = CONTACT
subject = "Request for air quality monitoring"
body = ("To the Regional Officer,\n\n"
        f"I am concerned about air quality in {CITY}. \n\n"
        "My concern is [describe it]\n\n"
        "A screening map of public data suggests checking these places:\n"
        + "\n".join(f"{i}. https://www.google.com/maps/search/?api=1&query={r.lat:.3f},{r.lon:.3f}"
            for i, r in enumerate(top, 1))
        + "\n\nThis is not a pollution measurement. Please consider temporary "
          "monitoring.\n\n[Your name]\n[Your contact number]")
if "@" in EMAIL:
    link, label = f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(body)}", "Email your concern"
else:
    link, label = f"https://wa.me/{EMAIL}?text={quote(body)}", "WhatsApp your concern"

button = ("<div style='position:fixed;right:10px;top:50%;z-index:9999;"
          "background:white;color:black;padding:8px;text-align:center;font-size:12px'>"
          f"<a href='{link}' target='_blank' style='display:block;background:#b30000;"
          f"color:white;padding:10px;text-decoration:none;font-weight:bold'>{label}</a>"
          f"<div style='margin-top:6px'>{CITY}: {EMAIL}</div></div>")
m.get_root().html.add_child(folium.Element(button))
m.save("docs/index.html")

pd.DataFrame(top).drop(columns="Index", errors="ignore").to_csv("docs/top10.csv", index=False)

places = "\n".join(f"{i}. {r.lat:.3f}, {r.lon:.3f} ({r.schools} schools, {r.hospitals} hospitals, "
                   f"nearest monitor {r.monitor_km:.1f} km)"
                   for i, r in enumerate(top, 1))
letter = ("To the Regional Officer, Pollution Control Board\n\n"
          "I request temporary air monitoring at these locations. A screening "
          "of public data ranks them highly for nearby pollution sources and "
          "distance from a monitor, with schools and hospitals counted:\n\n"
          f"{places}\n\nThis is not a measurement of pollution.\n\n[Your name]\n")
with open("docs/letter.txt", "w") as f:
    f.write(letter)
print("Map saved to docs/index.html")