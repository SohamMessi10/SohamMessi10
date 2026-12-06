"""Generate an SVG contribution skyline using only GitHub aggregate day counts."""
import argparse
import calendar
import datetime as dt
import html
import json
import os
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TARGET_DIR = ROOT / "cards"
THEMES = {
  "dark": {
    "#211813": "#11161D",
    "#110f0e": "#0D1117",
    "#574033": "#242C37",
    "#493326": "#242C37",
    "#e2a47c": "#8B949E",
    "#f3ddc6": "#F0F6FC",
    "#c8b3a0": "#8B949E",
    "#35271f": "#202832",
    "#251d18": "#151B23",
    "#4c392b": "#303B48",
    "#68412e": "#634C22",
    "#452b20": "#403415",
    "#946044": "#846424",
    "#9d5636": "#927023",
    "#653821": "#614C19",
    "#c78558": "#B38A35",
    "#d07c51": "#B48929",
    "#8b4d30": "#805E1B",
    "#eaa779": "#D29922",
    "#edac80": "#D29922",
    "#a76440": "#98711C",
    "#ffdbb7": "#F1CA72"
  },
  "light": {
    "#211813": "#F6F8FA",
    "#110f0e": "#FFFFFF",
    "#574033": "#D0D7DE",
    "#493326": "#D0D7DE",
    "#e2a47c": "#59636E",
    "#f3ddc6": "#1F2328",
    "#c8b3a0": "#59636E",
    "#35271f": "#EAEFF3",
    "#251d18": "#D0D7DE",
    "#4c392b": "#F6F8FA",
    "#68412e": "#E2C98F",
    "#452b20": "#B99D5A",
    "#946044": "#EBD8AC",
    "#9d5636": "#C9A255",
    "#653821": "#92712B",
    "#c78558": "#E3BD6C",
    "#d07c51": "#A97A23",
    "#8b4d30": "#785816",
    "#eaa779": "#C99A3E",
    "#edac80": "#805600",
    "#a76440": "#674409",
    "#ffdbb7": "#D29922"
  }
}
MONO = "SF Mono,ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
USER = "SohamMessi10"
QUERY = """query($login:String!, $from:DateTime!, $to:DateTime!) {
  user(login:$login) { contributionsCollection(from:$from,to:$to) {
    contributionCalendar { weeks { contributionDays { date contributionCount } } }
  } }
}"""

def fetch(today):
    token = os.environ.get("PROFILE_TOKEN")
    if not token:
        raise RuntimeError("PROFILE_TOKEN is missing; no live data was written.")
    start = today - dt.timedelta(days=364)
    variables = {"login": USER, "from": start.isoformat()+"T00:00:00Z",
                 "to": today.isoformat()+"T23:59:59Z"}
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": "Bearer "+token, "Content-Type": "application/json",
                 "User-Agent": "proof-of-work-profile"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get("errors"):
        raise RuntimeError("GitHub GraphQL returned errors; prior SVG preserved.")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    values = {dt.date.fromisoformat(d["date"]): d["contributionCount"]
              for w in weeks for d in w["contributionDays"]}
    expected = [start + dt.timedelta(days=i) for i in range(365)]
    if any(d not in values for d in expected):
        raise RuntimeError("Incomplete GitHub calendar; prior SVG preserved.")
    return [(d, values[d]) for d in expected]

def metrics(days):
    total = sum(c for _, c in days)
    active = sum(c > 0 for _, c in days)
    longest = run = 0
    for _, c in days:
        run = run + 1 if c else 0
        longest = max(longest, run)
    # Today may not be complete; a zero today does not end yesterday's streak.
    counts = [c for _, c in days]
    if counts and counts[-1] == 0:
        counts.pop()
    current = 0
    for c in reversed(counts):
        if not c:
            break
        current += 1
    last = days[-1][0]
    month = sum(c for d,c in days if (d.year,d.month)==(last.year,last.month))
    return total, active, longest, current, month

def render(days, *, sample=False, theme='dark'):
    if len(days) != 365 or any(type(c) is not int or c < 0 for _,c in days):
        raise ValueError("Expected 365 nonnegative integer contribution counts")
    if any(b[0]-a[0] != dt.timedelta(days=1) for a,b in zip(days,days[1:])):
        raise ValueError("Calendar must be contiguous")
    start, end = days[0][0], days[-1][0]
    offset = (start.weekday()+1)%7
    max_count = max(1, max(c for _,c in days))
    total,active,longest,current,month = metrics(days)
    def txt(x,y,s,size=12,color="#c8b3a0",font="monospace"):
        return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-family="{font}">{html.escape(str(s))}</text>'
    label = "ILLUSTRATIVE SAMPLE — NOT YOUR GITHUB DATA" if sample else "GITHUB ACTIVITY / TRAILING 365 DAYS"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="345" viewBox="0 0 900 345" role="img" aria-labelledby="title desc">',
             '<title id="title">Isometric contribution skyline</title>',
             f'<desc id="desc">{label}. {total} contributions, {active} active days, longest streak {longest}.</desc>',
             '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#211813"/><stop offset="1" stop-color="#110f0e"/></linearGradient></defs>',
             '<style>.tower{animation:appear .7s ease-out both}@keyframes appear{from{opacity:.2}to{opacity:1}}@media(prefers-reduced-motion:reduce){.tower{animation:none}}</style>',
             '<rect x="1" y="1" width="898" height="343" rx="13" fill="url(#bg)" stroke="#574033"/>',
             txt(28,28,label,13,"#e2a47c")]
    for x,number,name in zip((28,205,382,559,736),(total,longest,current,active,month),
                           ("CONTRIBUTIONS","LONGEST STREAK","CURRENT STREAK","ACTIVE DAYS","THIS MONTH")):
        parts += [txt(x,69,f"{number:,}",29,"#f3ddc6","Georgia"),txt(x,88,name,10)]
    parts.append('<path d="M28 102H872" stroke="#493326"/>')
    palette = [("#35271f","#251d18","#4c392b"),("#68412e","#452b20","#946044"),
               ("#9d5636","#653821","#c78558"),("#d07c51","#8b4d30","#eaa779"),
               ("#edac80","#a76440","#ffdbb7")]
    cells = [(i+offset,d,c) for i,(d,c) in enumerate(days)]
    for n,d,c in sorted(cells,key=lambda item:(-(item[0]%7),item[0]//7)):
        w,r = divmod(n,7)
        x,y = 29+w*14.6+r*7, 279-r*9
        height = 2 + 93*c/max_count
        level = 0 if c==0 else min(4, 1+3*c//max_count)
        front,side,top = palette[level]
        parts += [f'<g class="tower" style="animation-delay:{w*12}ms"><title>{d.isoformat()}: {c} contributions</title>',
                  f'<path d="M{x:.2f} {y:.2f} v{-height:.2f} h11 v{height:.2f} z" fill="{front}"/>',
                  f'<path d="M{x+11:.2f} {y:.2f} l6 -5 v{-height:.2f} l-6 5 z" fill="{side}"/>',
                  f'<path d="M{x:.2f} {y-height:.2f} l6 -5 h11 l-6 5 z" fill="{top}"/></g>']
    for i,(d,c) in enumerate(days):
        if i==0 or d.day==1:
            w=(i+offset)//7
            # Skip the initial partial month label if it would collide.
            if i==0 and d.day>18:
                continue
            parts.append(txt(29+w*14.6,301,calendar.month_abbr[d.month].upper(),10))
    parts.append(txt(28,326,f"{start.isoformat()} – {end.isoformat()}  |  {'SAMPLE ONLY' if sample else 'GitHub aggregate day counts (UTC)'}",11))
    parts.append(txt(713,326,"LESS",10))
    for i,(_,_,top) in enumerate(palette):
        parts.append(f'<rect x="{750+i*15}" y="316" width="11" height="11" fill="{top}"/>')
    parts += [txt(830,326,"MORE",10),"</svg>"]
    result="\n".join(parts)+"\n"
    for before, after in THEMES[theme].items():
        result = result.replace(before, after)
    result = result.replace('font-family="Georgia"', f'font-family="{MONO}"')
    result = result.replace('font-family="monospace"', f'font-family="{MONO}"')
    result = result.replace('aria-labelledby="title desc"', f'aria-labelledby="activity-{theme}-title activity-{theme}-desc"')
    for name in ("title", "desc", "bg"):
        result = result.replace(f'id="{name}"', f'id="activity-{theme}-{name}"')
    result = result.replace('url(#bg)', f'url(#activity-{theme}-bg)')
    ET.fromstring(result)
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true", help="Write labeled examples outside cards/")
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    today = dt.datetime.now(dt.timezone.utc).date()
    if args.sample:
        directory = args.output_dir or ROOT / "docs" / "sample"
        if directory.resolve().is_relative_to(TARGET_DIR.resolve()):
            parser.error("Sample data must not be published in cards/")
        days = [(today-dt.timedelta(days=364-i), (i*17%31 if i%5 else 0)) for i in range(365)]
    else:
        directory = args.output_dir or TARGET_DIR
        days = fetch(today)
    # Render and parse both variants before touching either existing file.
    rendered = {theme: render(days, sample=args.sample, theme=theme) for theme in THEMES}
    directory.mkdir(parents=True, exist_ok=True)
    for theme, svg in rendered.items():
        output = directory / f"contributions-3d-{theme}.svg"
        temporary = output.with_suffix(".tmp")
        temporary.write_text(svg, encoding="utf-8")
        temporary.replace(output)

if __name__ == "__main__":
    main()
