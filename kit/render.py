"""Rend une story HTML en JPG 1080x1920.
Usage : python3 render.py chemin/story.html sortie.jpg
La page HTML doit être à côté de brand.css, logo-plat.svg et fonts/ (copie le kit à côté)."""
import sys, pathlib
from playwright.sync_api import sync_playwright
src, out = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width":1080,"height":1920}, device_scale_factor=1)
    pg.goto(src.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
    pg.screenshot(path=out, type="jpeg", quality=92); b.close()
print("ok", out)
