"""Rate updater for S.K. Jewellers (runs every hour in GitHub Actions).
Reads the Meerut gold rate from Goodreturns and rewrites rates.js.
If anything looks wrong, the old rates are kept."""
import datetime, html, re, sys, time, urllib.request

GOLD_URL = "https://www.goodreturns.in/gold-rates/meerut.html"
SILVER_URL = "https://www.shriramfinance.in/silver-rate-in-meerut"
UA = "Mozilla/5.0 (compatible; SKJewellersRates/1.0)"
RATES_FILE = "rates.js"
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
MONTHS = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]

def fetch(url):
    last = None
    for i in range(3):
        try:
            sep = "&" if "?" in url else "?"
            req = urllib.request.Request(url + sep + "nc=" + str(int(time.time())), headers={
                "User-Agent": UA, "Accept-Language": "en-IN,en;q=0.9",
                "Cache-Control": "no-cache", "Pragma": "no-cache"})
            raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
            t = re.sub(r"<[^>]+>", " ", t)
            return re.sub(r"\s+", " ", html.unescape(t))
        except Exception as e:
            last = e; time.sleep(5)
    raise RuntimeError("could not fetch %s: %s" % (url, last))

def num(s): return int(s.replace(",", ""))

def page_date(t):
    m = re.search(r"\b(\d{1,2}) (%s) (20\d\d)\b" % "|".join(MONTHS), t, re.I)
    if not m: return None
    return datetime.date(int(m.group(3)), MONTHS.index(m.group(2).lower()) + 1, int(m.group(1)))

def parse_gold(t):
    m = re.search(r"₹\s*([\d,]+)\s*per gram for 24 ?(?:karat|carat|k)", t, re.I)
    if m: return num(m.group(1)) * 10
    m = re.search(r"\b10\s+₹\s*([\d,]+)\s+₹\s*([\d,]+)\s+₹\s*([\d,]+)", t)
    if m: return num(m.group(1))
    return None

def parse_silver(t):
    for p in (r"1\s*kg silver price in Meerut is\s*₹\s*([\d,]+(?:\.\d+)?)", r"₹\s*([\d,]+(?:\.\d+)?)\*?\s*\(\s*1\s*kg\s*\)", r"\b1\s*kg\s*₹\s*([\d,]+(?:\.\d+)?)"):
        for m in re.finditer(p, t, re.I):
            v = int(float(m.group(1).replace(",", "")))
            if 50000 <= v <= 600000: return v
    return None

def silver_date(t):
    m = re.search(r"Updated on:?\s*(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]+),?\s+(20\d\d)", t)
    if not m or m.group(2).lower() not in MONTHS: return None
    return datetime.date(int(m.group(3)), MONTHS.index(m.group(2).lower()) + 1, int(m.group(1)))

def current():
    s = open(RATES_FILE).read()
    return (int(re.search(r"gold24:\s*(\d+)", s).group(1)), int(re.search(r"silver999:\s*(\d+)", s).group(1)))

def sane(new, old): return bool(new) and 0.7 * old <= new <= 1.3 * old

def fresh(t, d=None):
    """Reject an old saved copy of the page (page date more than 1 day behind today in India)."""
    d = d or page_date(t)
    today = datetime.datetime.now(IST).date()
    return d is None or (today - d).days <= 1

def main():
    g0, s0 = current(); g, s = g0, s0; problems = []; gold_ok = False
    try:
        t = fetch(GOLD_URL)
        v = parse_gold(t)
        if not fresh(t): problems.append("gold page looks old (date %s), ignored" % page_date(t))
        elif sane(v, g0): g = v; gold_ok = True
        else: problems.append("gold value not found or looks wrong: %s" % v)
    except Exception as e: problems.append("gold: %s" % e)
    try:
        t = fetch(SILVER_URL)
        v = parse_silver(t)
        if fresh(t, silver_date(t)) and sane(v, s0): s = v
        else: problems.append("silver value not found or looks wrong: %s" % v)
    except Exception as e: problems.append("silver: %s" % e)
    print("gold24 %s -> %s | silver999 %s -> %s" % (g0, g, s0, s))
    if gold_ok or (g, s) != (g0, s0):
        stamp = datetime.datetime.now(IST).strftime("%d %b %Y, %I:%M %p IST")
        open(RATES_FILE, "w").write(
            "// DAILY RATES - updated automatically from Goodreturns; you can also edit by hand.\n"
            "// gold24    = 24K gold price per 10 gm\n// silver999 = silver 999 price per 1 kg\n"
            "window.SK_RATES = { gold24: %d, silver999: %d, updated: \"%s\" };\n" % (g, s, stamp))
    for p in problems: print("::warning::" + p)
    sys.exit(1 if not gold_ok and (g, s) == (g0, s0) and len(problems) >= 2 else 0)

if __name__ == "__main__": main()
