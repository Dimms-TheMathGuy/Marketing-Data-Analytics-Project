"""Ambil halaman produk sepatu Ardiles (publik) untuk harga, jumlah terjual, rating, dan deskripsi.

Langkah:
1. Halaman kategori (running pria, lifestyle pria, wanita) dibuka per halaman (?page=N)
   sampai tidak ada produk baru; disimpan ke data/raw/catalog/ardiles_cat_<id>_p<N>.html
2. Setiap URL produk sepatu diunduh ke data/raw/catalog/ardiles_products/<id>.html
Jeda 1 detik antar permintaan.
"""
import re
import time
from pathlib import Path

import requests

RAW = Path(__file__).resolve().parent.parent / "data" / "raw" / "catalog"
OUT = RAW / "ardiles_products"
OUT.mkdir(exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (student market research)"}
CATEGORIES = ["38196/men's-running", "38149/men's-lifestyle", "38142/women's"]
NON_SHOE = re.compile(r"jersey|short|t-shirt|t__shirt|tee|sleeveless|pants|jacket|socks|bag|cap|hoodie|bra|legging|kaos|celana|topi|tas", re.I)
LINK = re.compile(r'href="/(products/\d+/[^"]+)"')


def get(url):
    r = requests.get(url, headers=UA, timeout=30)
    time.sleep(1)
    return r.text if r.ok else ""


urls = set()
for cat in CATEGORIES:
    cid = cat.split("/")[0]
    for page in range(1, 15):
        path = RAW / f"ardiles_cat_{cid}_p{page}.html"
        html = path.read_text() if path.exists() else get(f"https://www.ardiles.co.id/categories/{cat}?page={page}")
        found = {"https://www.ardiles.co.id/" + p for p in LINK.findall(html)}
        if not found or found <= urls:
            break
        path.write_text(html)
        urls |= found
shoes = sorted(u for u in urls if not NON_SHOE.search(u))
print(len(urls), "produk,", len(shoes), "sepatu")

for u in shoes:
    pid = re.search(r"/products/(\d+)/", u).group(1)
    path = OUT / f"{pid}.html"
    if not path.exists():
        html = get(u)
        if html:
            path.write_text(html)
print("halaman produk tersimpan:", len(list(OUT.glob("*.html"))))
