import os

def box(south, west, north, east):
    return {"south": south, "west": west, "north": north, "east": east}

CITIES = {
    "Kanpur":    {"box": box(26.30, 80.20, 26.60, 80.50), "contact": "rokanpur@uppcb.in"},
    "Lucknow":   {"box": box(26.70, 80.80, 27.00, 81.10), "contact": "rolucknow@uppcb.in"},
    "Varanasi":  {"box": box(25.17, 82.85, 25.47, 83.15), "contact": "rovaranasi@uppcb.in"},
    "Prayagraj": {"box": box(25.30, 81.70, 25.60, 82.00), "contact": "roprayagraj@uppcb.in"},
    "Agra":      {"box": box(27.03, 77.85, 27.33, 78.15), "contact": "roagra@uppcb.in"},
}

CITY = os.environ.get("CITY", "Kanpur")
BOX = CITIES[CITY]["box"]
CONTACT = CITIES[CITY]["contact"]