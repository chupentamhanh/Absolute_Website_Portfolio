#!/usr/bin/env python3
"""QA sweep nhanh: 15 trang × 3 khổ. Chỉ đo 404 / tràn ngang / lỗi JS.
Video gốc được chặn ở đây (nặng) — kiểm riêng bằng tools/qa_video.py.
"""
import glob, os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8000"
pages = ["/index.html", "/projects.html", "/cv.html"] + [
    "/du-an/" + os.path.basename(p) for p in sorted(glob.glob("/home/user/site/du-an/*.html"))
]
VIEWPORTS = [(1440, 900), (1024, 768), (390, 844)]

bad404, overflow, jserr = [], [], []

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for path in pages:
        for (w, h) in VIEWPORTS:
            ctx = br.new_context(viewport={"width": w, "height": h})
            pg = ctx.new_page()
            pg.route("**/assets/video/**", lambda route: route.abort())
            miss, errs = [], []
            pg.on("response", lambda r: miss.append(r.url) if r.status >= 400 else None)
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(BASE + path, wait_until="load")
            pg.wait_for_timeout(400)
            pg.evaluate("""async () => { const H = document.body.scrollHeight;
                for (let y = 0; y < H; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 25)); }
                window.scrollTo(0, 0); }""")
            pg.wait_for_timeout(400)
            ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            key = f"{path} @{w}"
            if miss:
                bad404.append((key, miss[:3]))
            if ov > 1:
                overflow.append((key, ov))
            # lỗi console do video bị chặn là chủ ý → lọc
            real = [e for e in errs if "ERR_" not in e and "Failed to load resource" not in e]
            if real:
                jserr.append((key, real[:3]))
            ctx.close()
    br.close()

print(f"pages={len(pages)} loads={len(pages)*len(VIEWPORTS)}")
print(f"404/requestfail: {len(bad404)}")
for k, v in bad404:
    print("   ", k, v)
print(f"overflow: {len(overflow)}")
for k, v in overflow:
    print("   ", k, v)
print(f"js errors: {len(jserr)}")
for k, v in jserr:
    print("   ", k, v)
