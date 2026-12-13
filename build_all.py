import os, shutil, subprocess, sys, time
from pathlib import Path
from config import CITIES

for city in CITIES:
    print(f"--- {city} ---")
    env = dict(os.environ, CITY=city)
    try:
        for script in ["fetch.py", "score.py", "make_map.py"]:
            subprocess.run([sys.executable, script], env=env, check=True)
    except subprocess.CalledProcessError:
        print(f"{city} failed, skipping")
        continue
    folder = Path("docs") / city.lower()
    folder.mkdir(exist_ok=True)
    for name in ["index.html", "top10.csv", "letter.txt"]:
        shutil.copy(Path("docs") / name, folder / name)
    time.sleep(60)  # be gentle with the free map server

links = "".join(f"<li><a href='{c.lower()}/index.html'>{c}</a></li>"
                for c in CITIES if (Path("docs") / c.lower() / "index.html").exists())
Path("docs/index.html").write_text(
    "<meta name='viewport' content='width=device-width, initial-scale=1'>"
    f"<h1>Blindspot map</h1><p>Choose a city:</p><ul>{links}</ul>", encoding="utf-8")
print("Menu saved to docs/index.html")