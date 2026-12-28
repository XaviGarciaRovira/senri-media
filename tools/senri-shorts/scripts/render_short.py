#!/usr/bin/env python3
"""Genera un vídeo vertical (1080x1920, 30 fps) amb l'estil de Senri a partir d'un guió JSON.

Cada escena és una plantilla HTML animada amb CSS. El script congela les animacions,
fa una captura per fotograma amb Chromium (Playwright) i ho codifica amb ffmpeg.
Quan una escena ja no es mou, reutilitza l'últim fotograma, així que les escenes
estàtiques són gairebé instantànies.

Ús:
  python3 render_short.py guio.json sortida.mp4            # vídeo complet + portada
  python3 render_short.py guio.json sortida.mp4 --stills   # només un fotograma per escena, per revisar
  python3 render_short.py guio.json sortida.mp4 --audio musica.mp3

Format del guió: vegeu references/spec.md.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

W, H, FPS = 1080, 1920, 30
HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
# Zona que cap plataforma tapa (TikTok, Reels i Shorts): x 60-960, y 210-1600.
SAFE = (80, 220, 940, 1580)

THEMES = {
    "light": dict(bg="#EDF0EA", surface="#FAFBF7", ink="#1D2A22", muted="#5B675E", line="#D4DAD1",
                  accent="#36563C", accent_soft="#DCE7DD", shu="#C8432B", shu_soft="#F4DED6",
                  gold="#B97A00", good="#2F7D4A", good_soft="#DCEEDF", wave="#CFD9CE", grid="#C9D3C6"),
    "dark": dict(bg="#111814", surface="#18221C", ink="#E5ECE4", muted="#96A59A", line="#283A2F",
                 accent="#8CC9A0", accent_soft="#1F3428", shu="#FF6E4E", shu_soft="#3A211C",
                 gold="#F0BE4A", good="#6FD49A", good_soft="#15301F", wave="#1E2D24", grid="#2C4034"),
}


# Esdeveniments de so de l'escena que s'està generant: (tipus, segon dins l'escena, dades).
_EV = []


def ev(kind, t, **kw):
    _EV.append((kind, float(t), kw))


def fmt(text):
    """Escapa el text i converteix **paraula** en èmfasi vermell i \\n en salt de línia."""
    t = html.escape(str(text or ""))
    t = re.sub(r"\*\*(.+?)\*\*", r"<em>\1</em>", t)
    return t.replace("\n", "<br>")


def jp(word, kana=None):
    """Japonès amb furigana per sobre quan la paraula porta kanji."""
    word = html.escape(word)
    if kana and kana != word and re.search(r"[一-鿿]", word):
        return f"<ruby>{word}<rt>{html.escape(kana)}</rt></ruby>"
    return word


def big_size(text, base=430, width=820):
    """Mida de lletra perquè els caràcters grans càpiguen en una sola línia."""
    n = max(1, len(text))
    # Amb més d'un caràcter, més petit: si no, no hi cap el text del ganxo a sobre.
    return min(base if n == 1 else 340, int(width / n))


def anim(name, delay, dur=0.45, extra=""):
    return f'style="animation:{name} {dur}s cubic-bezier(.2,.8,.2,1) {delay}s both;{extra}"'


# ---------- plantilles d'escena ----------
# Cada funció retorna (html, durada_mínima_suggerida). Les animacions comencen a t=0
# de l'escena; `both` fa que l'element estigui amagat abans del seu retard.

def scene_hook(s):
    big = s.get("big")
    big_html = (f'<div class="t big kana" style="font-size:{big_size(big)}px;animation:zoom {s.get("duration", 2.5)}s linear both">'
                f'{html.escape(big)}</div>') if big else ""
    sub = f'<div class="t sub" {anim("up", .5)}>{fmt(s["sub"])}</div>' if s.get("sub") else ""
    # El títol ja és visible al primer fotograma: és el que decideix si la gent s'atura.
    return f'''<div class="stack center">
      <div class="t hook">{fmt(s["text"])}</div>
      {big_html}{sub}
    </div>''', 2.5


def scene_kanji(s):
    paths = s.get("paths") or []
    per, gap = s.get("stroke_time", 0.45), 0.1
    # Amb «question», l'escena fa de ganxo: la pregunta ja és al fotograma 0 i el traç comença tot seguit.
    t0 = 0.05 if s.get("question") else 0.3
    strokes = "".join(
        f'<path d="{html.escape(p)}" pathLength="1" style="animation:draw {per}s ease-in-out {t0 + i * (per + gap):.2f}s both"/>'
        for i, p in enumerate(paths))
    t_end = t0 + len(paths) * (per + gap)
    # Amb «question», el kanji sencer ja es veu en gris des del fotograma 0: la pantalla mai surt buida.
    ghost = ('<g class="ghost">' + "".join(f'<path d="{html.escape(p)}"/>' for p in paths) + '</g>') if s.get("question") else ""
    if paths:
        glyph = f'''<svg class="t strokes" viewBox="0 0 109 109">
          <g class="guide"><line x1="54.5" y1="0" x2="54.5" y2="109"/><line x1="0" y1="54.5" x2="109" y2="54.5"/></g>
          {ghost}<g class="ink">{strokes}</g></svg>'''
    else:
        glyph = f'<div class="t big kana" {anim("pop", .2, .5)}>{html.escape(s["k"])}</div>'
        t_end = 0.8
    reading = " · ".join(x for x in [s.get("reading"), s.get("romaji")] if x)
    ev("reveal", t_end)
    ev("voice", t_end + 0.3, text=s.get("say") or s.get("reading"))
    top = (f'<div class="t title">{fmt(s["question"])}</div>' if s.get("question")
           else f'<div class="t chip" {anim("up", 0)}>{fmt(s.get("label", "Kanji N5"))}</div>')
    parts = [top, glyph,
             f'<div class="t meaning" {anim("up", t_end)}>{fmt(s.get("meaning", ""))}</div>']
    if reading:
        parts.append(f'<div class="t reading kana" {anim("up", t_end + .35)}>{html.escape(reading)}</div>')
    if s.get("hint"):
        parts.append(f'<div class="t hint" {anim("up", t_end + .7)}>{fmt(s["hint"])}</div>')
    if s.get("teaser"):
        # Just quan surt la resposta és quan més gent marxa: deixa una porta oberta cap al que ve.
        parts.append(f'<div class="t tip" {anim("up", t_end + .3)}>{fmt(s["teaser"])}</div>')
    if s.get("question") and s.get("label"):
        parts.append(f'<div class="t chip" {anim("up", t_end + .9)}>{fmt(s["label"])}</div>')
    if s.get("strokes_label"):
        parts.insert(1, f'<div class="t small muted" {anim("up", .1)}>{fmt(s["strokes_label"])}</div>')
    return f'<div class="stack center">{"".join(parts)}</div>', t_end + 2.2


def scene_trio(s):
    """Fins a 3 hiragana que es tracen l'un darrere l'altre (repte «Hiragana en 21 días»).

    Els traços surten d'assets/kana-strokes.json (KanjiVG, CC BY-SA 3.0): cal el crèdit a la descripció."""
    data = json.loads((ASSETS / "kana-strokes.json").read_text())
    per, gap = float(s.get("stroke_time", 0.32)), 0.06
    t, cards = 0.1, []
    for it in s["items"]:
        paths = data[it["k"]]
        ink = "".join(f'<path d="{html.escape(p)}" pathLength="1" style="animation:draw {per}s ease-in-out '
                      f'{t + i * (per + gap):.2f}s both"/>' for i, p in enumerate(paths))
        ghost = "".join(f'<path d="{html.escape(p)}"/>' for p in paths)
        t += len(paths) * (per + gap)
        ev("voice", t, text=it.get("say") or it["k"])
        cards.append(f'''<div class="tcol"><svg class="t strokes" viewBox="0 0 109 109">
          <g class="guide"><line x1="54.5" y1="0" x2="54.5" y2="109"/><line x1="0" y1="54.5" x2="109" y2="54.5"/></g>
          <g class="ghost">{ghost}</g><g class="ink">{ink}</g></svg>
          <div class="t tro" {anim("up", t)}>{html.escape(it["romaji"])}</div></div>''')
        t += float(s.get("pause", 0.55))
    chip = f'<div class="t chip">{fmt(s["label"])}</div>' if s.get("label") else ""
    note = f'<div class="t hint" {anim("up", t)}>{fmt(s["note"])}</div>' if s.get("note") else ""
    return f'''<div class="stack center">{chip}<div class="t title">{fmt(s["title"])}</div>
        <div class="trio">{"".join(cards)}</div>{note}</div>''', t + float(s.get("hold", 1.6))


def scene_word(s):
    reveal = s.get("reveal_at", 1.2)
    ev("voice", 0.35, text=s.get("say") or s.get("kana") or s.get("jp"))
    ev("reveal", reveal)
    parts = []
    if s.get("label"):
        parts.append(f'<div class="t chip" {anim("up", 0)}>{fmt(s["label"])}</div>')
    parts.append(f'<div class="t word kana" {anim("pop", .05, .5)}>{jp(s["jp"], s.get("kana"))}</div>')
    if s.get("romaji"):
        parts.append(f'<div class="t reading" {anim("up", .45)}>{html.escape(s["romaji"])}</div>')
    parts.append(f'<div class="t meaning" {anim("up", reveal)}>{fmt(s.get("meaning", ""))}</div>')
    if s.get("note"):
        parts.append(f'<div class="t hint" {anim("up", reveal + .5)}>{fmt(s["note"])}</div>')
    return f'<div class="stack center">{"".join(parts)}</div>', reveal + 2.2


def scene_compare(s):
    def card(c, d):
        lab = f'<div class="t small muted">{fmt(c["label"])}</div>' if c.get("label") else ""
        return f'''<div class="card" {anim("pop", d, .5)}>
            <div class="t cmp kana">{html.escape(c["char"])}</div>
            <div class="t reading">{html.escape(c.get("romaji", ""))}</div>{lab}</div>'''
    title = f'<div class="t title" {anim("up", 0)}>{fmt(s["title"])}</div>' if s.get("title") else ""
    tip_at = s.get("tip_at", 1.6)
    ev("voice", 0.35, text=s["left"].get("say") or s["left"]["char"])
    ev("voice", 1.05, text=s["right"].get("say") or s["right"]["char"])
    tip = f'<div class="t tip" {anim("up", tip_at)}>{fmt(s["tip"])}</div>' if s.get("tip") else ""
    return f'''<div class="stack center">{title}
        <div class="row">{card(s["left"], .25)}{card(s["right"], .55)}</div>{tip}</div>''', tip_at + 3.2


def scene_quiz(s):
    opts = s["options"]
    ans = int(s["answer"])
    count = int(s.get("countdown", 3))
    t_rev = 0.9 + count
    items = []
    for i, o in enumerate(opts):
        d = 0.4 + i * 0.15
        if s.get("locked"):
            fx = f'animation:up .4s ease {d}s both'
            mark = ""
        elif i == ans:
            fx = f'animation:up .4s ease {d}s both, right .35s ease {t_rev}s both'
            mark = f'<span class="mark" {anim("stamp", t_rev, .4)}>〇</span>'
        else:
            fx = f'animation:up .4s ease {d}s both, fade .35s ease {t_rev}s both'
            mark = ""
        items.append(f'<div class="t opt" style="{fx}"><span class="optl">{"ABCD"[i]}</span>{fmt(o)}{mark}</div>')
    nums = "".join(
        f'<div class="num" style="animation:tick 1s linear {0.9 + k}s both">{count - k}</div>' for k in range(count))
    for k in range(count):
        ev("tick", 0.9 + k, last=k == count - 1)
    ev("reveal", t_rev)
    if not s.get("locked"):
        ev("voice", t_rev + 0.3, text=s.get("say") or s.get("prompt"))
    prompt = (f'<div class="t big kana q" style="font-size:{big_size(s["prompt"], 220 if s.get("locked") else 300)}px">'
              f'{html.escape(s["prompt"])}</div>') if s.get("prompt") else ""
    return f'''<div class="stack center">
        <div class="t title">{fmt(s.get("question", "¿Qué significa?"))}</div>
        {prompt}
        <div class="opts">{"".join(items)}</div>
        <div style="position:relative;align-self:stretch;display:flex;justify-content:center"><div class="count">{nums}</div>{('<div style="position:absolute;left:0;right:0;top:0;display:flex;justify-content:center">' + locked(s, t_rev, True) + '</div>') if s.get("locked") else ""}</div></div>''', t_rev + 2.0


def scene_list(s):
    step = s.get("step", 1.3)
    rows = []
    for i, it in enumerate(s["items"]):
        d = 0.5 + i * step
        # El primer element ja és a la pantalla al fotograma 0: el títol sol no fa que la gent s'aturi.
        fx = "" if i == 0 else anim("up", d - step)
        ev("voice", 0.3 if i == 0 else d - step + 0.2, text=it.get("say") or it.get("kana") or it["jp"])
        rom = f'<span class="lr">{html.escape(it.get("romaji", ""))}</span>' if it.get("romaji") else ""
        rows.append(f'''<div class="t li" {fx}>
            <span class="lj kana">{jp(it["jp"], it.get("kana"))}</span>
            <span class="lm">{fmt(it.get("meaning", ""))}{rom}</span></div>''')
    return f'''<div class="stack">
        <div class="t title left">{fmt(s["title"])}</div>
        <div class="list">{"".join(rows)}</div></div>''', 0.5 + (len(s["items"]) - 1) * step + 1.8


def scene_text(s):
    sub = f'<div class="t sub" {anim("up", .5)}>{fmt(s["sub"])}</div>' if s.get("sub") else ""
    big = (f'<div class="t big kana" {anim("pop", .15, .5, f"font-size:{big_size(s['big'])}px")}>'
           f'{html.escape(s["big"])}</div>') if s.get("big") else ""
    return f'''<div class="stack center">
        <div class="t hook" {anim("up", 0)}>{fmt(s["text"])}</div>{big}{sub}</div>''', 2.8


def scene_cta(s):
    url = f'<div class="t url" {anim("up", .9)}>{html.escape(s["url"])}</div>' if s.get("url") else ""
    return f'''<div class="stack center">
        <img class="t logo" src="logo.png" {anim("pop", .05, .55)}>
        <div class="t hook" {anim("up", .35)}>{fmt(s.get("text", "Haz el **test de 2 minutos**"))}</div>
        <div class="t sub" {anim("up", .65)}>{fmt(s.get("sub", "Gratis · enlace en el perfil"))}</div>
        {url}</div>''', 3.0


# ---------- escenes de «respon abans que surti» ----------
# Totes tres segueixen el mateix ritme que el quiz: la pregunta i la imatge ja hi són al
# fotograma 0, compte enrere des de 0,9 s i la resposta just quan s'acaba.

def locked(s, t_rev, compact=False):
    """`locked`: la resposta no surt al vídeo (un vídeo de cada dos): porta a Senri."""
    l = s["locked"] if isinstance(s.get("locked"), dict) else {}
    if compact:  # quiz: les opcions ja ocupen la pantalla; una sola línia on hi havia el compte
        return f'<div class="t tip" {anim("pop", t_rev, .5)}>{fmt(l.get("text", "La respuesta, en **Senri**"))}</div>'
    return (f'<div class="t meaning" {anim("pop", t_rev, .5)}>{fmt(l.get("text", "La respuesta, en **Senri**"))}</div>'
            f'<div class="t hint" {anim("up", t_rev + .35)}>{fmt(l.get("sub", "y 5 más como esta · enlace en el perfil"))}</div>')


def countdown(count, start=0.9):
    nums = "".join(f'<div class="num" style="animation:tick 1s linear {start + k}s both">{count - k}</div>'
                   for k in range(count))
    for k in range(count):
        ev("tick", start + k, last=k == count - 1)
    ev("reveal", start + count)
    return f'<div class="count">{nums}</div>', start + count


def ruby(text):
    """Frase amb furigana en el format de tools/grammar-es.txt: 田中{たなか}です → <ruby>."""
    out, pos = [], 0
    for m in re.finditer(r"([一-鿿々]+)\{([^}]+)\}", text):
        out.append(html.escape(text[pos:m.start()]))
        out.append(f"<ruby>{html.escape(m.group(1))}<rt>{html.escape(m.group(2))}</rt></ruby>")
        pos = m.end()
    out.append(html.escape(text[pos:]))
    return "".join(out).replace("\n", "<br>")


# Il·lustracions: Fluent Emoji (Flat) de Microsoft, llicència MIT (assets/emoji/LICENSE-fluentui-emoji.txt).
EMOJI = ASSETS / "emoji"


def icon_svg(name):
    f = EMOJI / f"{name}.svg"
    if not f.exists():
        sys.exit(f"Icona desconeguda «{name}». Icones: {', '.join(sorted(x.stem for x in EMOJI.glob('*.svg')))}")
    return f'<img class="t icon" src="{f.as_uri()}">'


def scene_guess(s):
    """Imatge o paraula → l'espectador diu què és abans que surti la resposta."""
    # `delay`: 0–delay s només la pregunta (format «agressiu»); després la paraula i el compte.
    delay = float(s.get("delay", 0))
    cd, t_rev = countdown(int(s.get("countdown", 3)), 0.9 + delay)
    if not s.get("locked"):
        ev("voice", t_rev + 0.3, text=s.get("say") or s.get("kana") or s.get("jp"))
    if s.get("icon"):
        shown = f'<div class="pic">{icon_svg(s["icon"])}</div>'
        answer = f'<div class="t word kana" {anim("pop", t_rev, .5)}>{jp(s["jp"], s.get("kana"))}</div>'
        extra = [x for x in [s.get("romaji"), s.get("meaning")] if x]
        answer += f'<div class="t reading" {anim("up", t_rev + .35)}>{fmt(" · ".join(extra))}</div>' if extra else ""
    else:
        fx = anim("pop", delay, .5, f'font-size:{big_size(s["jp"], 300)}px') if delay else f'style="font-size:{big_size(s["jp"], 300)}px"'
        shown = f'<div class="t big kana q" {fx}>{html.escape(s["jp"])}</div>'
        answer = f'<div class="t meaning" {anim("pop", t_rev, .5)}>{fmt(s.get("meaning", ""))}</div>'
        if s.get("romaji"):
            answer += f'<div class="t reading" {anim("up", t_rev + .35)}>{html.escape(s["romaji"])}</div>'
    if s.get("note"):
        answer += f'<div class="t hint" {anim("up", t_rev + .8)}>{fmt(s["note"])}</div>'
    end = t_rev + 2.6
    if s.get("locked"):
        answer = locked(s, t_rev)
    elif s.get("example"):
        # Frase curta d'exemple de Senri (furigana, traducció i veu) després de la resposta.
        x = s["example"]
        t_ex = t_rev + float(x.get("at", 1.6))
        answer += (f'<div class="t ex" {anim("up", t_ex)}><div class="exj kana">{ruby(x["jp"])}</div>'
                   f'<div class="exe">{fmt(x.get("es", ""))}</div></div>')
        ev("voice", t_ex + 0.25, text=x.get("say") or re.sub(r"\{[^}]*\}", "", x["jp"]))
        end = t_ex + float(x.get("hold", 3.6))
    # Amb `delay`, la pregunta és el ganxo del fotograma 0: gran, com un `hook`.
    qcls = "hook" if delay else "title"
    return f'''<div class="stack center"><div class="t {qcls}">{fmt(s.get("question", "¿Cómo se dice en japonés?"))}</div>
        {shown}<div class="reveal">{cd}<div class="ans">{answer}</div></div></div>''', end


SIGN_STYLES = {
    # Rètol d'estació (groc, lletra negra), pissarra de cafeteria i placa de porta.
    "estacion": dict(bg="#F4C430", fg="#141414", border="#141414", radius=18),
    "pizarra": dict(bg="#24382B", fg="#F3F1E7", border="#8A6A44", radius=14),
    "placa": dict(bg="#FAFAF7", fg="#1D2A22", border="#9AA39C", radius=40),
}


def scene_sign(s):
    """Un rètol de la vida real dibuixat: l'espectador el llegeix i, després del compte, surt la traducció."""
    st = SIGN_STYLES[s.get("style", "estacion")]
    cd, t_rev = countdown(int(s.get("countdown", 3)))
    rows = []
    for i, r in enumerate(s["rows"]):
        ev("voice", t_rev + 0.3 + i * 1.2, text=r.get("say") or r["jp"])
        side = html.escape(r.get("arrow", "") or r.get("price", ""))
        rows.append(f'''<div class="srow"><span class="sjp kana">{html.escape(r["jp"])}</span><span class="sside">{side}</span></div>
          <div class="smean" {anim("up", t_rev)}>{fmt(r.get("meaning", ""))}<span>{html.escape(r.get("romaji", ""))}</span></div>''')
    sign = (f'<div class="t sign" style="background:{st["bg"]};color:{st["fg"]};border-color:{st["border"]};'
            f'border-radius:{st["radius"]}px">{"".join(rows)}</div>')
    note = f'<div class="t hint" {anim("up", t_rev + .8)}>{fmt(s["note"])}</div>' if s.get("note") else ""
    # `series`: xip de dalt per a sèries numerades («Sobrevive en Japón #1»), visible des del fotograma 0.
    chip = f'<div class="t chip">{fmt(s["series"])}</div>' if s.get("series") else ""
    return f'''<div class="stack center">{chip}<div class="t title">{fmt(s.get("question", "¿Puedes leer este cartel?"))}</div>
        {sign}{cd}{note}</div>''', t_rev + float(s.get("tail", 3.0))


def scene_combo(s):
    """Kanji com a suma de dibuixos: A + B = ? i, després del compte, el resultat."""
    cd, t_rev = countdown(int(s.get("countdown", 3)))
    parts = []
    for i, p in enumerate(s["parts"]):
        if i:
            parts.append('<div class="plus">+</div>')
        parts.append(f'<div class="card small"><div class="t cmp kana">{html.escape(p["k"])}</div>'
                     f'<div class="t small muted">{fmt(p.get("meaning", ""))}</div></div>')
    r = s["result"]
    ev("voice", t_rev + 0.3, text=r.get("say") or r.get("reading") or r["k"])
    reading = " · ".join(x for x in [r.get("reading"), r.get("romaji")] if x)
    res = (f'<div class="t big kana" {anim("pop", t_rev, .5, "font-size:300px")}>{html.escape(r["k"])}</div>'
           f'<div class="t meaning" {anim("up", t_rev + .3)}>{fmt(r.get("meaning", ""))}</div>')
    if reading:
        res += f'<div class="t reading kana" {anim("up", t_rev + .55)}>{html.escape(reading)}</div>'
    if s.get("hint"):
        res += f'<div class="t hint" {anim("up", t_rev + .9)}>{fmt(s["hint"])}</div>'
    return f'''<div class="stack center"><div class="t title">{fmt(s.get("question", "¿Qué kanji sale?"))}</div>
        <div class="row combo">{"".join(parts)}</div><div class="reveal">{cd}<div class="ans">{res}</div></div></div>''', t_rev + 3.0


# Carpeta del guió: les captures de l'escena `app` hi són relatives.
SPEC_DIR = Path(".")


def png_size(path):
    import struct
    with open(path, "rb") as fh:
        head = fh.read(24)
    return struct.unpack(">II", head[16:24])


def scene_app(s):
    """Captures reals de l'app (scripts/app_capture.py) dins d'un marc, que canvien als segons marcats.

    Sèrie «¿Sabías que Senri hace esto?»: el títol (el problema) i la primera captura són visibles al
    fotograma 0; cada captura següent apareix al seu `at`. Una captura amb `title` canvia el títol."""
    if s.get("clip"):
        return scene_app_clip(s)
    shots = s["shots"]
    paths = [(SPEC_DIR / x["src"]).resolve() for x in shots]
    for f in paths:
        if not f.exists():
            sys.exit(f"Escena app: no trobo la captura {f}")
    w0, h0 = png_size(paths[0])
    fw = int(s.get("width", 860))
    fh = round(h0 * fw / w0)
    imgs, titles = [], []
    title_at = [(0.0, s.get("title", ""))] + [(float(x["at"]), x["title"]) for x in shots if x.get("title")]
    for i, (x, f) in enumerate(zip(shots, paths)):
        at = float(x.get("at", 0))
        anim = x.get("anim", "show")
        # «cut»: la imatge surt de cop, sense fos (seqüències de traçat amb shots.json d'app_capture.py)
        st = ("" if i == 0 else f'style="animation:show 0s linear {at}s both"' if anim == "cut"
              else f'style="animation:{anim} .2s ease-out {at}s both"')
        imgs.append(f'<img src="{f.as_uri()}" {st}>')
        if x.get("say"):
            ev("voice", at + float(x.get("say_at", 0.6)), text=x["say"])
        if x.get("chime"):
            ev("reveal", at)
    for i, (at, text) in enumerate(title_at):
        anims = [] if i == 0 else [f"up .45s cubic-bezier(.2,.8,.2,1) {at + .15}s both"]
        if i + 1 < len(title_at):
            anims.append(f"hide .12s ease-in {title_at[i + 1][0]}s forwards")
        st = f'style="animation:{", ".join(anims)}"' if anims else ""
        titles.append(f'<div class="t title" {st}>{fmt(text)}</div>')
    chip = f'<div class="t chip">{fmt(s["series"])}</div>' if s.get("series") else ""
    last = max(float(x.get("at", 0)) for x in shots)
    dur = last + float(s.get("hold", 5.0))
    if s.get("fullscreen"):
        return scene_app_full(s, imgs, title_at), dur
    frame = f'<div class="t appframe" style="width:{fw}px;height:{fh}px">{"".join(imgs)}</div>'
    return (f'<div class="stack center">{chip}<div class="apptitles">{"".join(titles)}</div>{frame}</div>', dur)


def scene_app_full(s, imgs, title_at):
    """L'app a pantalla sencera (captures de 1080×1920 amb app_capture.py --full), sense marc:
    subtítols en una franja fosca (com els de TikTok), un toc on es prem i un requadre que ressalta."""
    caps = []
    ys = [float(s.get("title_y", 1180))] + [float(x.get("title_y", s.get("title_y", 1180)))
                                             for x in s["shots"] if x.get("title")]
    for i, ((at, text), y) in enumerate(zip(title_at, ys)):
        anims = [] if i == 0 else [f"up .4s cubic-bezier(.2,.8,.2,1) {at + .15}s both"]
        if i + 1 < len(title_at):
            anims.append(f"hide .12s ease-in {title_at[i + 1][0]}s forwards")
        st = f"top:{y}px;" + (f'animation:{", ".join(anims)}' if anims else "")
        chip = (f'<span class="capchip">{fmt(s["series"])}</span>' if i == 0 and s.get("series") else "")
        caps.append(f'<div class="t cap" style="{st}">{chip}<span class="captext">{fmt(text)}</span></div>')
    marks = []
    for m in s.get("marks", []):
        at = float(m["at"])
        if m["type"] == "tap":
            marks.append(f'<div class="tap" style="left:{m["x"] - 70}px;top:{m["y"] - 70}px;animation:tap .7s ease-out {at}s both"></div>')
        elif m["type"] == "box":
            marks.append(f'<div class="hl" style="left:{m["x"]}px;top:{m["y"]}px;width:{m["w"]}px;height:{m["h"]}px;'
                         f'animation:pop .45s cubic-bezier(.2,.8,.2,1) {at}s both"></div>')
    return f'<div class="appfull">{"".join(imgs)}{"".join(marks)}</div>{"".join(caps)}'


def scene_app_clip(s):
    """`clip`: una gravació de l'app (mp4 de 1080×1920 a 30 fps, app_capture.py --mode rain) a pantalla sencera,
    amb subtítols (`caps`: text, at i y) que es van substituint."""
    src = (SPEC_DIR / s["clip"]).resolve()
    if not src.exists():
        sys.exit(f"Escena app: no trobo la gravació {src}")
    frames = Path(tempfile.mkdtemp(prefix="clip-"))
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-r", str(FPS), "-q:v", "2", str(frames / "%04d.jpg")])
    n = len(list(frames.glob("*.jpg")))
    dur = min(float(s.get("duration") or n / FPS), n / FPS)
    caps = s["caps"]
    out = []
    for i, x in enumerate(caps):
        at = float(x.get("at", 0))
        anims = [] if i == 0 else [f"up .4s cubic-bezier(.2,.8,.2,1) {at + .15}s both"]
        if i + 1 < len(caps):
            anims.append(f"hide .12s ease-in {caps[i + 1]['at']}s forwards")
        chip = f'<span class="capchip">{fmt(s["series"])}</span>' if i == 0 and s.get("series") else ""
        out.append(f'<div class="t cap" style="top:{x.get("y", 1180)}px;animation:{", ".join(anims) or "none"}">{chip}'
                   f'<span class="captext">{fmt(x["text"])}</span></div>')
        if x.get("say"):
            ev("voice", at + float(x.get("say_at", 0.3)), text=x["say"])
    for t in s.get("chimes", []):
        ev("reveal", float(t))
    # L'animació invisible fa que els fotogrames es vagin demanant fins al final de la gravació.
    return (f'<div class="appfull"><img id="clip" src="{(frames / "0001.jpg").as_uri()}" data-dir="{frames.as_uri()}" data-n="{n}">'
            f'<i style="animation:show {dur - 0.05}s linear both"></i></div>{"".join(out)}', dur)


SCENES = dict(hook=scene_hook, kanji=scene_kanji, trio=scene_trio, word=scene_word, compare=scene_compare,
              quiz=scene_quiz, list=scene_list, text=scene_text, cta=scene_cta,
              guess=scene_guess, sign=scene_sign, combo=scene_combo, app=scene_app)


def css(theme):
    c = THEMES[theme]
    f = (ASSETS / "fonts").as_uri()
    x0, y0, x1, y1 = SAFE
    return f"""
@font-face{{font-family:'Klee One';font-weight:400;src:url('{f}/klee-one-400.v1.woff2')}}
@font-face{{font-family:'Klee One';font-weight:600;src:url('{f}/klee-one-600.v1.woff2')}}
@font-face{{font-family:'Zen Kaku Gothic New';font-weight:400;src:url('{f}/zen-kaku-400.v1.woff2')}}
@font-face{{font-family:'Zen Kaku Gothic New';font-weight:500;src:url('{f}/zen-kaku-500.v1.woff2')}}
@font-face{{font-family:'Zen Kaku Gothic New';font-weight:700;src:url('{f}/zen-kaku-700.v1.woff2')}}
*{{box-sizing:border-box}} html,body{{margin:0}}
ruby{{ruby-align:center}} rt{{letter-spacing:0;text-align:center}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:{c['bg']};color:{c['ink']};
  font-family:'Zen Kaku Gothic New','Noto Sans CJK JP',sans-serif;font-weight:500;position:relative}}
.kana{{font-family:'Klee One','Noto Serif CJK JP',serif;font-weight:600}}
em{{font-style:normal;color:{c['shu']}}}
.waves{{position:absolute;left:0;right:0;bottom:0;height:520px;opacity:.9}}
.brand{{position:absolute;left:{x0}px;top:{y0}px;display:flex;align-items:center;gap:16px;font-weight:700;font-size:34px;color:{c['accent']}}}
.brand img{{width:58px;height:58px;border-radius:14px}}
.safe{{position:absolute;left:{x0}px;top:{y0 + 90}px;width:{x1 - x0}px;height:{y1 - y0 - 90}px;display:flex;align-items:center;justify-content:center}}
.stack{{display:flex;flex-direction:column;gap:34px;width:100%}}
.center{{align-items:center;text-align:center}}
.hook{{font-weight:700;font-size:84px;line-height:1.12;letter-spacing:-1px;text-wrap:balance}}
.title{{font-weight:700;font-size:64px;line-height:1.15;text-wrap:balance}}
.title.left{{text-align:left}}
.sub{{font-size:46px;color:{c['muted']};line-height:1.3}}
.big{{font-size:430px;line-height:1;color:{c['accent']};white-space:nowrap}}
.big.q{{font-size:300px}}
.word{{font-size:190px;line-height:1.1;color:{c['accent']}}}
.word rt{{font-size:58px;color:{c['muted']};font-weight:400}}
.meaning{{font-weight:700;font-size:96px;line-height:1.1}}
.reading{{font-size:56px;color:{c['muted']}}}
.hint{{font-size:44px;color:{c['muted']};line-height:1.35;max-width:820px}}
.small{{font-size:38px}} .muted{{color:{c['muted']}}}
.chip{{align-self:center;background:{c['accent_soft']};color:{c['accent']};border-radius:999px;padding:10px 30px;font-size:38px;font-weight:700}}
.strokes{{width:600px;height:600px;background:{c['surface']};border:3px solid {c['line']};border-radius:36px}}
.strokes .guide line{{stroke:{c['grid']};stroke-width:.6;stroke-dasharray:2 2}}
.strokes .ghost path{{fill:none;stroke:{c['grid']};stroke-width:4.2;stroke-linecap:round;stroke-linejoin:round}}
.strokes .ink path{{fill:none;stroke:{c['ink']};stroke-width:4.2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 2;stroke-dashoffset:1}}
.trio{{display:flex;gap:22px;justify-content:center;width:100%}}
.tcol{{display:flex;flex-direction:column;align-items:center;gap:18px}}
.trio .strokes{{width:270px;height:270px;border-radius:28px}}
.trio .strokes path{{stroke-width:5.4}}
.tro{{font-size:64px;font-weight:700;color:{c['accent']}}}
.row{{display:flex;gap:40px;justify-content:center}}
.card{{background:{c['surface']};border:3px solid {c['line']};border-radius:40px;padding:40px 30px 34px;width:390px;display:flex;flex-direction:column;align-items:center;gap:14px}}
.cmp{{font-size:270px;line-height:1;color:{c['accent']}}}
.tip{{background:{c['shu_soft']};border-radius:28px;padding:28px 36px;font-size:48px;line-height:1.3;max-width:860px}}
.opts{{display:flex;flex-direction:column;gap:22px;width:100%}}
.opt{{position:relative;display:flex;align-items:center;gap:26px;background:{c['surface']};border:3px solid {c['line']};border-radius:28px;padding:26px 34px;font-size:52px;font-weight:700;text-align:left}}
.optl{{width:64px;height:64px;border-radius:50%;background:{c['accent_soft']};color:{c['accent']};display:flex;align-items:center;justify-content:center;font-size:36px;flex:none}}
.mark{{position:absolute;right:30px;top:50%;margin-top:-50px;font-size:100px;line-height:1;color:{c['shu']}}}
.count{{position:relative;height:120px;width:120px}}
.num{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:96px;font-weight:700;color:{c['gold']}}}
.list{{display:flex;flex-direction:column;gap:26px}}
.li{{display:flex;align-items:center;gap:36px;background:{c['surface']};border:3px solid {c['line']};border-radius:28px;padding:22px 34px}}
.lj{{font-size:84px;color:{c['accent']};min-width:300px;line-height:1.15}}
.lj rt{{font-size:30px;color:{c['muted']};font-weight:400}}
.lm{{display:flex;flex-direction:column;font-size:50px;font-weight:700;line-height:1.15}}
.lr{{font-size:36px;font-weight:500;color:{c['muted']}}}
.logo{{width:260px;height:260px;border-radius:60px}}
.url{{font-size:42px;color:{c['accent']};font-weight:700}}
.pic{{width:520px;height:520px;background:{c['surface']};border:3px solid {c['line']};border-radius:48px;display:flex;align-items:center;justify-content:center}}
.icon{{width:380px;height:380px;animation:zoom 4.5s linear both}}
.reveal{{position:relative;width:100%;display:flex;flex-direction:column;align-items:center}}
.reveal .count{{position:absolute;top:0;left:50%;margin-left:-60px}}
.ex{{margin-top:18px;background:{c['surface']};border:3px solid {c['line']};border-radius:32px;padding:26px 34px;max-width:900px;text-align:center}}
.exj{{font-size:64px;line-height:1.5}}
.exj rt{{font-size:28px;color:{c['muted']}}}
.exe{{font-size:40px;color:{c['muted']};margin-top:6px}}
.ans{{display:flex;flex-direction:column;align-items:center;gap:22px;min-height:120px}}
.sign{{width:100%;border:8px solid;padding:34px 50px;display:flex;flex-direction:column;gap:8px;box-shadow:0 18px 0 rgba(0,0,0,.12)}}
.srow{{display:flex;align-items:center;justify-content:space-between;gap:30px}}
.sjp{{font-size:120px;line-height:1.15}}
.sside{{font-size:84px;font-weight:700}}
.smean{{display:flex;gap:22px;align-items:baseline;justify-content:flex-start;background:{c['shu_soft']};color:{c['ink']};border-radius:18px;padding:8px 24px;font-size:48px;font-weight:700;margin-bottom:14px}}
.smean span{{font-size:36px;font-weight:500;color:{c['muted']}}}
.combo{{align-items:center;gap:22px}}
.card.small{{width:300px;padding:30px 20px 24px}}
.card.small .cmp{{font-size:200px}}
.plus{{font-size:110px;font-weight:700;color:{c['muted']}}}
.apptitles{{display:grid;width:100%}}
.apptitles .title{{grid-area:1/1;align-self:center}}
.appframe{{position:relative;border-radius:44px;overflow:hidden;border:6px solid {c['ink']};box-shadow:0 22px 0 rgba(0,0,0,.10);background:{c['surface']}}}
.appframe img{{position:absolute;left:0;top:0;width:100%;height:100%;display:block}}
.appfull{{position:absolute;inset:0}}
.appfull img{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;display:block}}
.cap{{position:absolute;left:{x0}px;width:{x1 - x0}px;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center}}
.captext{{background:rgba(22,32,26,.93);color:#fff;font-weight:700;font-size:62px;line-height:1.18;padding:22px 34px;border-radius:26px;box-shadow:0 12px 30px rgba(0,0,0,.18);text-wrap:balance}}
.captext em{{color:#FFC94A}}
.capchip{{background:{c['accent']};color:#fff;border-radius:999px;padding:10px 28px;font-size:36px;font-weight:700}}
.tap{{position:absolute;width:140px;height:140px;border-radius:50%;background:rgba(255,255,255,.55);border:6px solid rgba(22,32,26,.5)}}
.hl{{position:absolute;border:8px solid {c['shu']};border-radius:28px;box-shadow:0 0 0 9999px rgba(0,0,0,.0)}}
@keyframes tap{{0%{{opacity:0;transform:scale(.4)}}25%{{opacity:1;transform:scale(1)}}100%{{opacity:0;transform:scale(1.5)}}}}
@keyframes show{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes slide{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:none}}}}
@keyframes hide{{to{{opacity:0}}}}
@keyframes up{{from{{opacity:0;transform:translateY(46px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{0%{{opacity:0;transform:scale(.6)}}70%{{opacity:1;transform:scale(1.06)}}100%{{transform:scale(1)}}}}
@keyframes zoom{{from{{transform:scale(1)}}to{{transform:scale(1.07)}}}}
@keyframes draw{{0%{{stroke-dashoffset:1;opacity:0}}1%{{opacity:1}}100%{{stroke-dashoffset:0;opacity:1}}}}
@keyframes fade{{to{{opacity:.35}}}}
@keyframes right{{to{{background:{c['good_soft']};border-color:{c['good']}}}}}
@keyframes stamp{{0%{{opacity:0;transform:scale(1.8) rotate(-12deg)}}100%{{opacity:1;transform:scale(1) rotate(-8deg)}}}}
@keyframes tick{{0%{{opacity:0;transform:scale(1.4)}}15%{{opacity:1;transform:scale(1)}}85%{{opacity:1}}100%{{opacity:0}}}}
"""


def waves_svg(theme):
    c = THEMES[theme]["wave"]
    circles = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for cx, cy in [(60, 60), (0, 30), (120, 30)] for r in (56, 42, 28, 14))
    return f'''<svg class="waves" width="{W}" height="520"><defs>
      <pattern id="s" width="120" height="60" patternUnits="userSpaceOnUse"><g fill="none" stroke="{c}" stroke-width="3">{circles}</g></pattern>
      <linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
      <mask id="m"><rect width="{W}" height="520" fill="url(#g)"/></mask></defs>
      <rect width="{W}" height="520" fill="url(#s)" mask="url(#m)"/></svg>'''


def page(scene, theme, brand=True):
    body, auto = SCENES[scene["type"]](scene)
    if scene.get("fullscreen"):
        # Pantalla sencera (escena app): sense ones, logo ni zona centrada; l'app ocupa tot el vídeo.
        doc = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{css(theme)}</style></head>
<body>{body}</body></html>'''
        return doc, auto
    head = '<div class="brand"><img src="logo.png">Senri</div>' if brand and scene["type"] != "cta" else ""
    doc = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{css(theme)}</style></head>
<body>{waves_svg(theme)}{head}<div class="safe">{body}</div></body></html>'''
    return doc, auto


FREEZE_JS = """async () => {
  await document.fonts.ready;
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const anims = document.getAnimations();
  anims.forEach(a => a.pause());
  const clip = document.getElementById('clip');
  window.__seek = async ms => {
    anims.forEach(a => { a.currentTime = ms; });
    if (!clip) return;
    const i = Math.min(Number(clip.dataset.n), Math.floor(ms * 30 / 1000 + 0.01) + 1);
    clip.src = `${clip.dataset.dir}/${String(i).padStart(4, '0')}.jpg`;
    await clip.decode();
  };
  let end = 0;
  anims.forEach(a => { const t = a.effect.getComputedTiming(); end = Math.max(end, t.endTime); });
  return end;
}"""

CHECK_JS = """([x0, y0, x1, y1]) => {
  const out = [];
  document.querySelectorAll('.t').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width === 0) return;
    if (r.left < x0 - 1 || r.right > x1 + 1 || r.top < y0 - 1 || r.bottom > y1 + 1)
      out.push(`${el.className.split(' ').slice(0,2).join('.')} «${el.textContent.trim().slice(0, 30)}» surt de la zona segura`);
    if (el.scrollWidth > el.clientWidth + 2) out.push(`${el.className} «${el.textContent.trim().slice(0, 30)}» no hi cap`);
  });
  return out;
}"""


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit(f"ffmpeg ha fallat:\n{p.stderr[-2000:]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("out")
    ap.add_argument("--stills", action="store_true", help="només un fotograma per escena (revisió ràpida)")
    ap.add_argument("--audio", help="àudio opcional (s'escurça al vídeo i s'hi fa un fos de sortida)")
    ap.add_argument("--crf", default="20")
    ap.add_argument("--senri", default="/home/claude/senri",
                    help="repositori de Senri: la veu japonesa surt dels seus àudios (audio/index.json)")
    ap.add_argument("--no-voice", action="store_true", help="sense la pronunciació japonesa")
    ap.add_argument("--no-sfx", action="store_true", help="sense tic-tac ni efectes")
    a = ap.parse_args()

    global SPEC_DIR
    SPEC_DIR = Path(a.spec).resolve().parent
    spec = json.loads(Path(a.spec).read_text())
    theme = spec.get("theme", "light")
    brand = spec.get("brand", True)
    scenes = spec["scenes"]
    for i, s in enumerate(scenes):
        if s.get("type") not in SCENES:
            sys.exit(f"Escena {i}: tipus desconegut «{s.get('type')}». Tipus: {', '.join(SCENES)}")

    from playwright.sync_api import sync_playwright

    out = Path(a.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="short-"))
    shutil.copy(ASSETS / "logo.png", work / "logo.png")
    warnings, files, total = [], [], 0.0
    events = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        pg = browser.new_page(viewport={"width": W, "height": H})
        for i, s in enumerate(scenes):
            _EV.clear()
            doc, auto = page(s, theme, brand)
            if i:
                events.append(("whoosh", total, {}))
            scene_start = total
            f = work / f"scene{i}.html"
            f.write_text(doc)
            pg.goto(f.as_uri())
            end_ms = pg.evaluate(FREEZE_JS)
            dur = float(s.get("duration") or max(auto, end_ms / 1000 + 0.8))
            total += dur
            events += [(k, scene_start + tt, kw) for k, tt, kw in _EV if tt < dur]
            pg.evaluate(f"window.__seek({end_ms + 1})")
            for w in pg.evaluate(CHECK_JS, list(SAFE)):
                warnings.append(f"escena {i} ({s['type']}): {w}")

            if a.stills:
                still = out.with_name(f"{out.stem}-escena{i}.jpg")
                pg.screenshot(path=str(still), type="jpeg", quality=90)
                files.append(still)
                if i == 0:
                    pg.evaluate("window.__seek(0)")
                    pg.screenshot(path=str(out.with_name(f"{out.stem}-primer-fotograma.jpg")), type="jpeg", quality=90)
                continue

            tmp = work / f"s{i}.tmp.mp4"
            enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                    "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", a.crf,
                                    "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
            last = None
            for fr in range(round(dur * FPS)):
                ms = fr * 1000 / FPS
                if last is None or ms <= end_ms + 1000 / FPS:
                    pg.evaluate(f"window.__seek({ms})")
                    last = pg.screenshot(type="jpeg", quality=92)
                    if i == 0 and fr == 0:
                        (out.with_name(f"{out.stem}-portada.jpg")).write_bytes(last)
                enc.stdin.write(last)
            enc.stdin.close()
            if enc.wait() != 0:
                sys.exit(f"ffmpeg ha fallat a l'escena {i}")
            tmp.rename(work / f"s{i}.mp4")
            files.append(work / f"s{i}.mp4")
        browser.close()

    if a.stills:
        print(json.dumps({"stills": [str(x) for x in files], "durada_total_s": round(total, 1), "avisos": warnings},
                         ensure_ascii=False, indent=2))
        return

    lst = work / "list.txt"
    lst.write_text("".join(f"file '{x}'\n" for x in files))
    video = work / "video.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video)])
    if spec.get("progress", True):
        # Barra fina just a sobre del logo que avança durant tot el vídeo: dona moviment des del
        # primer fotograma i diu «és curt, queda poc».
        bar_color = THEMES[theme]["accent"].lstrip("#")
        barred = work / "barred.mp4"
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-f", "lavfi",
             "-i", f"color=c=0x{bar_color}:s={W}x10:r={FPS}",
             "-filter_complex", f"[0:v][1:v]overlay=x='-w+w*t/{total:.3f}':y=196:shortest=1:eval=frame,format=yuv420p",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", a.crf, "-r", str(FPS), str(barred)])
        video = barred
    tmp_out = out.with_name(out.stem + ".tmp.mp4")
    if not a.no_sfx or not a.no_voice:
        from sound import build_track
        mixed, used_voice, missing = build_track(events, total, work, music=a.audio, senri=a.senri,
                                                 voice=not a.no_voice, sfx=not a.no_sfx)
        if missing:
            warnings.append("sense àudio de Senri per a: " + ", ".join(missing))
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(mixed), "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(tmp_out)])
        if used_voice:
            warnings.append("porta veu japonesa: posa «Voz: VOICEVOX:春日部つむぎ» a la descripció")
    elif a.audio:
        fade = max(total - 1.5, 0)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", a.audio, "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-af", f"afade=t=out:st={fade}:d=1.5", "-shortest",
             "-movflags", "+faststart", str(tmp_out)])
    else:
        # Pista d'àudio silenciosa: algunes plataformes no deixen afegir-hi música si el vídeo no en té cap.
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(tmp_out)])
    tmp_out.rename(out)
    shutil.rmtree(work, ignore_errors=True)
    print(json.dumps({"video": str(out), "portada": str(out.with_name(f"{out.stem}-portada.jpg")),
                      "durada_s": round(total, 1), "avisos": warnings}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
