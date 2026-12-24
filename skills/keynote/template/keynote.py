"""Keynote deck library for the Claude Slides type.

Layouts return slide bodies; write() turns them into project/. Run directly for upkeep of a deck that people edit live:
  python3 keynote.py retime project [plan.json]    rewrite every note's time line from deck.json order, print the talk length
  python3 keynote.py check project [banned.txt]    structure, leftovers and banned words (one regex per line)
"""
import html, json, math, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

import art

HERE = Path(__file__).resolve().parent
TIME = re.compile(r"(<aside>)(?:(?:นาที|Minute) \d+:\d\d\n)?")
esc = lambda t: html.escape(t, quote=True)


# ---- layouts -------------------------------------------------------------------------------------------------------
def img(src, alt, style="", cls=""):
    """src is the /_blob/<id> an upload returned. No src yet: a labelled empty frame."""
    return "<img" + (f' src="{src}"' if src else "") + f' alt="{esc(alt)}"' + (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "") + ">"

def two(light, bold, g="g5", sub="", eyebrow="", link=""):
    """The core slide: a light line, then a bold gradient line."""
    s = f'<p class="demo">{eyebrow}</p>' if eyebrow else ""
    s += f'<h1 class="lt">{light}</h1><h2 class="bd {g}">{bold}</h2>'
    s += f'<p class="sub">{sub}</p>' if sub else ""
    return s + (f'<p class="sub"><a href="{link}">{re.sub("^https?://", "", link).rstrip("/")}</a></p>' if link else "")

def one(text): return f'<h1 class="lt">{text}</h1>'

def number(value, label, g="g2", lead="", click=""):
    """One number filling the slide. `click` waits for the speaker's click."""
    return (f'<h1 class="lt">{lead}</h1>' if lead else "") + f'<p class="num n {g}">{value}</p><p class="sub">{label}</p>' + (f'<div class="fragment" style="margin-top:40px"><p class="lt">{click}</p></div>' if click else "")

def photo(src, alt, light, bold, g="g3", sub=""):
    """Words on the left, a photo bleeding off the right."""
    return img(src, alt, "position:absolute;left:1050px;top:0;width:870px;height:1080px;object-fit:cover") + '<div class="left">' + two(light, bold, g, sub) + "</div>"

def full(src, alt): return img(src, alt, cls="full")

def clip(still, mp4, alt):
    """A full-screen recording: plays once when presented, `still` is its cover."""
    return f'<img src="{still}" data-video="{mp4}" data-video-loop="off" alt="{esc(alt)}" class="full">'

def logos(title, items, cols=4):
    """items: (src, name, w, h[, caption]). src None prints the name instead."""
    t = ""
    for i, (src, name, w, h, *cap) in enumerate(items):
        x = f'<div class="tile" style="--i:{i}">' + (img(src, name + " logo", f"width:{w}px;height:{h}px;object-fit:contain") if src else f"<p>{name}</p>") + "</div>"
        t += f'<div>{x}<p class="cap">{cap[0]}</p></div>' if cap else x
    return f'<h1 class="hd">{title}</h1><div class="lg l{cols}">{t}</div>'

def crew(light, bold, people, g="g5"):
    """Up to 8 people or agents: (picture src or None, name, role)."""
    t = "".join(f'<div class="who e{i % 4}" style="--i:{i}">' + img(s, n, "width:148px;height:148px;border-radius:50%;object-fit:cover;background:#2A2C33") + f"<div style=\"width:176px\"><h3>{n}</h3><p>{r}</p></div></div>" for i, (s, n, r) in enumerate(people))
    return f'<h1 class="lt" style="font-size:80px">{light}</h1><h2 class="bd {g}" style="font-size:104px">{bold}</h2><div class="lg l4">{t}</div>'

def dots(n, label, cols=54):
    """n real dots filling the screen, one per thing, appearing row by row."""
    rows = math.ceil(n / cols); sx = 1920 / cols; sy = 860 / rows; r = min(sx, sy) * .5
    p = "".join(f'<path class="d" style="animation-delay:{k * 60}ms" d="' + "".join(f"M{sx * (c + .5):.1f} {sy * (k + .5):.1f}h.1" for c in range(min(cols, n - k * cols))) + '"/>' for k in range(rows))
    return f'<svg aria-label="{esc(label)}" width="1920" height="860" viewBox="0 0 1920 860" style="position:absolute;left:0;top:20px"><defs><linearGradient id="dg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1920" y2="0"><stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#6D5DF6"/></linearGradient></defs><style>@keyframes d{{from{{opacity:0}}to{{opacity:1}}}}.d{{animation:d .4s ease-out both}}</style><g stroke="url(#dg)" stroke-width="{r:.1f}" stroke-linecap="round">{p}</g></svg><p class="sub" style="position:absolute;left:128px;top:930px;width:1664px;margin:0">{label}</p>'

def bars(title, sub, data, unit="%", mark=()):
    """data: (label, value). The last bar is the point; `mark` lists other bars that show their value."""
    n = len(data); top = max(v for _, v in data); step = 1664 / n; w = round(step * .7); o = ""
    P = lambda x, y, wd, t, st: f'<p style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{wd}px;margin:0;white-space:nowrap;letter-spacing:0;text-align:center;{st}">{t}</p>'
    for i, (m, v) in enumerate(data):
        h = max(4, round(440 * v / top)); x = i * step + (step - w) / 2; last = i == n - 1; mid = x + w / 2
        o += f'<div class="bar" style="position:absolute;left:{x:.0f}px;top:{540 - h}px;width:{w}px;height:{h}px;border-radius:8px 8px 0 0;background:{"#F4511E" if last else "#6B6E7A"};animation-delay:{i * 90}ms"></div>' + P(mid - 80, 552, 160, m, "font-size:30px;line-height:40px;color:#C9CAD1")
        if last or i in mark: o += P(mid - 110, 540 - h - (96 if last else 50), 220, f"{v:g}{unit}", f"font-size:{76 if last else 32}px;line-height:{88 if last else 42}px;font-weight:{700 if last else 400}")
    alt = f"{sub}: " + ", ".join(f"{m} {v:g}{unit}" for m, v in data)
    return f'<h1 class="hd">{title}</h1><p class="sub" style="font-size:34px;margin-top:12px">{sub}</p><div role="img" aria-label="{esc(alt)}" style="position:relative;width:1664px;height:600px;margin-top:28px"><div style="position:absolute;left:0;top:540px;width:1664px;height:2px;background:#3A3D47"></div>{o}</div>'

# bento: the animated recap that closes a section
def tile(i, cls, *body, art=""):
    """cls: size (w2 h2 h3) and colour (c1..c5). Use bn/bm/bh/bl for the words."""
    return f'<div class="b {cls} e{i % 4}" style="--i:{i}">' + "".join(body) + art + "</div>"
def bento(*tiles): return '<div class="bento">' + "".join(tiles) + "</div>"
_p = lambda c: lambda t, style="": f'<p class="{c}"' + (f' style="{style}"' if style else "") + f">{t}</p>"
bn, bm, bh, bl, stat = _p("bn"), _p("bm"), _p("bh"), _p("bl"), _p("bn n")   # stat counts up: digits only
corner = lambda f, s=92: art.svg(368 - s, 30, s, s, f)          # art for a 1x1 tile
wide = lambda f, w=230, h=180: art.svg(780 - w, 38, w, h, f)    # art for a w2 tile

def icons(slugs, cache="icons.json"):
    """Simple Icons as {slug: [title, hex, path]}, downloaded once with curl. A slug it lacks is left out: use `extra`."""
    f = Path(cache); d = json.loads(f.read_text()) if f.exists() else {}
    for s in slugs:
        if s in d: continue
        r = subprocess.run(["curl", "-fsSL", "--max-time", "15", f"https://cdn.simpleicons.org/{s}"], capture_output=True, text=True).stdout
        m = re.search(r'fill="#(\w{3,6})".*?<title>(.*?)</title>.*? d="([^"]+)"', r, re.S)
        if m: h = m[1] if len(m[1]) == 6 else "".join(c * 2 for c in m[1]); d[s] = [html.unescape(m[2]), h, m[3]]
        else: print("no icon:", s)
    f.write_text(json.dumps(d, indent=1)); return d

def planes(title, layers, icon, links=(), extra={}):
    """A tech stack as 5 tilted layers of 6 logo chips. layers: (name, [slug...]); links: (slug, slug); extra: {slug: title} for chips with no icon."""
    W, GAP, S, TOP, ROW = 300, 41, .12, 44, 88
    H = max(len(k) for _, k in layers) * ROW + 28; ANG = -math.degrees(math.atan(S)); n = len(layers)
    X = lambda i: i * (W + GAP); at = {}; g = lb = ""
    name = lambda k: icon[k][0] if k in icon else extra.get(k, k)
    def ink(h): r, gr, b = (int(h[k:k + 2], 16) for k in (0, 2, 4)); return "#FFFFFF" if .299 * r + .587 * gr + .114 * b < 70 else "#" + h
    P = lambda x, y, w, h, t, st: f'<p class="late" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;margin:0;text-align:left;white-space:nowrap;line-height:{h}px;transform:skewY({ANG:.2f}deg);{st}">{esc(t)}</p>'
    for i, (_, ks) in enumerate(layers):
        for j, k in enumerate(ks): at[k] = (X(i) + W / 2, TOP + W / 2 * S + 14 + ROW * (j + .5))
    for i, (nm, ks) in enumerate(layers):
        x = X(i); q = f'<polygon points="{x},{TOP + W * S:.1f} {x + W},{TOP} {x + W},{TOP + H} {x},{TOP + W * S + H:.1f}" fill="#161618" stroke="#FFFFFF" stroke-opacity=".28" stroke-width="1.5"/>'
        for k in ks:
            cx, cy = at[k]; q += f'<g transform="translate({cx:.0f} {cy:.1f}) skewY({ANG:.2f})"><rect x="-134" y="-34" width="268" height="68" rx="14" fill="#0B0B0D" stroke="#A78BFA" stroke-opacity=".75" stroke-width="1.5"/>' + (f'<path transform="translate(-114 -18) scale(1.5)" d="{icon[k][2]}" fill="{ink(icon[k][1])}"/>' if k in icon else "") + "</g>"
            lx = cx - 64; lb += P(lx, cy - 31 * S - 19, 190, 38, name(k), "font-size:28px;letter-spacing:0;font-weight:500")
        g += f'<g class="pl" style="animation-delay:{i * 110}ms">{q}</g>'
        lb += P(x + 4, TOP + W * S - 40 - 130 * S, 260, 32, nm, "font-size:24px;letter-spacing:2px;font-weight:600;color:#A9AAB4")
    ln = "".join(f'<line class="fl" x1="{at[a][0]:.0f}" y1="{at[a][1]:.0f}" x2="{at[b][0]:.0f}" y2="{at[b][1]:.0f}"/>' for a, b in links)
    h = int(TOP + W * S + H + 8); alt = " ".join(f"{nm}: {', '.join(map(name, ks))}." for nm, ks in layers)
    svg = f'<svg aria-label="{esc(alt)}" width="1664" height="{h}" viewBox="0 0 1664 {h}" style="position:absolute;left:0;top:0"><style>@keyframes pl{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:translateY(0)}}}}@keyframes fl{{to{{stroke-dashoffset:-20}}}}.pl{{animation:pl .6s cubic-bezier(.2,.8,.2,1) both}}.fl{{stroke:#C4B5FD;stroke-opacity:.8;stroke-width:2;stroke-dasharray:6 4;animation:fl 1.6s linear infinite}}</style>{ln}{g}</svg>'
    return f'<h1 class="hd">{title}</h1><div style="position:relative;width:{X(n - 1) + W}px;height:{h}px;margin-top:28px">{svg}{lb}</div>'


# ---- build ---------------------------------------------------------------------------------------------------------
def slide(id, body, notes, secs, cls="c", hidden=False, section=None):
    """section: the one-sentence description of an outline section that starts here."""
    return dict(id=id, body=body, notes=notes.strip(), secs=secs, cls=cls, hidden=hidden, section=section)

FACES = {k: {"family": f, "href": f"https://fonts.googleapis.com/css2?family={f.replace(' ', '+')}:wght@{w}&display=swap"} for k, f, w in (("inter", "Inter", "200..700"), ("noto-sans-thai", "Noto Sans Thai", "300..700"))}

def dump(index):
    """The page's own layout (v first, keys sorted); any other layout can be refused as undoing someone's edit."""
    srt = lambda x: {k: srt(x[k]) for k in sorted(x)} if isinstance(x, dict) else x
    return json.dumps({"v": index["v"], **{k: srt(v) for k, v in sorted(index.items()) if k != "v"}}, indent=2, ensure_ascii=False) + "\n"

def write(title, slides, out="project", lang="en", only=()):
    """First draft: writes all of project/. Later pass only=[ids]: those slide files alone, the rest is the live deck's."""
    out = Path(out); (out / "slides").mkdir(parents=True, exist_ok=True)
    ids = [s["id"] for s in slides]; assert len(ids) == len(set(ids)), "duplicate slide id"
    assert all(re.fullmatch(r"[A-Za-z0-9_-]{1,64}", i) for i in ids), "bad slide id"
    assert set(only) <= set(ids), f"unknown slide id in only: {set(only) - set(ids)}"
    for s in slides:
        if only and s["id"] not in only: continue
        (out / "slides" / f'{s["id"]}.html').write_text(f'<section id="{s["id"]}"' + (f' class="{s["cls"]}"' if s["cls"] else "") + f' lang="{lang}" data-transition="fade"' + (" hidden" if s["hidden"] else "") + f'>\n{s["body"]}\n<aside>{html.escape(s["notes"], quote=False)}</aside>\n</section>\n')
    plan = Path(out).parent / "plan.json"; old = json.loads(plan.read_text()) if plan.exists() else {}
    plan.write_text(json.dumps({**old, **{s["id"]: s["secs"] for s in slides if not only or s["id"] in only}}, indent=1))
    if not only:
        idx = out / "deck.json"; d = json.loads(idx.read_text()) if idx.exists() else {}
        assert not d.get("order"), "deck.json already has slides: pass only=[ids], or work in a new folder"
        starts = [s for s in slides if s["section"]]
        d.update(v=5, title=title, cover=ids[0], order=ids, lists="css", format={"v": 1, "shared": ["project/deck.css"]}, faces={**d.get("faces", {}), **FACES}, sections={f"s{k}": {"description": s["section"], "start": s["id"]} for k, s in enumerate(starts, 1)})
        d.setdefault("createdOnFiles", {"v": 1, "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}); d.setdefault("designSystems", [])
        idx.write_text(dump(d)); (out / "deck.css").write_text((HERE / "deck.css").read_text())
    retime(out); return check(out)

def _slides(out):
    out = Path(out); d = json.loads((out / "deck.json").read_text())
    for i in d["order"]:
        f = out / "slides" / f"{i}.html"
        yield i, f, f.read_text() if f.exists() else None

def retime(out, plan=None, word="นาที"):
    """Skipped slides take no time. A slide missing from plan.json counts as 20 s."""
    plan = json.loads(Path(plan or Path(out).parent / "plan.json").read_text()); t = n = skipped = 0
    for i, f, s in _slides(out):
        if s is None: continue
        hid = bool(re.match(r"<section[^>]*\shidden", s)); stamp = "" if hid else f"{word} {t // 60}:{t % 60:02d}\n"
        new = TIME.sub(lambda m: m[1] + stamp, s, count=1); n += 1; skipped += hid
        if new != s: f.write_text(new)
        if not hid: t += plan.get(i, 20)
    print(f"{n} slides, {skipped} skipped, talk {t // 60}:{t % 60:02d}")

def check(out, banned=None):
    """Prints and returns the problems. Reads every slide file, notes included: anyone who opens the deck can read those."""
    out = Path(out); bad = []; order = []
    rules = [l.strip() for l in Path(banned).read_text().splitlines() if l.strip() and not l.startswith("#")] if banned else []
    for i, f, s in _slides(out):
        order.append(i)
        if s is None: bad.append(f"{i}: in order, file missing"); continue
        if "<aside>" not in s: bad.append(f"{i}: no speaker notes")
        if not re.fullmatch(rf'<section id="{re.escape(i)}".*</section>\s*', s, re.S): bad.append(f"{i}: file must hold one section with its own id")
        for pat, why in ((r"<text[\s>]", "<text> in an svg loses its font"), (r"<iframe", "iframes do not run"), (r'src="(?!/_blob/|project/ds/)', "src must be an uploaded /_blob/ id"), (r"<img(?![^>]*\ssrc=)", "empty picture frame"), (r"TODO|\[[^\]<]*__", "placeholder left")):
            if re.search(pat, s): bad.append(f"{i}: {why}")
        for r in rules:
            m = re.search(r, html.unescape(s), re.I)
            if m: bad.append(f"{i}: banned “{m[0]}”")
    bad += [f"{f.stem}: file not in order, so it shows last" for f in (out / "slides").glob("*.html") if f.stem not in order]
    print("\n".join(bad) or "check: ok"); return bad

if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("retime", "check"): sys.exit(__doc__)
    r = {"retime": retime, "check": check}[sys.argv[1]](*sys.argv[2:4]); sys.exit(bool(r))
