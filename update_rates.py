"""Daily rate updater for S.K. Jewellers (runs in GitHub Actions).
Reads the Meerut gold rate (and silver rate if found) from Goodreturns and rewrites rates.js.
If anything looks wrong, the old rates are kept."""
import html, re, sys, time, urllib.request

GOLD_URL = "https://www.goodreturns.in/gold-rates/meerut.html"
SILVER_URL = "https://www.goodreturns.in/silver-rates/meerut.html"
UA = "Mozilla/5.0 (compatible; SKJewellersRates/1.0)"
RATES_FILE = "rates.js"

def fetch(url):
    last = None
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-IN,en;q=0.9"})
            raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
            t = re.sub(r"<[^>]+>", " ", t)
            return re.sub(r"\s+", " ", html.unescape(t))
        except Exception as e:
            last = e; time.sleep(5)
    raise RuntimeError("could not fetch %s: %s" % (url, last))

def num(s): return int(s.replace(",", ""))

def parse_gold(t):
    m = re.search(r"₹\s*([\d,]+)\s*per gram for 24 ?(?:karat|carat|k)", t, re.I)
    if m: return num(m.group(1)) * 10
    m = re.search(r"\b10\s+₹\s*([\d,]+)\s+₹\s*([\d,]+)\s+₹\s*([\d,]+)", t)
    if m: return num(m.group(1))
    return None

def parse_silver(t):
    for p in (r"\b1\s*kg\s*₹\s*([\d,]+)", r"1000\s*(?:gram|gm|g)\w*\s*₹\s*([\d,]+)", r"₹\s*([\d,]+)\s*(?:/|per)\s*kg"):
        for m in re.finditer(p, t, re.I):
            v = num(m.group(1))
            if 50000 <= v <= 600000: return v
    return None

def current():
    s = open(RATES_FILE).read()
    return (int(re.search(r"gold24:\s*(\d+)", s).group(1)), int(re.search(r"silver999:\s*(\d+)", s).group(1)))

def sane(new, old): return new and 0.7 * old <= new <= 1.3 * old

def main():
    g0, s0 = current(); g, s = g0, s0; problems = []
    try:
        v = parse_gold(fetch(GOLD_URL))
        if sane(v, g0): g = v
        else: problems.append("gold value not found or looks wrong: %s" % v)
    except Exception as e: problems.append("gold: %s" % e)
    try:
        v = parse_silver(fetch(SILVER_URL))
        if sane(v, s0): s = v
        else: problems.append("silver value not found or looks wrong: %s" % v)
    except Exception as e: problems.append("silver: %s" % e)
    print("gold24 %s -> %s | silver999 %s -> %s" % (g0, g, s0, s))
    if (g, s) != (g0, s0):
        open(RATES_FILE, "w").write(
            "// DAILY RATES - updated automatically from Goodreturns; you can also edit by hand.\n"
            "// gold24    = 24K gold price per 10 gm\n// silver999 = silver 999 price per 1 kg\n"
            "window.SK_RATES = { gold24: %d, silver999: %d };\n" % (g, s))
    for p in problems: print("::warning::" + p)
    sys.exit(1 if problems and (g, s) == (g0, s0) and len(problems) == 2 else 0)

if __name__ == "__main__": main()
