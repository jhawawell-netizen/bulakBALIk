#!/usr/bin/env python3
"""Collect candidate Bali public-news items from Google News RSS into Supabase.
Items are stored as unverified leads; no allegation is treated as proven.
"""
import os, re, sys, html, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone, date
from email.utils import parsedate_to_datetime

SUPABASE_URL = os.environ["SUPABASE_URL"].rstrip("/")
SUPABASE_KEY = os.environ["SUPABASE_SERVICE_ROLE_KEY"]
FEEDS = [
    "Bali penipuan OR penggelapan OR pencurian OR rental motor",
    "Bali penipuan proyek konstruksi OR kontraktor OR pembayaran proyek",
    "Bali korupsi OR gratifikasi OR investasi bodong OR aset nominee",
]
HEADERS = {"User-Agent": "bulakBALIk-public-observation-bot/1.0"}
KEYWORDS = {
    "penipuan": ["penipuan", "tipu", "penipu", "fraud", "investasi bodong"],
    "penggelapan": ["penggelapan", "gelapkan", "digelapkan"],
    "pencurian/rental": ["curi", "pencurian", "penggelapan rental", "rental motor", "rental mobil"],
    "konstruksi/proyek": ["konstruksi", "kontraktor", "proyek", "pembayaran proyek"],
    "korupsi/penyalahgunaan aset": ["korupsi", "gratifikasi", "aset", "nominee"],
}

def clean(value):
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", html.unescape(value)).strip()

def classify(text):
    low = text.lower()
    for category, words in KEYWORDS.items():
        if any(w in low for w in words):
            return category
    return "lainnya"

def get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as response:
        return response.read()

def supabase_request(path, method="GET", payload=None):
    data = None if payload is None else __import__("json").dumps(payload, ensure_ascii=False).encode()
    req = urllib.request.Request(
        SUPABASE_URL + path, data=data, method=method,
        headers={"apikey": SUPABASE_KEY, "Authorization": "Bearer " + SUPABASE_KEY,
                 "Content-Type": "application/json", "Prefer": "return=minimal"}
    )
    with urllib.request.urlopen(req, timeout=25) as response:
        return response.read()

def main():
    inserted = skipped = errors = 0
    for query in FEEDS:
        rss_url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({
            "q": query, "hl": "id", "gl": "ID", "ceid": "ID:id"
        })
        try:
            root = ET.fromstring(get(rss_url))
        except Exception as exc:
            print("FEED_ERROR", query, str(exc), file=sys.stderr)
            errors += 1
            continue
        for item in root.findall(".//item"):
            title = clean(item.findtext("title"))
            link = (item.findtext("link") or "").strip()
            description = clean(item.findtext("description"))
            pub_raw = item.findtext("pubDate") or ""
            if not title or not link:
                continue
            try:
                pub_dt = parsedate_to_datetime(pub_raw).astimezone(timezone.utc)
                pub_date = pub_dt.date()
            except Exception:
                pub_dt, pub_date = None, None
            today = datetime.now(timezone.utc).date()
            age = (today - pub_date).days if pub_date else 999
            period = ("hari_ini" if age == 0 else "kemarin" if age == 1 else
                      "pekan_lalu" if age <= 7 else "bulan_lalu" if age <= 31 else
                      "setahun_lalu" if age <= 365 else "arsip_lain")
            publisher = "Google News RSS"
            if " - " in title:
                title, publisher = title.rsplit(" - ", 1)
            try:
                # Idempotency check: avoid inserting the same source URL twice.
                check = "/rest/v1/news_archive?select=id&url=eq." + urllib.parse.quote(link, safe="")
                exists = supabase_request(check)
                if exists and exists != b"[]":
                    skipped += 1
                    continue
                category = classify(title + " " + description)
                record = {
                    "headline": title[:500],
                    "publisher": publisher[:200],
                    "source_platform": "website",
                    "content_format": "artikel",
                    "url": link,
                    "published_at": pub_date.isoformat() if pub_date else None,
                    "region": None,
                    "coverage_period": period,
                    "summary": (description or "Ringkasan belum tersedia.")[:4000],
                    "evidentiary_note": "Ditemukan melalui pencarian Google News RSS bertema Bali. Lokasi kejadian dan isi artikel belum diperiksa manusia; perlakukan sebagai petunjuk awal, bukan fakta terverifikasi.",
                    "observation_type": "pengamatan_media_otomatis",
                    "editorial_status": "belum_diperiksa",
                    "topic_category": category,
                    "region_scope": "lokasi_peristiwa_belum_dipastikan",
                    "source_class": "media",
                    "observation_quality": "sinyal_awal",
                    "observation_scope": "publik",
                    "corroboration_count": 0,
                    "observation_method": "Pengumpulan otomatis Google News RSS; wajib ditinjau sebelum dipakai sebagai temuan."
                }
                supabase_request("/rest/v1/news_archive", "POST", record)
                inserted += 1
            except Exception as exc:
                print("ITEM_ERROR", link, str(exc), file=sys.stderr)
                errors += 1
    print(f"inserted={inserted} skipped_duplicates={skipped} errors={errors}")
    if errors and inserted == 0:
        sys.exit(1)

if __name__ == "__main__":
    main()
