"""Animated (motion) versions of the e-souk visuals, rendered to MP4.

Each slide's elements enter one after another (fade + rise); lists, grids and
icon rows enter item by item; price/discount pills pop; play buttons pulse.
A carousel becomes one video, slide after slide.

Usage: python3 motion.py OUT_DIR VIDEO_NAME [VIDEO_NAME ...]   (names from VIDEOS)
Sound: original music bed + whooshes and pops synced to the animation (audio.py).
"""
import os, sys, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import SLIDES
from audio import make_track

FPS = 30
SINGLE_S = 7.0      # one visual
SLIDE_S = 3.6       # each slide of a carousel

JS = r"""
() => {
  const s = document.querySelector('.s');
  const ease = 'cubic-bezier(.2,.8,.2,1)';
  let k = 0;
  const enter = (el) => {
    el.animate([{opacity:0, transform:'translateY(46px)'},{opacity:1, transform:'none'}],
      {duration:650, delay:180 + 110*k, fill:'both', easing:ease});
    k++;
  };
  for (const el of Array.from(s.children)) {
    const cs = getComputedStyle(el);
    const kids = Array.from(el.children).filter(c => !(c.tagName === 'I' && el.classList.contains('dots')));
    const many = kids.length >= 3 && (cs.display === 'grid' || cs.display === 'flex') && !el.classList.contains('foot');
    if (el.classList.contains('scallop')) {
      kids.forEach((c, j) => c.animate([{transform:'translateY(-60px)', opacity:0},{transform:'none', opacity:1}],
        {duration:700, delay:60*j, fill:'both', easing:ease}));
      el.animate([{transform:'translateX(-20px)'},{transform:'translateX(20px)'}],
        {duration:4000, iterations:Infinity, direction:'alternate', easing:'ease-in-out'});
    } else if (many) {
      kids.forEach(enter);
    } else {
      enter(el);
    }
  }
  // pills pop again and again
  document.querySelectorAll('.pill.lime').forEach((p, j) => {
    p.animate([{transform:'scale(1)', offset:0},{transform:'scale(1.12)', offset:.1},{transform:'scale(1)', offset:.2},{transform:'scale(1)', offset:1}],
      {duration:2400, delay:900 + 110*k + 160*j, iterations:Infinity, easing:'ease-out', composite:'add'});
  });
  // icons float, play buttons pulse
  document.querySelectorAll('svg').forEach((g, j) => {
    if (g.innerHTML.includes('M48 36l38 24-38 24z')) {
      g.animate([{transform:'scale(1)'},{transform:'scale(1.1)'}],
        {duration:700, iterations:Infinity, direction:'alternate', easing:'ease-in-out', delay:900});
    } else if (g.getAttribute('width') >= 60) {
      g.animate([{transform:'translateY(-7px)'},{transform:'translateY(7px)'}],
        {duration:1600 + 90*(j%5), iterations:Infinity, direction:'alternate', easing:'ease-in-out', delay:-300*j});
    }
  });
  // big numbers / years count in softly
  document.getAnimations().forEach(a => a.pause());
  return [k, document.querySelectorAll('.pill.lime').length];
}
"""

SET_T = "(t) => { document.getAnimations().forEach(a => { a.currentTime = t; }); }"

VIDEOS = {
    "2026-12-09_44-motion": ["2026-12-09_44-visuel"],
    "2026-12-11_45-motion": ["2026-12-11_45-visuel"],
    "2026-12-13_46-motion": ["2026-12-13_46-visuel"],
    "2026-12-14_47-motion": ["2026-12-14_47-visuel"],
    "2026-12-16_49-motion": ["2026-12-16_49-visuel"],
    "2026-12-18_50-motion": ["2026-12-18_50-visuel"],
    "2026-12-19_51-motion": [f"2026-12-19_51-carrousel-{i}" for i in range(1, 5)],
    "2026-12-21_52-motion": [f"2026-12-21_52-carrousel-{i}" for i in range(1, 8)],
    "2026-12-22_53-motion": [f"2026-12-22_53-carrousel-{i}" for i in range(1, 7)],
    "2026-12-23_54-motion": ["2026-12-23_54-visuel"],
    "2026-12-25_55-motion": ["2026-12-25_55-visuel"],
    "2026-12-26_56-motion": ["2026-12-26_56-visuel"],
    "2026-12-31_57-motion": ["2026-12-31_57-visuel"],
    # 13 Dec update: ETS SALEH dishes now 17 000 F
    "2026-12-19_51b-motion": [f"2026-12-19_51b-carrousel-{i}" for i in range(1, 5)],
    "2026-12-23_54b-motion": ["2026-12-23_54b-visuel"],
    # 23 Dec weekly review: Batana at 10 000 F, posts 26 Dec -> 6 Jan
    "2026-12-23_54c-motion": ["2026-12-23_54c-visuel"],
    "2026-12-26_58-motion": ["2026-12-26_58-visuel"],
    "2026-12-28_59-motion": ["2026-12-28_59-visuel"],
    "2026-12-30_60-motion": ["2026-12-30_60-visuel"],
    "2027-01-02_61-motion": ["2027-01-02_61-visuel"],
    "2027-01-04_62-motion": ["2027-01-04_62-visuel"],
    "2027-01-06_63-motion": ["2027-01-06_63-visuel"],
    # 27 Dec weekly review: 30 Dec replaced (ETS SALEH items offline), posts 8 and 10 Jan
    "2026-12-30_60b-motion": ["2026-12-30_60b-visuel"],
    "2027-01-08_64-motion": ["2027-01-08_64-visuel"],
    "2027-01-10_65-motion": ["2027-01-10_65-visuel"],
}


def render(out, names):
    from playwright.sync_api import sync_playwright
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for vname in names:
            slides = VIDEOS[vname]
            per = SINGLE_S if len(slides) == 1 else SLIDE_S
            fdir = f"/tmp/frames_{vname}"
            shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
            n = 0
            entries, pops = [], []
            for si, sl in enumerate(slides):
                open("/tmp/esouk_motion.html", "w").write(SLIDES[sl])
                pg.goto("file:///tmp/esouk_motion.html")
                pg.wait_for_timeout(200)
                if len(slides) > 1:
                    pg.add_style_tag(content='.foot,.count{display:none!important}')
                k, npill = pg.evaluate(JS)
                t0 = si * per
                entries += [t0 + 0.18 + 0.11 * i for i in range(k)]
                pops += [t0 + 0.9 + 0.11 * k + 0.16 * j for j in range(npill)]
                for f in range(int(per * FPS)):
                    pg.evaluate(SET_T, f * 1000 / FPS)
                    pg.screenshot(path=f"{fdir}/{n:05d}.jpg", type="jpeg", quality=92)
                    n += 1
            dst = os.path.join(out, vname + ".mp4")
            wav = f"/tmp/{vname}.wav"
            make_track(n / FPS, entries, pops, wav)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{fdir}/%05d.jpg",
                            "-i", wav, "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst], check=True)
            shutil.rmtree(fdir, ignore_errors=True)
            print("ok", vname, f"{n / FPS:.1f}s", f"{os.path.getsize(dst) / 1e6:.1f} MB", flush=True)
        br.close()


if __name__ == "__main__":
    out = sys.argv[1]
    names = sys.argv[2:] or list(VIDEOS)
    render(out, names)
