"""Fetch only aggregate GitHub dates/counts. Export JSON and dark SVG."""
import argparse
import datetime as dt
import json
import math
import os
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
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
    start = today - dt.timedelta(days=363)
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
    expected = [start + dt.timedelta(days=i) for i in range(364)]
    if any(d not in values for d in expected):
        raise RuntimeError("Incomplete GitHub calendar; prior SVG preserved.")
    return [(d, values[d]) for d in expected]

PALETTE=["#2A201B","#5C3422","#9E4E2E","#D97848","#F5B585","#FFF6EB"]

def validate(days):
    if len(days)!=364 or any(type(c) is not int or c<0 for _,c in days):
        raise ValueError("Expected 364 nonnegative integer counts")
    if any(b[0]-a[0]!=dt.timedelta(days=1) for a,b in zip(days,days[1:])):
        raise ValueError("Noncontiguous dates")

def metrics(days):
    validate(days)
    run=longest=0
    for _,c in days:
        run=run+1 if c else 0
        longest=max(longest,run)
    return sum(c for _,c in days),longest,sum(c for _,c in days[-7:])

def payload(days):
    validate(days)
    return {"schema_version":1,"source":"github","as_of":days[-1][0].isoformat(),
            "days":[{"date":d.isoformat(),"count":c} for d,c in days]}

def render(days):
    total,longest,recent=metrics(days)
    maximum=max(1,max(c for _,c in days))
    def t(x,y,s,size=12,color="#A49489",font="monospace"):
        return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-family="{font}">{s}</text>'
    desc=f"{total} contributions; {longest} day longest streak; {recent} last seven days"
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="275" viewBox="0 0 900 275" role="img" aria-label="{desc}"><title>GitHub contribution skyline</title><desc>{desc}</desc><rect x=".5" y=".5" width="899" height="274" rx="8" fill="#1A1411" stroke="#2D231E"/>',
           t(23,26,"GITHUB · LAST 364 DAYS"),t(23,62,f"{total:,}",31,"#F5EFEA","Georgia"),t(23,78,"CONTRIBUTIONS",10),
           t(320,62,f"{longest} days",31,"#F5EFEA","Georgia"),t(320,78,"LONGEST STREAK",10),
           t(620,62,f"{recent:,}",31,"#F5EFEA","Georgia"),t(620,78,"LAST 7 DAYS",10)]
    for r in reversed(range(7)):
        for w in range(52):
            d,c=days[w*7+r]
            x,y=23+w*15.6+r*6,222-r*8
            h=2+math.sqrt(c/maximum)*70
            k=min(5,1+math.floor(c/maximum*4)) if c else 0
            color=PALETTE[k]
            parts.append(f'<g><title>{d}: {c} contributions</title><path d="M{x:.2f} {y:.2f} v{-h:.2f} h11 v{h:.2f}z" fill="{color}"/><path d="M{x+11:.2f} {y:.2f} l5 -4 v{-h:.2f} l-5 4z" fill="{color}" opacity=".65"/><path d="M{x:.2f} {y-h:.2f} l5 -4 h11 l-5 4z" fill="{color}" stroke="#F5B585" stroke-opacity=".13" stroke-width=".5"/></g>')
    parts.extend([t(23,262,f"{days[0][0]} – {days[-1][0]}  /  AGGREGATE DAILY COUNTS",10),
                  t(670,262,"EXPLORE THE LIVE 3D DOSSIER ↗",10,"#F5B585"),"</svg>"])
    result="".join(parts)+"\n"
    ET.fromstring(result)
    return result

def write(path,content):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(".tmp")
    tmp.write_text(content,encoding="utf-8")
    tmp.replace(path)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--snapshot",action="store_true")
    args=parser.parse_args()
    target=ROOT/"data/contributions.json"
    if args.snapshot:
        raw=json.loads(target.read_text())
        if raw.get("source")!="github":
            raise ValueError("Refusing to publish sample data")
        days=[(dt.date.fromisoformat(d["date"]),d["count"]) for d in raw["days"]]
    else:
        days=fetch(dt.datetime.now(dt.timezone.utc).date())
    body=payload(days)
    svg=render(days)
    write(target,json.dumps(body,indent=2)+"\n")
    write(ROOT/"cards/contributions-3d-dark.svg",svg)

if __name__=="__main__":
    main()
