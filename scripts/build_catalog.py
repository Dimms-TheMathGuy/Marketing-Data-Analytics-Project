"""Bangun dataset katalog pesaing D2 dari data mentah hasil scraping.

Sumber (semua halaman publik, diambil Desember 2026):
- Nike Indonesia   : nike.com/id (running + lifestyle), markdown via Firecrawl
- adidas Indonesia : adidas.co.id (running hal. 1-2 + sportswear), JSON-LD dari raw HTML via Firecrawl
- Reebok Indonesia : reebok.id/products.json (Shopify publik)
- 910 Nineten      : 910.id/products.json (Shopify publik)
- Ardiles          : ardiles.co.id halaman produk (harga, terjual, rating, deskripsi)

Output: data/processed/catalog.csv, satu baris per SKU (model x warna).
Kolom fitur yang tidak tertulis di deskripsi (Nike/adidas listing tidak memuat deskripsi) diisi
dengan aturan berbasis nama lini produk; asalnya dicatat di kolom `feature_source`.
"""
import html as htmlmod
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "catalog"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)
SCRAPED = "2026-12-15"


def strip_html(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s or "", flags=re.S)
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def rp(s):
    return float(re.sub(r"[^\d]", "", s)) if s else np.nan


# ---------------------------------------------------------------- Nike
def parse_nike(fname, page):
    md = json.load(open(RAW / fname))["markdown"]
    rows = []
    for b in re.split(r"\n(?=\[(?:Nike|Jordan|Air Jordan)[^\]]*\]\(https://www\.nike\.com/id/t/)", md):
        m = re.match(r"\[([^\]]+)\]\((https://www\.nike\.com/id/t/[^)]+)\)", b)
        prices = [rp(p) for p in re.findall(r"Rp\s?([\d.]+)", b)]
        if not m or not prices:
            continue
        lines = [l.strip() for l in b.split("\n") if l.strip() and not l.startswith("[")]
        lines = [l for l in lines if not l.startswith("Rp") and "% off" not in l.lower()]
        badges = {"Promo Exclusion", "Bestseller", "Just In", "Sustainable Materials", "Coming Soon", "Member Exclusive", "Sold Out"}
        txt = [l for l in lines if l not in badges]
        subtitle = txt[1] if len(txt) > 1 else ""
        rows.append({"brand": "Nike", "title": m.group(1), "subtitle": subtitle, "url": m.group(2).split("?")[0],
                     "price": min(prices), "compare_price": max(prices) if len(prices) > 1 else np.nan,
                     "rating": np.nan, "review_count": np.nan, "sold": np.nan, "description": "",
                     "source_page": page, "is_bestseller": "Bestseller" in b})
    return rows


# ---------------------------------------------------------------- adidas
def parse_adidas(fname, page):
    h = json.load(open(RAW / fname))["rawHtml"]
    rows = []
    for blk in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try:
            d = json.loads(blk)
        except json.JSONDecodeError:
            continue
        for g in d.get("@graph", [d]):
            if g.get("@type") != "ItemList":
                continue
            for el in g["itemListElement"]:
                it = el["item"]
                ar = it.get("aggregateRating") or {}
                rows.append({"brand": "adidas", "title": it["name"], "subtitle": "", "url": it["url"],
                             "price": float(it["offers"]["price"]), "compare_price": np.nan,
                             "rating": ar.get("ratingValue", np.nan), "review_count": ar.get("reviewCount", np.nan),
                             "sold": np.nan, "description": it.get("description") or "", "source_page": page,
                             "is_bestseller": False})
    # subtitle kartu produk (mis. "Men Performance", "Sportswear")
    subs = dict(re.findall(r'href="(https://www\.adidas\.co\.id/[^"]+\.html)".{0,3000}?product-card-subtitle"[^>]*>([^<]+)<', h, re.S))
    for r in rows:
        r["subtitle"] = subs.get(r["url"], "")
    return rows


# ---------------------------------------------------------------- Shopify (Reebok, 910)
def parse_shopify(prefix, brand):
    rows = []
    for f in sorted(RAW.glob(f"{prefix}_p*.json")):
        for p in json.load(open(f))["products"]:
            ptype = (p.get("product_type") or "").lower()
            tags = " ".join(p.get("tags") or []).lower()
            if not (ptype in ("shoes", "sepatu") or "footwear" in tags or (brand == "Reebok" and "shoe" in p["title"].lower())):
                continue
            prices = [float(v["price"]) for v in p["variants"] if v.get("price")]
            cmp_ = [float(v["compare_at_price"]) for v in p["variants"] if v.get("compare_at_price")]
            base = "https://www.reebok.id" if brand == "Reebok" else "https://910.id"
            rows.append({"brand": brand, "title": p["title"], "subtitle": f"{p.get('product_type', '')} {tags}".strip(),
                         "url": f"{base}/products/{p['handle']}", "price": min(prices) if prices else np.nan,
                         "compare_price": max(cmp_) if cmp_ and max(cmp_) > min(prices) else np.nan,
                         "rating": np.nan, "review_count": np.nan, "sold": np.nan,
                         "description": strip_html(p.get("body_html")), "source_page": f"{prefix}/products.json",
                         "is_bestseller": "best" in tags})
    return rows


# ---------------------------------------------------------------- Ardiles
def parse_ardiles():
    rows = []
    for f in sorted((RAW / "ardiles_products").glob("*.html")):
        h = f.read_text()
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
        title = strip_html(h1.group(1)) if h1 else re.sub(r" - Ardiles Official Website.*$", "", strip_html(re.search(r"<title>(.*?)</title>", h, re.S).group(1)))
        price = re.search(r'"price":(\d+)', h)
        sold = re.search(r"\|</span>\s*([\d.,]+)\s*Sold", h)
        rat = re.search(r'<div class="ml-1 shrink-0">([\d.]+)\s*<!--\[-->\((\d+)\)', h)
        text = strip_html(h)
        i = text.find("Shipped within 24 hours")
        desc = text[i:i + 2500] if i >= 0 else text[:2500]
        cmp_ = re.findall(r"line-through[^>]*>\s*Rp\s?([\d,]+)", h)
        rows.append({"brand": "Ardiles", "title": title, "subtitle": "", "url": f"https://www.ardiles.co.id/products/{f.stem}",
                     "price": float(price.group(1)) if price else np.nan,
                     "compare_price": rp(cmp_[0]) if cmp_ else np.nan,
                     "rating": float(rat.group(1)) if rat else np.nan, "review_count": float(rat.group(2)) if rat else 0.0,
                     "sold": float(sold.group(1).replace(",", "").replace(".", "")) if sold else 0.0,
                     "description": desc, "source_page": "ardiles.co.id/products", "is_bestseller": False})
    return rows


rows = (parse_nike("nike_id_running.json", "nike.com/id running") + parse_nike("nike_id_lifestyle.json", "nike.com/id lifestyle")
        + parse_adidas("adidas_id_running_raw.json", "adidas.co.id running p1") + parse_adidas("adidas_id_running_raw_p2.json", "adidas.co.id running p2")
        + parse_adidas("adidas_id_sportswear_raw.json", "adidas.co.id sportswear")
        + parse_shopify("www.reebok.id", "Reebok") + parse_shopify("910.id", "910 Nineten") + parse_ardiles())
df = pd.DataFrame(rows).drop_duplicates("url")
df["scraped_at"] = SCRAPED

# ---------------------------------------------------------------- segmen & gender
text = (df.title + " " + df.subtitle + " " + df.source_page).str.lower()
KIDS = r"\bkid|younger|older|baby|toddler|infant|\banak|junior|\bjr\b|\bgs\b|\bps\b|\btd\b|preschool|grade school"
EXCLUDE = r"basket|football|soccer|futsal|sepak bola|golf|tennis|badminton|hiking|hike|sandal|slide|slipper|flip|boot|mule|clog|wrestling|volley|skate|bola"
df = df[~text.str.contains(KIDS) & ~text.str.contains(EXCLUDE)].copy()
text = (df.title + " " + df.subtitle + " " + df.source_page).str.lower()


def segment(t):
    if re.search(r"trail", t):
        return "trail running"
    if re.search(r"racing|race|carbon|karbon|adios pro|alphafly|vaporfly|plate", t):
        return "racing"
    if re.search(r"train|gym|nano|metcon|flip charge|nfx|hiit|workout", t):
        return "training"
    if re.search(r"run|lari|pegasus|vomero|invincible|adizero|ultraboost|supernova|duramo|runfalcon|galaxy|haze|geist|aurorun|floatride|energen|zig|drive|nfinity", t):
        return "running"
    return "lifestyle"


df["segment"] = text.map(segment)
df["gender"] = np.select([text.str.contains(r"women|wanita|\bw\b|womens|perempuan"), text.str.contains(r"\bmen\b|men's|mens|pria|\bm\b")],
                         ["wanita", "pria"], "unisex")
df["model"] = (df.title.str.replace(r"\|.*$", "", regex=True)
               .str.replace(r"(?i)\b(men'?s|women'?s|shoes?|sepatu|running|lifestyle|training|new color)\b", "", regex=True)
               .str.replace(r"\s+", " ", regex=True).str.strip())
df["discount_pct"] = ((df.compare_price - df.price) / df.compare_price * 100).round(1)

# ---------------------------------------------------------------- fitur material dari deskripsi
FEAT = {
    "upper_mesh":      r"mesh|knit|jaring|engineered|flyknit|primeknit|fitknit|woven|textile|tekstil",
    "upper_leather":   r"leather|kulit|suede|nubuck",
    "foam_premium":    r"zoomx|zoom ?x|reactx|\breact\b|boost|dreamstrike|lightstrike pro|supercritical|pebax|floatride energy|nf boom|nitrogen|peba|zoom air|tpu foam|etpu",
    "carbon_plate":    r"carbon|karbon|carbitex|energyrods",
    "breathable":      r"breath|ventil|sirkulasi udara|airflow|air flow|perforat|berlubang|sejuk|adem|cool",
    "lightweight":     r"ringan|lightweight|\blight\b|feather",
    "cushioning":      r"empuk|cushion|bantalan|peredam|shock|responsif|responsive",
    "durable_outsole": r"rubber|karet|continental|adiwear|durable|awet|anti ?slip|grip|traksi|traction",
    "anti_odor":       r"anti ?bau|antibakteri|anti-?bacterial|antimicrobial|odou?r|ortholite",
    "water_resistant": r"waterproof|water resist|tahan air|quick ?dry|cepat kering|water repellent",
}
desc = (df.title + " " + df.description).str.lower()
has_desc = df.description.str.len() > 80
for k, pat in FEAT.items():
    df[k] = np.where(has_desc, desc.str.contains(pat).astype(float), np.nan)

# Imputasi berbasis aturan untuk listing tanpa deskripsi (Nike, adidas):
# pengetahuan publik tentang lini produk (teknologi foam dan upper yang diumumkan brand).
RULES = [
    (r"alphafly|vaporfly|adios pro|evo sl|adizero pro|prime x", {"foam_premium": 1, "carbon_plate": 1, "upper_mesh": 1, "lightweight": 1, "breathable": 1}),
    (r"invincible|vomero|pegasus plus|zoomx|ultraboost|adistar|supernova|boston|takumi|evo|pegasus premium", {"foam_premium": 1, "upper_mesh": 1, "cushioning": 1, "breathable": 1}),
    (r"pegasus|structure|winflo|infinity|adizero sl|sl 2|response", {"foam_premium": 1, "upper_mesh": 1, "cushioning": 1, "breathable": 1}),
    (r"revolution|downshifter|run swift|journey|quest|interact|winflo|duramo|runfalcon|galaxy|cloudfoam|runblaze|questar|ultrarun|response runner|lite racer", {"foam_premium": 0, "upper_mesh": 1, "cushioning": 1, "breathable": 1, "lightweight": 1}),
    (r"air max|air force|dunk|cortez|blazer|killshot|court|v2k|p-6000|samba|gazelle|campus|superstar|stan smith|forum|handball|spezial|sl 72|country|taekwondo", {"foam_premium": 0, "upper_leather": 1, "upper_mesh": 0, "durable_outsole": 1}),
]
df["feature_source"] = np.where(has_desc, "deskripsi produk", "tidak ada deskripsi")
for i in df.index[~has_desc]:
    t = df.at[i, "title"].lower()
    for pat, vals in RULES:
        if re.search(pat, t):
            for k, v in vals.items():
                df.at[i, k] = v
            df.at[i, "feature_source"] = "imputasi aturan lini produk"
            break
# Fitur yang masih kosong setelah aturan: diisi modus per brand x segmen dari baris yang sudah terisi
filled = df.feature_source.ne("tidak ada deskripsi")
for k in FEAT:
    mode = df[filled].groupby(["brand", "segment"])[k].agg(lambda s: s.dropna().mode().iloc[0] if s.notna().any() else np.nan)
    seg_mode = df[filled].groupby("segment")[k].agg(lambda s: s.dropna().mode().iloc[0] if s.notna().any() else 0)
    miss = df[k].isna()
    df.loc[miss, k] = [mode.get((b, s), np.nan) if not pd.isna(mode.get((b, s), np.nan)) else seg_mode.get(s, 0)
                       for b, s in zip(df.brand[miss], df.segment[miss])]
df.loc[df.feature_source == "tidak ada deskripsi", "feature_source"] = "imputasi modus brand x segmen"
df["is_synthetic_features"] = df.feature_source.ne("deskripsi produk")

df["price_tier"] = pd.cut(df.price, [0, 300_000, 500_000, 750_000, 1_000_000, 1_500_000, 2_000_000, 3_000_000, np.inf],
                          labels=["<300rb", "300-500rb", "500-750rb", "750rb-1jt", "1-1,5jt", "1,5-2jt", "2-3jt", ">3jt"])
cols = ["brand", "model", "title", "segment", "gender", "price", "compare_price", "discount_pct", "price_tier", "rating",
        "review_count", "sold", "is_bestseller", *FEAT, "feature_source", "is_synthetic_features", "description", "url",
        "source_page", "scraped_at"]
df = df[cols].reset_index(drop=True)
df.to_csv(OUT / "catalog.csv", index=False)
print(df.groupby(["brand", "segment"]).size().unstack(fill_value=0))
print(df.groupby("brand").price.agg(["count", "min", "median", "max"]))
print(df.feature_source.value_counts())
