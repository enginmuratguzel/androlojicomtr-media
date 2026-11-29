"""androlojicomtr Aralık 2026 animasyonlu Reels/Shorts üretimi (1080x1920, ~24 sn, EN + AR altyazı, sentez ambient müzik).
Kullanım: python3 video.py [gün ...]   (boşsa tüm günler)"""
import asyncio, json, subprocess, sys, pathlib
from playwright.async_api import async_playwright
import render as R

FPS = 25
DUR = 24.0
SC = [  # (başlangıç, bitiş)
    (0.0, 4.6), (4.6, 8.6), (8.6, 12.6), (12.6, 16.6), (16.6, 20.6), (20.6, 24.0)]

def page_html(d):
    hook_en, hook_ar, pts, cta_en, cta_ar = d["video"]
    data = dict(sc=SC, dur=DUR)
    pts_html = ""
    for i, (en, ar) in enumerate(pts):
        pts_html += f'''
        <div class="scene" id="s{i+1}">
          <svg class="ring" width="300" height="300" viewBox="0 0 300 300">
            <circle cx="150" cy="150" r="130" stroke="rgba(245,241,234,.12)" stroke-width="10" fill="none"/>
            <circle class="arc" cx="150" cy="150" r="130" stroke="{R.AMBER}" stroke-width="10" fill="none" stroke-linecap="round"
              stroke-dasharray="817" stroke-dashoffset="817" transform="rotate(-90 150 150)"/>
          </svg>
          <div class="num">{i+1}</div>
          <div class="en pt">{R.esc(en)}</div>
          <div class="bar"></div>
          <div class="ar pt" dir="rtl">{R.esc(ar)}</div>
        </div>'''
    css = f"""
    .stage{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Sora,sans-serif;color:{R.SAND};
      background:linear-gradient(165deg,{R.NAVY} 0%,#0B2238 55%,#0A3B4A 100%)}}
    .orb{{position:absolute;border-radius:50%;border:2px solid {R.TEAL}}}
    .dot{{position:absolute;width:22px;height:22px;border-radius:50%;background:{R.AMBER};box-shadow:0 0 30px {R.AMBER}}}
    .glow{{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(15,124,140,.35),rgba(15,124,140,0) 65%)}}
    .prog{{position:absolute;left:80px;right:80px;top:96px;height:8px;border-radius:4px;background:rgba(245,241,234,.15)}}
    .prog i{{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:{R.AMBER}}}
    .scene{{position:absolute;left:80px;right:80px;top:0;bottom:0;opacity:0}}
    .hookbox{{position:absolute;left:0;right:0;bottom:760px}}
    .kick{{font-weight:600;font-size:30px;line-height:1.35;letter-spacing:.16em;color:{R.AMBER}}}
    .hook{{margin-top:28px;font-weight:800;font-size:86px;line-height:1.1;letter-spacing:-.01em}}
    .en{{font-weight:800}}
    .ar{{font-family:PlexAr,sans-serif;font-weight:600;color:{R.AMBER};text-align:right}}
    .hookar{{position:absolute;top:1230px;left:0;right:0;font-size:56px;line-height:1.45}}
    .ring{{position:absolute;left:0;top:360px}}
    .num{{position:absolute;left:0;top:360px;width:300px;height:300px;display:flex;align-items:center;justify-content:center;
      font-weight:800;font-size:150px;color:{R.SAND}}}
    .pt.en{{position:absolute;top:760px;left:0;right:0;font-size:80px;line-height:1.14}}
    .bar{{position:absolute;top:1200px;left:0;height:8px;width:0;background:{R.TEAL};border-radius:4px}}
    .pt.ar{{position:absolute;top:1250px;left:0;right:0;font-size:58px;line-height:1.45}}
    .ctaen{{position:absolute;top:700px;left:0;right:0;font-size:84px;line-height:1.12;text-align:center}}
    .ctaar{{position:absolute;top:1120px;left:0;right:0;font-size:60px;line-height:1.45;text-align:center}}
    .endmark{{position:absolute;left:0;right:0;top:560px;display:flex;justify-content:center}}
    .endtx{{position:absolute;left:0;right:0;top:960px;text-align:center}}
    .disc{{position:absolute;left:80px;right:80px;bottom:120px;text-align:center;font-size:26px;opacity:.65}}
    """
    body = f"""
    <div class="stage" id="stage">
      <div class="glow" id="glow" style="left:90px;top:300px"></div>
      <div class="orb" id="o1"></div><div class="orb" id="o2"></div><div class="orb" id="o3"></div>
      <div class="dot" id="dot"></div>
      <div class="prog"><i id="pg"></i></div>
      {R.brand_block(80, 150, True, 72)}
      <div class="scene" id="s0">
        <div class="hookbox"><div class="kick">{R.esc(d["theme"].upper())}</div>
        <div class="hook en">{R.esc(hook_en)}</div></div>
        <div class="hookar ar" dir="rtl">{R.esc(hook_ar)}</div>
      </div>
      {pts_html}
      <div class="scene" id="s4">
        <div class="ctaen en">{R.esc(cta_en)}</div>
        <div class="ctaar ar" dir="rtl">{R.esc(cta_ar)}</div>
      </div>
      <div class="scene" id="s5" style="left:0;right:0">
        <div class="endmark">{R.mark(300)}</div>
        <div class="endtx">
          <div style="font-weight:800;font-size:66px">androloji.com.tr</div>
          <div style="font-size:34px;margin-top:26px;letter-spacing:.08em;opacity:.9">PROF. DR. ÖZKAN ONUK</div>
          <div style="font-size:30px;margin-top:12px;letter-spacing:.12em;color:{R.AMBER}">UROLOGY &amp; ANDROLOGY · ISTANBUL</div>
        </div>
        <div class="disc">{R.DISCLAIMER}</div>
      </div>
    </div>
    <script>
    const D={json.dumps(data)};
    const ez=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);
    function setT(t){{
      const sc=D.sc;
      document.getElementById('pg').style.width=(100*t/D.dur)+'%';
      // background motion
      const o=[['o1',540,700,300],['o2',540,700,420],['o3',540,700,560]];
      o.forEach((a,k)=>{{const el=document.getElementById(a[0]);const r=a[3]*(1+0.04*Math.sin(t*0.9+k));
        el.style.left=(860-r)+'px';el.style.top=(420-r)+'px';el.style.width=el.style.height=(2*r)+'px';el.style.opacity=0.16+0.08*Math.sin(t*0.7+k*1.3);}});
      const ang=t*0.55; const dot=document.getElementById('dot');
      dot.style.left=(860+420*Math.cos(ang)-11)+'px'; dot.style.top=(420+420*Math.sin(ang)-11)+'px';
      document.getElementById('glow').style.transform='translate('+(60*Math.sin(t*0.25))+'px,'+(80*Math.cos(t*0.2))+'px)';
      for(let i=0;i<sc.length;i++){{
        const el=document.getElementById('s'+i); const a=sc[i][0], b=sc[i][1];
        let op=0, dy=0;
        if(t>=a-0.01 && t<=b){{ const fi=ez((t-a)/0.55); const fo=(i===sc.length-1)?1:1-ez((t-(b-0.4))/0.4);
          op=Math.min(fi,fo); dy=(1-fi)*60; }}
        el.style.opacity=op; el.style.transform='translateY('+dy+'px)';
        if(i>=1&&i<=3){{ const p=ez((t-a-0.2)/1.6);
          el.querySelector('.arc').style.strokeDashoffset=817*(1-p);
          el.querySelector('.bar').style.width=(360*ez((t-a-0.5)/1.0))+'px';
          el.querySelector('.ar').style.opacity=ez((t-a-0.6)/0.6);
          el.querySelector('.num').style.transform='scale('+(0.6+0.4*ez((t-a)/0.6))+')'; }}
        if(i===0){{ el.querySelector('.hookar').style.opacity=ez((t-a-0.9)/0.6); }}
        if(i===4){{ el.querySelector('.ctaar').style.opacity=ez((t-a-0.7)/0.6); }}
      }}
    }}
    setT(0);
    </script>"""
    return R.wrap(1080, 1920, body, css)

def audio(path):
    f = [110, 164.81, 220, 277.18, 329.63]
    expr = "+".join(f"{0.05 if i else 0.07}*sin(2*PI*{hz}*t)*(0.55+0.45*sin(2*PI*{0.07+0.03*i}*t+{i}))" for i, hz in enumerate(f))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    f"aevalsrc='{expr}':s=44100:d={DUR}",
                    "-af", f"lowpass=f=1800,aecho=0.8:0.7:350:0.25,afade=t=in:d=1.5,afade=t=out:st={DUR-2}:d=2,volume=1.6",
                    "-ac", "2", str(path)], check=True)

async def main(sel):
    days = R.load_days()
    targets = [days[k] for k in sorted(days) if not sel or k in sel]
    amb = R.ROOT / "_ambient.wav"
    if not amb.exists():
        audio(amb)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        for d in targets:
            od = R.OUT / f"{d['day']:02d}"; od.mkdir(parents=True, exist_ok=True)
            tmp = R.ROOT / "_vid.html"; tmp.write_text(page_html(d), encoding="utf-8")
            await pg.goto(tmp.as_uri(), wait_until="load"); await pg.evaluate("document.fonts.ready")
            outp = od / "1200-reel.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-i", str(amb), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                                   "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(outp)], stdin=subprocess.PIPE)
            n = int(DUR * FPS)
            for k in range(n):
                await pg.evaluate(f"setT({k / FPS})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=90))
                if k == int(2.5 * FPS):
                    await pg.screenshot(path=str(od / "1200-reel-cover.jpg"), type="jpeg", quality=92)
            ff.stdin.close(); ff.wait()
            print("ok", d["day"], flush=True)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main({int(a) for a in sys.argv[1:]}))
