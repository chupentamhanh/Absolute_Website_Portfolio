#!/usr/bin/env python3
"""Xuất CV ra PDF A4 từ cv.html (dùng @page trong styles.css). Phải đúng 3 trang."""
import re, sys
from playwright.sync_api import sync_playwright

SRC = "http://127.0.0.1:8000/cv.html"
DST = "/home/user/site/assets/cv-phan-thanh-tu.pdf"

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 1440, "height": 1000})
    pg.goto(SRC, wait_until="load")
    pg.wait_for_timeout(1200)
    pg.emulate_media(media="print")
    pg.wait_for_timeout(400)
    pg.pdf(path=DST, format="A4", print_background=True, prefer_css_page_size=True)
    br.close()

data = open(DST, "rb").read()
pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
print(f"CV PDF: {pages} trang, {len(data)//1024} KB")
sys.exit(0 if pages == 3 else 1)
