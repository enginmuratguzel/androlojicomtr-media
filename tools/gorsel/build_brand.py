"""androlojicomtr marka görselleri: profil (1080x1080) ve Facebook kapak (1640x624)."""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent
F = ROOT.parent / "fonts"
SORA = F / "fontsource-sora-5.3.0/files"
ARAB = F / "fontsource-ibm-plex-sans-arabic-5.3.0/files"

NAVY, TEAL, SAND, AMBER = "#0E2A47", "#0F7C8C", "#F5F1EA", "#E8A33D"

FONTS = f"""
@font-face{{font-family:Sora;font-weight:400;src:url('file://{SORA}/sora-latin-400-normal.woff2')}}
@font-face{{font-family:Sora;font-weight:600;src:url('file://{SORA}/sora-latin-600-normal.woff2')}}
@font-face{{font-family:Sora;font-weight:700;src:url('file://{SORA}/sora-latin-700-normal.woff2')}}
@font-face{{font-family:PlexAr;font-weight:500;src:url('file://{ARAB}/ibm-plex-sans-arabic-arabic-500-normal.woff2')}}
@font-face{{font-family:PlexAr;font-weight:600;src:url('file://{ARAB}/ibm-plex-sans-arabic-arabic-600-normal.woff2')}}
"""


def mark(size, stroke=SAND, accent=AMBER, sw=None):
    """Mars sembolü + çemberin içinde çizgisel İstanbul silueti (kubbe + iki minare)."""
    s = size
    sw = sw or s * 0.035
    cx, cy, r = s * 0.44, s * 0.56, s * 0.34
    # ok: çemberden 45 derece sağ üste
    import math
    a = math.radians(-45)
    x0, y0 = cx + r * math.cos(a), cy + r * math.sin(a)
    x1, y1 = x0 + s * 0.24, y0 - s * 0.24
    head = s * 0.13
    # siluet (çemberin alt yarısında)
    base = cy + r * 0.38
    dome_r = r * 0.36
    sk = sw * 0.62
    sky = f"""
      <path d="M{cx-r*0.78} {base} H{cx+r*0.78}" />
      <path d="M{cx-dome_r} {base-r*0.02} A{dome_r} {dome_r} 0 0 1 {cx+dome_r} {base-r*0.02}" />
      <path d="M{cx} {base-r*0.02-dome_r} V{base-dome_r-r*0.14}" />
      <path d="M{cx-r*0.62} {base} V{base-r*0.18} A{r*0.15} {r*0.15} 0 0 1 {cx-r*0.32} {base-r*0.18} V{base}" />
      <path d="M{cx+r*0.32} {base} V{base-r*0.18} A{r*0.15} {r*0.15} 0 0 1 {cx+r*0.62} {base-r*0.18} V{base}" />
      <path d="M{cx-r*0.50} {base-r*0.33} V{base-r*0.80} L{cx-r*0.47} {base-r*0.92} L{cx-r*0.44} {base-r*0.80} V{base-r*0.33}" />
      <path d="M{cx+r*0.44} {base-r*0.33} V{base-r*0.80} L{cx+r*0.47} {base-r*0.92} L{cx+r*0.50} {base-r*0.80} V{base-r*0.33}" />
    """
    return f"""<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" xmlns="http://www.w3.org/2000/svg" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="{cx}" cy="{cy}" r="{r}" stroke="{stroke}" stroke-width="{sw}"/>
      <path d="M{x0} {y0} L{x1} {y1}" stroke="{accent}" stroke-width="{sw}"/>
      <path d="M{x1-head} {y1} H{x1} V{y1+head}" stroke="{accent}" stroke-width="{sw}"/>
      <g stroke="{TEAL}" stroke-width="{sk}">{sky}</g>
    </svg>"""


def skyline_band(w, h, color, op):
    """Kapak için ince çizgili, abartısız İstanbul silueti (özgün çizim)."""
    y = h - 40
    p = [f"M0 {y} H{w}"]
    # kubbeli yapılar ve minareler - basit geometrik tekrar
    xs = [150, 480, 1160, 1490]
    for i, x in enumerate(xs):
        dr = 46 if i % 2 == 0 else 34
        p.append(f"M{x-dr} {y} A{dr} {dr} 0 0 1 {x+dr} {y}")
        p.append(f"M{x-dr-40} {y} V{y-22} A20 20 0 0 1 {x-dr} {y-22}")
        p.append(f"M{x+dr} {y-22} A20 20 0 0 1 {x+dr+40} {y-22} V{y}")
        for mx in (x - dr - 70, x + dr + 70):
            p.append(f"M{mx-5} {y} V{y-120} L{mx} {y-140} L{mx+5} {y-120} V{y}")
    # su dalgaları
    for k in range(3):
        yy = y + 12 + k * 10
        seg = " ".join(f"Q{x+20} {yy-5} {x+40} {yy} T{x+80} {yy}" for x in range(0, w, 80))
        p.append(f"M0 {yy} {seg}")
    return f"""<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="2.2" stroke-linecap="round">
      {''.join(f'<path d="{d}"/>' for d in p)}</svg>"""


PROFILE = f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0}} .c{{width:1080px;height:1080px;background:{NAVY};display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;overflow:hidden}}
.ring{{position:absolute;inset:60px;border-radius:50%;border:3px solid {TEAL};opacity:.35}}
.t{{font-family:Sora;font-weight:700;color:{SAND};letter-spacing:.16em;font-size:58px;margin-top:-10px}}
.t2{{font-family:Sora;font-weight:600;color:{AMBER};letter-spacing:.42em;font-size:34px;margin-top:10px;padding-left:.42em}}
</style></head><body><div class="c"><div class="ring"></div>
{mark(470)}
<div class="t">ANDROLOGY</div><div class="t2">ISTANBUL</div></div></body></html>"""

COVER = f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0}} .c{{width:1640px;height:624px;background:linear-gradient(115deg,{NAVY} 0%,#123557 55%,#0F4A5C 100%);position:relative;overflow:hidden}}
.box{{position:absolute;left:0;right:0;top:92px;text-align:center}}
.h{{font-family:Sora;font-weight:700;color:{SAND};font-size:84px;letter-spacing:.01em}}
.s{{font-family:'Source Sans 3';font-weight:600;color:{SAND};opacity:.92;font-size:36px;margin-top:6px}}
.line{{width:120px;height:4px;background:{AMBER};margin:26px auto 22px;border-radius:2px}}
.k{{font-family:Sora;font-weight:600;color:{AMBER};font-size:25px;letter-spacing:.14em;text-transform:uppercase}}
.ar{{font-family:PlexAr;font-weight:500;color:{SAND};opacity:.85;font-size:30px;margin-top:16px;direction:rtl}}
</style></head><body><div class="c">
{skyline_band(1640, 624, TEAL, 0.55)}
<div class="box">
  <div class="h">Andrology Istanbul</div>
  <div class="s">Prof. Dr. Özkan Onuk · Urology &amp; Andrology</div>
  <div class="line"></div>
  <div class="k">Men's health · Sexual health · Fertility · Prostate</div>
  <div class="ar">صحة الرجل · الصحة الجنسية · الخصوبة · البروستاتا</div>
</div></div></body></html>"""


async def render(html, name, w, h, quality=None):
    p = ROOT / f"{name}.html"
    p.write_text(html, encoding="utf-8")
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": w, "height": h})
        await pg.goto(p.as_uri())
        await pg.wait_for_timeout(600)
        await pg.screenshot(path=str(ROOT / f"{name}.png"))
        await pg.screenshot(path=str(ROOT / f"{name}.jpg"), type="jpeg", quality=92)
        await b.close()


async def main():
    await render(PROFILE, "profil-1080", 1080, 1080)
    await render(COVER, "fb-kapak-1640x624", 1640, 624)

asyncio.run(main())
