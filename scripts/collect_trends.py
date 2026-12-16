"""Ambil data Google Trends Indonesia (D1) dan simpan mentah ke data/raw/trends/.

Setiap grup maksimal 5 kata kunci (batas Google Trends); nilai 0–100 relatif di dalam grup.
File yang sudah ada dilewati, jadi script aman dijalankan ulang setelah kena rate limit (429).
"""
import time
from pathlib import Path

from pytrends.exceptions import TooManyRequestsError
from pytrends.request import TrendReq

OUT = Path(__file__).resolve().parent.parent / "data" / "raw" / "trends"
OUT.mkdir(parents=True, exist_ok=True)
TIMEFRAME = "2019-01-01 2026-11-30"

GROUPS = {
    "kategori": ["sepatu lari", "sepatu running", "sneakers", "sepatu kerja", "sepatu olahraga"],
    "brand": ["sepatu adidas", "sepatu nike", "sepatu ardiles", "sepatu ortuseight", "sepatu 910"],
    "keluhan": ["sepatu bau", "kaki bau", "kaki berkeringat", "sepatu jamur", "sepatu panas"],
    "fitur": ["sepatu adem", "sepatu ringan", "sepatu empuk", "sepatu awet", "sepatu nyaman"],
}
RELATED = ["sepatu lari", "sneakers", "sepatu kerja"]


def with_retry(fn, tries=4, wait=60):
    for i in range(tries):
        try:
            return fn()
        except TooManyRequestsError:
            print(f"  429, tunggu {wait * (i + 1)} detik")
            time.sleep(wait * (i + 1))
    raise RuntimeError("masih 429 setelah beberapa percobaan")


def main():
    py = TrendReq(hl="id-ID", tz=-420, timeout=(10, 30))

    def fetch_iot(kws):
        py.build_payload(kws, timeframe=TIMEFRAME, geo="ID")
        return py.interest_over_time()

    def fetch_region(kws):
        py.build_payload(kws, timeframe=TIMEFRAME, geo="ID")
        return py.interest_by_region(resolution="REGION", inc_low_vol=True)

    def fetch_related(kw):
        py.build_payload([kw], timeframe=TIMEFRAME, geo="ID")
        return py.related_queries()[kw]

    for name, kws in GROUPS.items():
        path = OUT / f"iot_{name}.csv"
        if path.exists():
            continue
        with_retry(lambda: fetch_iot(kws)).to_csv(path)
        print(name)
        time.sleep(10)

    path = OUT / "region_kategori.csv"
    if not path.exists():
        with_retry(lambda: fetch_region(GROUPS["kategori"])).to_csv(path)
        time.sleep(10)

    for kw in RELATED:
        stem = f"related_{kw.replace(' ', '_')}"
        if (OUT / f"{stem}_top.csv").exists():
            continue
        rel = with_retry(lambda: fetch_related(kw))
        for kind in ("top", "rising"):
            if rel.get(kind) is not None:
                rel[kind].to_csv(OUT / f"{stem}_{kind}.csv", index=False)
        print("related", kw)
        time.sleep(20)


if __name__ == "__main__":
    main()
