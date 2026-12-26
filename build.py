import os, json, base64

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE, "assets")
TEMPLATE = os.path.join(BASE, "src", "template.html")
OUT_HTML = os.path.join(BASE, "index.html")

ASSET_NAMES = [
    # V2 verified assets (8)
    "car-rear",
    "player-car-uphill",
    "player-car-downhill",
    "player-car-turn-right",
    "player-car-turn-slight",
    "traffic-car",
    "palm-tall",
    "palm-lean",
    "bougainvillea",
    "pool-villa",
    "skyline-strip",
    "skyline-windows",
    # V3 new assets (11)
    "resort-hotel",
    "beach-umbrella",
    "lifeguard-tower",
    "sailboat",
    "bridge-arch",
    "flowers-lavender",
    "flowers-yellow",
    "retro-sign",
    "traffic-car-coral",
    "skyline-resort",
    "skyline-resort-windows",
    # V3.1 diversity assets (6)
    "palm-curved",
    "palm-fan-tall",
    "coastal-tree-cluster",
    "ocean-yacht",
    "ocean-windsurfer",
    "ocean-lighthouse",
]

embedded = {}
for name in ASSET_NAMES:
    p = os.path.join(ASSETS_DIR, f"{name}.webp")
    with open(p, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    embedded[name] = f"data:image/webp;base64,{b64}"

with open(TEMPLATE, "r", encoding="utf-8") as f:
    html = f.read()

payload = "window.__V3_ASSETS__ = " + json.dumps(embedded) + ";"
assert "/*__EMBEDDED_ASSETS__*/" in html, "Placeholder missing!"
out = html.replace("/*__EMBEDDED_ASSETS__*/", payload)

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(out)

sz = os.path.getsize(OUT_HTML)
print(f"Built {OUT_HTML}: {sz} bytes ({sz/1024:.1f} KB), {len(ASSET_NAMES)} embedded WebP assets")
