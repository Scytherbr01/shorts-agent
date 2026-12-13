"""Read the latest Shorts of every channel in brain/channels.json and print outliers as JSON.
Usage: python3 -I tools/research.py brain/channels.json > /tmp/research.json"""
import sys, re, json, statistics, urllib.request

def views(s):
    m = re.search(r'([\d.]+)\s*([KMB]?)', s.replace(',', ''))
    return float(m.group(1)) * {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9}[m.group(2)] if m else None

def channel(handle):
    req = urllib.request.Request(f"https://www.youtube.com/@{handle}/shorts",
                                 headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US"})
    t = urllib.request.urlopen(req, timeout=30).read().decode()
    rows = []
    # Current layout: one shortsLockupViewModel per Short, with
    # accessibilityText "TITLE, 35 thousand views - play Short".
    for chunk in t.split('"shortsLockupViewModel":{"entityId":"shorts-shelf-item-')[1:]:
        vid = chunk[:11]
        m = re.search(r'"accessibilityText":"((?:[^"\\]|\\.)*?), ([\d.,]+)\s*(thousand|million|billion)? views? - play Short"', chunk[:6000])
        if not m:
            continue
        mult = {None: 1, "thousand": 1e3, "million": 1e6, "billion": 1e9}[m.group(3)]
        rows.append({"title": json.loads(f'"{m.group(1)}"'), "views": float(m.group(2).replace(',', '')) * mult,
                     "url": f"https://youtube.com/shorts/{vid}"})
    if not rows:  # older layout
        titles = re.findall(r'"overlayMetadata":\{"primaryText":\{"content":"(.*?)"\}', t)
        vs = [views(v) for v in re.findall(r'"secondaryText":\{"content":"([^"]*?) views?"', t)]
        ids = list(dict.fromkeys(re.findall(r'"reelWatchEndpoint":\{"videoId":"([\w-]{11})"', t)))
        rows = [{"title": json.loads(f'"{a}"'), "views": b, "url": f"https://youtube.com/shorts/{c}" if c else None}
                for a, b, c in zip(titles, vs, ids + [None] * len(titles)) if b]
    return rows

out = []
for ch in json.load(open(sys.argv[1])):
    h = ch["handle"]
    try:
        rows = channel(h)
    except Exception as e:
        out.append({"handle": h, "error": str(e)}); continue
    if not rows:
        out.append({"handle": h, "error": "no shorts found"}); continue
    med = statistics.median(r["views"] for r in rows) or 1
    for r in rows: r["multiple"] = round(r["views"] / med, 1)
    outl = [r for r in rows if r["multiple"] >= 10] or sorted(rows, key=lambda r: -r["views"])[:2]
    out.append({"handle": h, "median_views": int(med), "shorts_read": len(rows), "outliers": outl})
print(json.dumps(out, indent=1, ensure_ascii=False))
