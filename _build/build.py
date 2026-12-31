#!/usr/bin/env python3
"""Builds this website:  python3 _build/build.py
The words are in _build/pages.py; the look and the frame of every page are here. Change those, run this, then push (main = live).
build.py is the same file in both Wine & Wills sites (temeculawineandwills, wineandwillstemecula). GitHub Pages doesn't serve folders that start with "_".
The seminar dates are not here: every page asks decosimolaw.com/events.json (the dashboard's Events tab), so they are never old."""
import html
import json
import sys
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.modules.setdefault("build", sys.modules[__name__])   # (pages.py uses cards() from here)

ROOT = Path(__file__).resolve().parent.parent
FIRM = "https://www.decosimolaw.com"
e = html.escape


def cards(items, cls="") -> str:
    out = []
    for x in items:
        if len(x) == 3:
            out.append(f'<a class="card" href="{x[0]}"><h3>{x[1]}</h3><p>{x[2]}</p></a>')
        else:
            out.append(f'<div class="card"><h3>{x[0]}</h3><p>{x[1]}</p></div>')
    return f'<div class="grid {cls}">' + "".join(out) + "</div>"


import pages as P   # noqa: E402

SITE = f"https://{P.DOMAIN}"
SRC = P.DOMAIN.split(".")[0]

CSS = """
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:90px;-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:#26231f;font:400 18px/1.65 var(--sans);font-variant-numeric:lining-nums;overflow-x:clip}
img{max-width:100%;display:block}a{color:var(--brand);text-underline-offset:3px}a:hover{color:var(--deep)}
h1,h2,h3{font-family:var(--serif);font-weight:600;line-height:1.15;color:var(--deep);margin:0 0 .5em;text-wrap:balance}
h1{font-size:clamp(36px,5vw,58px)}h2{font-size:clamp(28px,3.4vw,40px)}h3{font-size:23px;line-height:1.25}
p,ul,ol{margin:0 0 1.1em}li{margin-bottom:.45em}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:#fff;padding:10px 16px;z-index:9}
.in{max-width:1180px;margin:auto;padding-inline:24px}.band{padding-block:clamp(48px,7vw,88px)}.soft{background:#f7f7f5}
header.top{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #e4e4e0}
.top .in{display:flex;align-items:center;gap:8px 28px;min-height:76px;flex-wrap:wrap;padding-block:10px}
.name{font:600 25px/1.1 var(--serif);color:var(--deep);text-decoration:none;margin-right:auto}.name small{display:block;font:400 14px/1.4 var(--sans);color:#5f5c57}
nav a{color:#3c3934;text-decoration:none;font-size:17px;padding:10px 0;display:inline-block}nav ul{display:flex;flex-wrap:wrap;gap:0 24px;list-style:none;margin:0;padding:0}nav li{margin:0}
nav a:hover,nav a[aria-current]{color:var(--deep);box-shadow:inset 0 -2px var(--gold)}
.menu{display:none;font:600 17px var(--sans);background:none;border:1px solid #c9c8c3;border-radius:8px;padding:10px 16px;color:var(--deep);min-height:44px}
.btn{display:inline-block;background:var(--deep);color:#fff;text-decoration:none;font-weight:600;border-radius:8px;padding:14px 26px;border:2px solid var(--deep)}.btn:hover{background:var(--brand);border-color:var(--brand);color:#fff}
.btn.line{background:none;color:var(--deep)}.btn.line:hover{background:var(--deep);color:#fff}.acts{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.hero{display:grid;grid-template-columns:1fr 1.12fr;align-items:stretch;background:var(--deep)}
.hero .say{padding:clamp(40px,6vw,88px) clamp(24px,4vw,64px);padding-left:max(24px,calc((100vw - 1180px)/2 + 24px));align-self:center;color:#f3f1ec;font-size:20px}
.hero h1{color:#fff}.hero img{width:100%;height:100%;min-height:380px;max-height:680px;object-fit:cover;object-position:var(--focus)}
.hero .btn,.call .btn{background:var(--gold);border-color:var(--gold);color:#1d1a16}.hero .btn.line,.call .btn.line{background:none;color:#fff;border-color:#ffffff99}
.hero .btn:hover,.call .btn:hover,.hero .btn.line:hover,.call .btn.line:hover{background:#fff;border-color:#fff;color:#1d1a16}
.lead{font-size:21px;color:#4b4843;max-width:42em}.title{padding-block:clamp(40px,6vw,72px) 0}
.title+.band{padding-top:clamp(24px,3vw,40px)}
.crumb{font-size:16px;color:#5f5c57;margin-bottom:18px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:32px}
.card{background:#fff;border:1px solid #dcdbd6;border-radius:12px;padding:26px}.card p:last-child{margin:0}
a.card{color:inherit;text-decoration:none;display:block}a.card h3{text-decoration:underline;text-decoration-color:var(--gold);text-underline-offset:5px;text-decoration-thickness:2px}a.card:hover{border-color:var(--brand);box-shadow:0 6px 22px #0000001a}
.event{display:grid;grid-template-columns:104px 1fr auto;gap:28px;align-items:center;background:#fff;border:1px solid #dcdbd6;border-radius:12px;padding:24px 28px;margin-top:20px}
.event .day{text-align:center;color:var(--deep);font:600 46px/1 var(--serif)}.event .day span{display:block;font:600 17px/1.5 var(--sans)}.event h3{margin:0 0 .25em}.event p{margin:0}
.text{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(32px,5vw,72px);align-items:start}.text h2{margin-top:1.3em;font-size:clamp(26px,3vw,33px)}.text main>:first-child{margin-top:0}.text main{max-width:44em}
.text .event{grid-template-columns:84px 1fr}.text .event .btn{grid-column:2;justify-self:start}
aside .card{margin-bottom:20px;background:#f7f7f5}aside h3{font-size:21px}aside ul{list-style:none;padding:0;margin:0}
details{border-top:1px solid #dcdbd6;padding:6px 0}details:last-of-type{border-bottom:1px solid #dcdbd6}summary{font:600 21px/1.35 var(--serif);color:var(--deep);cursor:pointer;padding:14px 0}
dl{margin:0}dt{font:600 22px/1.3 var(--serif);color:var(--deep);margin-top:1.1em}dd{margin:.2em 0 0}
.ask{list-style:none;padding:0;counter-reset:q}.ask li{counter-increment:q;padding:20px 0 20px 62px;position:relative;border-top:1px solid #dcdbd6;margin:0}.ask li::before{content:counter(q);position:absolute;left:0;top:16px;font:600 34px/1.2 var(--serif);color:var(--brand)}.ask b{font:600 21px/1.35 var(--serif);color:var(--deep);display:block}
.tick{list-style:none;padding:0}.tick li{padding-left:36px;position:relative}.tick li::before{content:"";position:absolute;left:0;top:6px;width:18px;height:18px;border:2px solid var(--brand);border-radius:4px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,5vw,72px);align-items:center}
blockquote{margin:0;font:400 clamp(22px,2.4vw,28px)/1.45 var(--serif);color:var(--deep);max-width:34em}cite{display:block;font:400 18px var(--sans);margin-top:16px;color:#4b4843}
.call{background:var(--deep);color:#f3f1ec}.call h2{color:#fff}
footer{background:#f7f7f5;border-top:1px solid #e4e4e0;font-size:17px;padding-block:48px}footer .cols{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:36px}footer ul{list-style:none;padding:0;margin:0}footer h2{font-size:21px;margin-bottom:.6em}
.small{font-size:15px;color:#5f5c57;border-top:1px solid #dcdbd6;margin-top:32px;padding-top:20px}.small p{margin:0 0 .5em}
@media(max-width:960px){.menu{display:block}nav{display:none;flex-basis:100%}nav.open{display:block}nav ul{display:block;padding-bottom:10px}nav a{display:block;padding:12px 0;border-top:1px solid #e4e4e0}nav a[aria-current]{box-shadow:none;font-weight:600}
.hero,.text,.pair{grid-template-columns:minmax(0,1fr)}.hero .say{padding-left:24px}.hero img{order:-1;max-height:440px;min-height:260px}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.grid,footer .cols{grid-template-columns:minmax(0,1fr)}.event,.text .event{grid-template-columns:76px 1fr;gap:18px;padding:20px}.event .btn,.text .event .btn{grid-column:1/-1;justify-self:stretch;text-align:center}.event .day{font-size:36px}.acts .btn{width:100%;text-align:center}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{header.top,.call,aside,footer .cols{display:none}body{font-size:12pt}}
"""

JS = """
(() => {
  const nav = document.querySelector("nav"), menu = document.querySelector(".menu");
  menu.addEventListener("click", () => menu.setAttribute("aria-expanded", nav.classList.toggle("open")));
  const boxes = document.querySelectorAll("[data-events]");
  if (!boxes.length) return;
  const firm = ["127.0.0.1", "localhost"].includes(location.hostname) ? "http://127.0.0.1:8770" : "https://www.decosimolaw.com";
  const make = (tag, cls, text) => { const x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; };
  const fmt = (d, o) => new Intl.DateTimeFormat("en-US", { timeZone: "America/Los_Angeles", ...o }).format(d);
  fetch(firm + "/events.json").then((r) => (r.ok ? r.json() : Promise.reject(r.status))).then(({ events }) => {
    const coming = events.filter((x) => new Date(x.start) > new Date());
    boxes.forEach((box) => {
      if (!coming.length) { box.querySelector("p").firstChild.textContent = "New dates are being planned. "; return; }
      box.replaceChildren(...coming.slice(0, +box.dataset.events || 9).map((x) => {
        const at = new Date(x.start), row = make("article", "event"), day = make("div", "day", fmt(at, { day: "numeric" })), say = make("div");
        const clock = { hour: "numeric", minute: "2-digit" };
        day.prepend(make("span", "", fmt(at, { month: "short" })));
        day.append(make("span", "", fmt(at, { year: "numeric" })));
        say.append(make("h3", "", x.name),
          make("p", "", fmt(at, { weekday: "long", month: "long", day: "numeric" }) + ", " + fmt(at, clock) + (x.end ? " to " + fmt(new Date(x.end), clock) : "")),
          make("p", "", [x.venue, x.city].filter((v, i, a) => v && a.indexOf(v) === i).join(", ") + (x.note ? ". " + x.note : "")));
        const go = make("a", "btn", !x.open ? "See details" : x.full ? "Join the waitlist" : "Save my seat");
        go.href = firm + "/events?event=" + encodeURIComponent(x.id) + "&source=" + box.dataset.from;
        go.setAttribute("aria-label", go.textContent + ": " + fmt(at, { month: "long", day: "numeric" }));
        row.append(day, say, go);
        return row;
      }));
    });
  }).catch(() => {});   // (the link that was there stays)
})();
"""


def events(most: int = 9) -> str:
    return (f'<div data-events="{most}" data-from="{SRC}"><p>See the next dates and save your seat on our events page. '
            f'<a href="{FIRM}/events?source={SRC}">Upcoming seminars at DeCosimo Law</a></p></div>')


def aside(p) -> str:
    more = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in p.get("more", []))
    return ("<aside>" + (f'<div class="card"><h3>Read more</h3><ul>{more}</ul></div>' if more else "")
            + f'<div class="card"><h3>Come and ask in person</h3><p>Our seminars are free, and there’s no obligation.</p><p><a href="{P.DATES}">See the next dates</a></p></div></aside>')


def page(p) -> str:
    path = p["path"]
    here = SITE + path
    links = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in P.NAV)
    nav = links.replace(f'href="{path}"', f'href="{path}" aria-current="page"')
    graph = [{"@type": "WebSite", "@id": SITE + "/#site", "name": P.NAME, "url": SITE + "/", "publisher": {"@type": "LegalService", "@id": FIRM + "/#firm", "name": "DeCosimo Law", "url": FIRM}},
             {"@type": "WebPage", "@id": here, "url": here, "name": p["title"], "description": p["desc"], "isPartOf": {"@id": SITE + "/#site"}}]
    if path != "/":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                                                                     {"@type": "ListItem", "position": 2, "name": html.unescape(p["h1"]), "item": here}]})
    body = p["body"].replace("{{events}}", events()).replace("{{next}}", events(2))
    if path == "/" or p.get("wide"):
        main = f'<main id="main">{body}</main>'
    else:
        main = (f'<div id="main"><div class="in title"><p class="crumb"><a href="/">Home</a> / {p["h1"]}</p><h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p></div>'
                f'<div class="in band text"><main>{body}</main>{aside(p)}</div></div>')
    call = "" if p.get("hide") else (f'<section class="band call"><div class="in"><h2>{P.CALL[0]}</h2><p>{P.CALL[1]}</p><div class="acts"><a class="btn" href="{P.DATES}">See the next seminars</a>'
                                     f'<a class="btn line" href="{FIRM}/contact">Contact DeCosimo Law</a></div></div></section>')
    foot = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in P.FOOT)
    robots = '<meta name="robots" content="noindex">' if p.get("hide") else f'<link rel="canonical" href="{here}">'
    facts = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"], False)}</title>
<meta name="description" content="{e(p["desc"])}">
{robots}
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{SITE}/{P.PHOTO}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{e(P.FONTS)}">
<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">{facts}</script>
</head>
<body>
<a class="skip" href="#main">Skip to the page</a>
<header class="top"><div class="in"><a class="name" href="/">{P.LOGO}<small>{P.TAG}</small></a><button class="menu" type="button" aria-expanded="false">Menu</button><nav aria-label="Main"><ul>{nav}</ul></nav></div></header>
{main}
{call}
<footer><div class="in"><div class="cols"><div><h2>DeCosimo Law</h2><p>41911 5th Street, Suite 300<br>Temecula, CA 92590<br>By appointment only</p><p><a href="tel:+19513305369">(951) 330-5369</a><br><a href="{FIRM}/contact">Send us a message</a></p></div>
<div><h2>This website</h2><ul>{links}</ul></div><div><h2>More from us</h2><ul>{foot}</ul></div></div>
<div class="small"><p>&copy; {date.today().year} DeCosimo Law. This website and our seminars give general information about California estate planning. They are not legal advice and do not create an attorney-client relationship.</p><p>Wine &amp; Wills&trade; is used with the permission of PFL Lawyers.</p></div></div></footer>
<script src="/site.js" defer></script>
</body>
</html>
"""


def main() -> None:
    (ROOT / "site.css").write_text(f":root{{{P.LOOK}}}" + CSS)
    (ROOT / "site.js").write_text(JS.lstrip())
    for p in P.PAGES:
        f = ROOT / ("404.html" if p["path"] == "/404.html" else (p["path"].strip("/") + "/index.html").lstrip("/"))
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(page(p))
    shown = [p for p in P.PAGES if not p.get("hide")]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"<url><loc>{SITE}{p['path']}</loc></url>\n" for p in shown) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print(P.DOMAIN, len(shown), "pages")


if __name__ == "__main__":
    main()
