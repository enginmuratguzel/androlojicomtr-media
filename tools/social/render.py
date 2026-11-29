"""androlojicomtr Aralık 2026 tasarım üretimi: carousel (1080x1350), story (1080x1920), tek görsel (1080x1350).
Kullanım: python3 render.py [gün ...]   (boşsa tüm günler)"""
import asyncio, pathlib, sys, html, importlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "out"
F = ROOT.parent / "fonts"
SORA = F / "fontsource-sora-5.3.0/files"
ARAB = F / "fontsource-ibm-plex-sans-arabic-5.3.0/files"
NAVY, TEAL, SAND, AMBER, INK = "#0E2A47", "#0F7C8C", "#F5F1EA", "#E8A33D", "#16324F"

sys.path.insert(0, str(ROOT.parent / "gorsel"))
from build_brand import mark  # noqa: E402

FONTS = f"""
@font-face{{font-family:Sora;font-weight:300;src:url('file://{SORA}/sora-latin-300-normal.woff2')}}
@font-face{{font-family:Sora;font-weight:400;src:url('file://{SORA}/sora-latin-400-normal.woff2')}}
@font-face{{font-family:Sora;font-weight:600;src:url('file://{SORA}/sora-latin-600-normal.woff2')}}
@font-face{{font-family:Sora;font-weight:700;src:url('file://{SORA}/sora-latin-700-normal.woff2')}}
@font-face{{font-family:Sora;font-weight:800;src:url('file://{SORA}/sora-latin-800-normal.woff2')}}
@font-face{{font-family:PlexAr;font-weight:500;src:url('file://{ARAB}/ibm-plex-sans-arabic-arabic-500-normal.woff2')}}
@font-face{{font-family:PlexAr;font-weight:600;src:url('file://{ARAB}/ibm-plex-sans-arabic-arabic-600-normal.woff2')}}
"""

BASE_CSS = f"""{FONTS}
*{{box-sizing:border-box}} html,body{{margin:0;padding:0}}
.page{{position:relative;overflow:hidden;font-family:Sora,sans-serif;-webkit-font-smoothing:antialiased}}
.navy{{background:{NAVY};color:{SAND}}} .sand{{background:{SAND};color:{NAVY}}}
.kicker{{font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:{AMBER}}}
.brand{{position:absolute;display:flex;align-items:center;gap:18px;font-weight:600;letter-spacing:.04em}}
.brand .nm{{font-size:30px}} .brand .sub{{font-size:20px;opacity:.75;font-weight:400;letter-spacing:.08em}}
.rings{{position:absolute;border-radius:50%;border:2px solid {TEAL};opacity:.28}}
.disc{{position:absolute;font-size:19px;opacity:.7;font-weight:400;line-height:1.4}}
"""

def esc(s):
    return html.escape(s)

def rings(cx, cy, rs, color=TEAL, op=.25, w=2):
    return "".join(f'<div class="rings" style="left:{cx-r}px;top:{cy-r}px;width:{2*r}px;height:{2*r}px;border-color:{color};opacity:{op};border-width:{w}px"></div>' for r in rs)

def brand_block(x, y, dark=True, size=64):
    col = SAND if dark else NAVY
    return f'''<div class="brand" style="left:{x}px;top:{y}px;color:{col}">{mark(size, stroke=col)}
      <div><div class="nm">@androlojicomtr</div><div class="sub">PROF. DR. ÖZKAN ONUK · ISTANBUL</div></div></div>'''

DISCLAIMER = "Information only. Not a substitute for a medical consultation."

def wrap(w, h, body, extra_css=""):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}{extra_css}</style></head><body><div class='page' style='width:{w}px;height:{h}px'>{body}</div></body></html>"

# ---------------- CAROUSEL ----------------
def carousel_cover(d):
    kick, title = d["cover"]
    fs = 92 if len(title) < 34 else (80 if len(title) < 48 else 70)
    body = f'''<div class="page navy" style="width:1080px;height:1350px">
      {rings(860, 300, [180, 260, 340], TEAL, .3)}
      <div style="position:absolute;left:880px;top:220px;width:14px;height:14px;border-radius:50%;background:{AMBER}"></div>
      {brand_block(80, 80, True, 70)}
      <div style="position:absolute;left:80px;right:110px;top:470px">
        <div class="kicker" style="font-size:30px">{esc(kick)}</div>
        <div style="font-weight:800;font-size:{fs}px;line-height:1.08;margin-top:34px;letter-spacing:-.01em">{esc(title)}</div>
        <div style="width:140px;height:8px;background:{TEAL};margin-top:50px;border-radius:4px"></div>
      </div>
      <div style="position:absolute;left:80px;bottom:90px;font-size:28px;font-weight:600;color:{AMBER};letter-spacing:.06em">SWIPE&nbsp;&nbsp;→</div>
      <div style="position:absolute;right:80px;bottom:90px;font-size:24px;opacity:.7">androloji.com.tr</div>
    </div>'''
    return wrap(1080, 1350, body)

def carousel_slide(d, i, n_total):
    h, b = d["slides"][i]
    dots = "".join(f'<span style="display:inline-block;width:{34 if k==i+1 else 12}px;height:12px;border-radius:6px;background:{TEAL if k==i+1 else "#C9D3DB"};margin-right:10px"></span>' for k in range(n_total))
    body = f'''<div class="page sand" style="width:1080px;height:1350px">
      {rings(1010, 1280, [160, 240], TEAL, .22)}
      <div style="position:absolute;left:80px;top:90px;font-size:24px;font-weight:600;letter-spacing:.16em;color:{TEAL}">{esc(d["cover"][1].upper()) if len(d["cover"][1])<44 else esc(d["theme"].upper())}</div>
      <div style="position:absolute;left:80px;right:90px;top:170px;bottom:170px;display:flex;flex-direction:column;justify-content:center">
        <div style="width:170px;height:170px;border-radius:50%;background:{NAVY};color:{AMBER};display:flex;align-items:center;justify-content:center;font-size:84px;font-weight:800">{i+1}</div>
        <div style="font-weight:800;font-size:{84 if len(h)<22 else 70}px;line-height:1.1;color:{NAVY};margin-top:60px">{esc(h)}</div>
        <div style="font-weight:400;font-size:50px;line-height:1.4;margin-top:40px;color:{INK}">{esc(b)}</div>
      </div>
      <div style="position:absolute;left:80px;bottom:96px">{dots}</div>
      <div style="position:absolute;right:80px;bottom:88px;font-size:24px;font-weight:600;color:{NAVY};opacity:.8">@androlojicomtr</div>
    </div>'''
    return wrap(1080, 1350, body)

def carousel_end(d):
    body = f'''<div class="page navy" style="width:1080px;height:1350px">
      {rings(540, 520, [150, 230, 310], TEAL, .3)}
      <div style="position:absolute;left:0;right:0;top:390px;display:flex;justify-content:center">{mark(260)}</div>
      <div style="position:absolute;left:80px;right:80px;top:760px;text-align:center">
        <div style="font-weight:800;font-size:58px;line-height:1.15">Questions about your situation?</div>
        <div style="font-size:36px;line-height:1.4;margin-top:26px;opacity:.9">Read more and get in touch at</div>
        <div style="font-size:46px;font-weight:700;color:{AMBER};margin-top:14px">androloji.com.tr</div>
        <div style="font-size:28px;margin-top:40px;letter-spacing:.06em;opacity:.85">PROF. DR. ÖZKAN ONUK · UROLOGY &amp; ANDROLOGY · ISTANBUL</div>
      </div>
      <div class="disc" style="left:80px;right:80px;bottom:70px;text-align:center">{DISCLAIMER}</div>
    </div>'''
    return wrap(1080, 1350, body)

# ---------------- STORY ----------------
LABELS = {"poll": "QUICK POLL", "quiz": "QUICK QUIZ", "fact": "DID YOU KNOW?", "box": "ASK US"}

def story(d):
    kind, q, opts, ans = d["story"]
    opt_html = ""
    if opts:
        opt_html = '<div style="display:flex;flex-direction:column;gap:30px;margin-top:70px">' + "".join(
            f'<div style="border:4px solid {SAND};border-radius:60px;padding:30px 44px;font-size:46px;font-weight:700;display:flex;align-items:center;gap:26px"><span style="width:44px;height:44px;border-radius:50%;border:4px solid {AMBER};display:inline-block"></span>{esc(o)}</div>'
            for o in opts) + "</div>"
    elif kind == "box":
        opt_html = f'<div style="margin-top:70px;background:{SAND};color:{NAVY};border-radius:36px;padding:50px 44px;font-size:40px;opacity:.95">Type your question…</div>'
    reveal_title = "ANSWER" if kind in ("quiz", "fact") else ("WHAT WE SAY" if kind == "poll" else "HOW IT WORKS")
    qfs = 78 if len(q) < 40 else 66
    body = f'''<div class="page navy" style="width:1080px;height:1920px;background:linear-gradient(170deg,{NAVY} 0%,#0B2238 60%,#0A3B4A 100%)">
      {rings(900, 330, [170, 250, 330], TEAL, .3)}
      {brand_block(80, 120, True, 66)}
      <div style="position:absolute;left:80px;right:80px;top:470px">
        <div class="kicker" style="font-size:34px">{LABELS[kind]}</div>
        <div style="font-weight:800;font-size:{qfs}px;line-height:1.12;margin-top:30px">{esc(q)}</div>
        {opt_html}
      </div>
      <div style="position:absolute;left:80px;right:80px;bottom:300px;background:{TEAL};border-radius:34px;padding:40px 44px">
        <div style="font-size:26px;font-weight:700;letter-spacing:.16em;color:{AMBER}">{reveal_title}</div>
        <div style="font-size:40px;line-height:1.35;margin-top:14px;font-weight:600">{esc(ans)}</div>
      </div>
      <div style="position:absolute;left:80px;right:80px;bottom:170px;text-align:center;font-size:32px;font-weight:600;opacity:.9">Reply to this story · androloji.com.tr</div>
    </div>'''
    return wrap(1080, 1920, body)

# ---------------- SINGLE VISUAL ----------------
def visual(d):
    kind, title, txt = d["visual"]
    top = ""
    if kind == "myth":
        inner = f'''<div style="background:#fff;border-radius:34px;padding:46px 50px;border-left:14px solid #C2513A">
            <div style="font-size:28px;font-weight:800;letter-spacing:.16em;color:#C2513A">MYTH</div>
            <div style="font-size:60px;font-weight:800;line-height:1.15;margin-top:16px;color:{NAVY}">“{esc(title)}”</div></div>
          <div style="background:{NAVY};color:{SAND};border-radius:34px;padding:46px 50px;margin-top:40px;border-left:14px solid {TEAL}">
            <div style="font-size:28px;font-weight:800;letter-spacing:.16em;color:{AMBER}">FACT</div>
            <div style="font-size:46px;line-height:1.38;margin-top:16px">{esc(txt)}</div></div>'''
        top = "MYTH VS FACT"
    elif kind == "qa":
        inner = f'''<div style="font-size:120px;font-weight:800;color:{TEAL};line-height:1">Q</div>
          <div style="font-size:62px;font-weight:800;line-height:1.14;color:{NAVY};margin-top:10px">{esc(title)}</div>
          <div style="width:120px;height:8px;background:{AMBER};border-radius:4px;margin:46px 0"></div>
          <div style="font-size:120px;font-weight:800;color:{AMBER};line-height:1">A</div>
          <div style="font-size:44px;line-height:1.4;color:{INK};margin-top:10px">{esc(txt)}</div>'''
        top = "YOUR QUESTION, ANSWERED"
    elif kind in ("check", "when", "tip", "warn"):
        items = [x for x in txt.split(";") if x]
        mk = {"check": "✓", "when": "!", "tip": "•", "warn": "!"}[kind]
        col = {"check": TEAL, "when": "#C2513A", "tip": TEAL, "warn": "#C2513A"}[kind]
        rows = "".join(f'<div style="display:flex;gap:28px;align-items:flex-start;margin-top:38px"><span style="flex:none;width:66px;height:66px;border-radius:50%;background:{col};color:#fff;font-size:36px;font-weight:800;display:flex;align-items:center;justify-content:center">{mk}</span><span style="font-size:46px;line-height:1.3;color:{INK};padding-top:4px">{esc(it)}</span></div>' for it in items)
        inner = f'<div style="font-size:72px;font-weight:800;line-height:1.12;color:{NAVY}">{esc(title)}</div><div style="margin-top:30px">{rows}</div>'
        top = {"check": "CHECKLIST", "when": "WHEN TO SEE A UROLOGIST", "tip": "TIP CARD", "warn": "SAFETY WARNING"}[kind]
    elif kind == "compare":
        cols = []
        parts = [x for x in txt.split(";") if x]
        three = len(parts) >= 3
        fn, fa, fb, pad, gap = (38, 32, 30, "34px 24px", 20) if three else (44, 40, 38, "40px 36px", 30)
        for part in parts:
            name, a, b = part.split("|")
            cols.append(f'<div style="flex:1;min-width:0;background:#fff;border-radius:30px;padding:{pad};border-top:14px solid {TEAL}"><div style="font-size:{fn}px;font-weight:800;color:{NAVY}">{esc(name)}</div><div style="font-size:{fa}px;line-height:1.38;color:{INK};margin-top:24px">{esc(a)}</div><div style="font-size:{fb}px;line-height:1.38;color:{TEAL};margin-top:22px;font-weight:600">{esc(b)}</div></div>')
        inner = f'<div style="font-size:64px;font-weight:800;line-height:1.12;color:{NAVY}">{esc(title)}</div><div style="display:flex;gap:{gap}px;margin-top:50px">{"".join(cols)}</div>'
        top = "SIDE BY SIDE"
    elif kind == "fact":
        inner = f'<div style="font-size:66px;font-weight:800;line-height:1.14;color:{NAVY}">{esc(title)}</div><div style="font-size:46px;line-height:1.4;color:{INK};margin-top:40px">{esc(txt)}</div>'
        top = "DID YOU KNOW?"
    elif kind == "newyear":
        body = f'''<div class="page navy" style="width:1080px;height:1350px">
          {rings(540, 560, [170, 250, 330, 410], AMBER, .25)}
          <div style="position:absolute;left:0;right:0;top:300px;text-align:center">
            <div class="kicker" style="font-size:34px">HAPPY NEW YEAR</div>
            <div style="font-size:230px;font-weight:800;line-height:1;margin-top:30px;color:{SAND}">2027</div>
            <div style="font-size:52px;font-weight:700;margin-top:40px;line-height:1.25">{esc(title)}</div>
            <div style="font-size:36px;margin-top:26px;opacity:.85;line-height:1.4;padding:0 120px">{esc(txt)}</div>
          </div>
          {brand_block(300, 1150, True, 64)}
        </div>'''
        return wrap(1080, 1350, body)
    body = f'''<div class="page sand" style="width:1080px;height:1350px">
      {rings(1000, 140, [120, 190], TEAL, .22)}
      <div style="position:absolute;left:80px;top:90px" class="kicker"><span style="font-size:28px">{top}</span></div>
      <div style="position:absolute;left:80px;right:80px;top:170px;bottom:180px;display:flex;flex-direction:column;justify-content:center">{inner}</div>
      <div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:{NAVY}"></div>
      {brand_block(80, 1240, True, 58)}
      <div style="position:absolute;right:80px;bottom:56px;color:{AMBER};font-size:28px;font-weight:700">androloji.com.tr</div>
    </div>'''
    return wrap(1080, 1350, body)

def load_days():
    days = []
    for mod in ("content_a", "content_b", "content_c", "content_d"):
        try:
            days += importlib.import_module(mod).DAYS
        except ModuleNotFoundError:
            pass
    return {d["day"]: d for d in days}

async def main(sel):
    sys.path.insert(0, str(ROOT))
    days = load_days()
    targets = [days[k] for k in sorted(days) if not sel or k in sel]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(device_scale_factor=1)
        async def shot(htmlstr, w, h, path):
            await pg.set_viewport_size({"width": w, "height": h})
            tmp = ROOT / "_tmp.html"
            tmp.write_text(htmlstr, encoding="utf-8")
            await pg.goto(tmp.as_uri(), wait_until="load")
            await pg.evaluate("document.fonts.ready")
            await pg.screenshot(path=str(path), type="jpeg", quality=93, clip={"x": 0, "y": 0, "width": w, "height": h})
        for d in targets:
            od = OUT / f"{d['day']:02d}"
            od.mkdir(parents=True, exist_ok=True)
            n = len(d["slides"]) + 2
            await shot(carousel_cover(d), 1080, 1350, od / "0900-carousel-01.jpg")
            for i in range(len(d["slides"])):
                await shot(carousel_slide(d, i, n - 1), 1080, 1350, od / f"0900-carousel-{i+2:02d}.jpg")
            await shot(carousel_end(d), 1080, 1350, od / f"0900-carousel-{n:02d}.jpg")
            await shot(story(d), 1080, 1920, od / "0900-story.jpg")
            await shot(visual(d), 1080, 1350, od / "1700-visual.jpg")
            print("ok", d["day"], flush=True)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main({int(a) for a in sys.argv[1:]}))
