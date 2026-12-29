"""Històries d'Instagram de Senri (1080×1920, PNG) amb la identitat de l'app: paper washi, verd 千歳緑,
vermell de segell per a l'èmfasi i un espai buit sota la fletxa per a l'adhesiu (enllaç, enquesta o
preguntes) que Xavi hi posa a Instagram. Zona segura: no hi ha res als 250 px de dalt ni als 340 de baix.

Ús: python3 render_story.py guio.json carpeta/ [--senri /home/claude/senri]
guio.json: {"stories": [{"name": "2026-12-22-a", "chip": "Practica", "title": "¿Las sabías **todas**?",
            "jp": "どこ · いつ · だれ", "text": "La respuesta y 5 más como esta, en Senri", "kanji": "問"}, …]}
- `title`: **paraula** surt en vermell. `jp`: opcional, en Klee One. `text`: opcional. `kanji`: decoratiu de fons.
- `cta` (opcional, per defecte «Toca el enlace ↓»): text groc sobre la fletxa.
"""
import argparse, html, json, re
from pathlib import Path
from playwright.sync_api import sync_playwright


def fmt(t):
    t = html.escape(t or "").replace("\n", "<br>")
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)


def font(F, stem):
    """Els fitxers porten la versió al nom (zen-kaku-700.v18.woff2): agafa la més nova."""
    fs = sorted(F.glob(f"{stem}.v*.woff2"), key=lambda f: int(re.search(r"\.v(\d+)\.", f.name).group(1)))
    return fs[-1].as_uri()


def page(d, F, ICON):
    jp = f'<div class=jp>{html.escape(d["jp"])}</div>' if d.get("jp") else ""
    text = f'<div class=s>{fmt(d["text"])}</div>' if d.get("text") else ""
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:Z;font-weight:500;src:url('{font(F, "zen-kaku-500")}')}}
@font-face{{font-family:Z;font-weight:700;src:url('{font(F, "zen-kaku-700")}')}}
@font-face{{font-family:K;font-weight:600;src:url('{font(F, "klee-one-600")}')}}
@font-face{{font-family:K2;font-weight:600;src:url('{font(F, "klee-one-600-kana")}')}}
@font-face{{font-family:K4;font-weight:600;src:url('{font(F, "klee-one-600-n4")}')}}
*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#EDF0EA;font-family:Z;color:#1D2A22;position:relative;overflow:hidden}}
.k{{position:absolute;right:-60px;top:1000px;font-family:K,K2,K4;font-weight:600;font-size:820px;line-height:1;color:#36563C;opacity:.07}}
.wave{{position:absolute;left:0;right:0;bottom:0;height:420px;background:radial-gradient(circle at 50% 100%,transparent 38px,#CFD9CE 39px,#CFD9CE 44px,transparent 45px) 0 0/120px 60px;opacity:.55}}
.col{{position:absolute;top:270px;left:90px;right:90px;display:flex;flex-direction:column;align-items:flex-start;gap:40px}}
.brand{{display:flex;align-items:center;gap:22px;font-weight:700;font-size:44px;color:#36563C}}
.brand img{{width:84px;height:84px;border-radius:20px}}
.chip{{background:#36563C;color:#fff;font-weight:700;font-size:34px;padding:12px 28px;border-radius:999px}}
.q{{font-weight:700;font-size:88px;line-height:1.12}} .q b{{color:#C8432B}}
.jp{{font-family:K,K2,K4;font-weight:600;font-size:96px;color:#36563C;background:#F8F9F5;border:3px solid #CFD9CE;border-radius:28px;padding:18px 40px;align-self:stretch;text-align:center}}
.s{{font-weight:500;font-size:44px;line-height:1.35;color:#4A564D}} .s b{{color:#C8432B}}
.cta{{align-self:center;font-weight:700;font-size:44px;color:#9A6400;text-align:center;margin-top:6px}}
.url{{position:absolute;bottom:330px;left:0;right:0;text-align:center;font-weight:500;font-size:34px;color:#5B675E}}
</style><body><div class=k>{html.escape(d.get("kanji", "千"))}</div><div class=wave></div>
<div class=col><div class=brand><img src="file://{ICON}">Senri</div><div class=chip>{html.escape(d.get("chip", "Senri"))}</div>
<div class=q>{fmt(d["title"])}</div>{jp}{text}<div class=cta>{fmt(d.get("cta", "Toca el enlace ↓"))}</div></div>
<div class=url>senrijapanese.com</div>"""


def main():
    a = argparse.ArgumentParser()
    a.add_argument("guio"); a.add_argument("out"); a.add_argument("--senri", default="/home/claude/senri")
    a = a.parse_args()
    F, ICON = Path(a.senri) / "fonts", Path(a.senri) / "icons/icon-192.png"
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    stories = json.loads(Path(a.guio).read_text())["stories"]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for d in stories:
            f = out / f'.{d["name"]}.html'; f.write_text(page(d, F, ICON))
            pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            bottom = pg.evaluate("document.querySelector('.cta').getBoundingClientRect().bottom")
            free = 1580 - bottom
            print(d["name"], "espai per a l'adhesiu:", int(free), "px", "" if free >= 250 else "AVÍS: massa text, l'adhesiu no hi cap")
            pg.screenshot(path=str(out / f'{d["name"]}.png')); f.unlink()
        b.close()


if __name__ == "__main__":
    main()
