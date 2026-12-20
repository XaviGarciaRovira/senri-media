#!/usr/bin/env python3
"""Captures reals de l'app Senri per a l'escena `app` de render_short.py (sèrie «¿Sabías que Senri hace esto?»).

Serveix l'app des del repositori local, hi posa un progrés de prova (tots els kana apresos i
una paraula amb una sola cara pendent), comença la sessió i fa captures mentre s'escriu una
resposta i després del full de correcció («¿Por qué?»).

Ús (el «Per què?» d'una errada):
  python3 app_capture.py --repo /home/claude/senri --out carpeta/ \
      --word w:197 --facet prod --type kite --theme light

Escriu carpeta/01.png (exercici buit), 02.png… (cada lletra escrita) i l'última amb la correcció.
Les captures tenen totes la mateixa mida (retall `--clip y,alçada` en píxels CSS d'un mòbil de 430×760),
o, amb `--full`, la pantalla sencera a 1080×1920 (el vídeo sencer és l'app, sense marc).
"""
import argparse
import asyncio
import functools
import http.server
import threading
from pathlib import Path

SEED = """async ([W, facet, theme, lang]) => {
  const d = await import('/js/data.js');
  const store = await import('/js/store.js');
  const now = Date.now(), far = now + 400 * 864e5, past = now - 30 * 864e5;
  const good = { s: 300, d: 3, reps: 8, lapses: 0, last: past, due: far };
  const cards = {}, intro = [];
  for (const k of d.KANA) { intro.push(k.id); for (const f of ['pick', 'read', 'listen']) cards[k.id + '|' + f] = { ...good }; }
  intro.push(W);
  for (const f of ['mean', 'listen', 'yomi', 'prod']) cards[W + '|' + f] = { ...good };
  cards[W + '|' + facet] = { s: 4, d: 6, reps: 3, lapses: 0, last: now - 5 * 864e5, due: now - 3600e3 };
  // Avui ja s'han après els nous del dia: la sessió és només el repàs pendent.
  const days = { [store.dayKey(now)]: { reviews: 0, correct: 0, newCount: 3, xp: 0, done: false } };
  localStorage.setItem('senri-v1', JSON.stringify({ placed: true, seen: 999, introduced: intro, cards, days,
    settings: { lang, newPerDay: 3, speak: false, theme }, streak: { current: 12, best: 12, lastDone: null, freezes: 1 } }));
}"""


async def capture(a):
    from playwright.async_api import async_playwright
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.full:
        # Pantalla sencera: 432×768 CSS a 2,5× = 1080×1920, la mida exacta del vídeo.
        vw, vh, dsf, clip = 432, 768, 2.5, None
    else:
        y, h = (int(x) for x in a.clip.split(","))
        vw, vh, dsf, clip = 430, 760, 2, {"x": 0, "y": y, "width": 430, "height": h}
    n = 0

    async def shot(pg):
        nonlocal n
        n += 1
        await pg.screenshot(path=str(out / f"{n:02d}.png"), **({"clip": clip} if clip else {}))

    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=dsf,
                                  locale="es-ES", has_touch=True)
        await ctx.route("**/_vercel/**", lambda r: r.fulfill(body="", content_type="text/javascript"))
        pg = await ctx.new_page()
        await pg.goto(f"http://localhost:{a.port}/")
        await pg.evaluate(SEED, [a.word, a.facet, a.theme, a.lang])
        await pg.reload()
        await pg.wait_for_selector("#start")
        await pg.click("#start")
        await pg.wait_for_selector("#ans")
        await pg.wait_for_timeout(900)
        await shot(pg)
        for i in range(1, len(a.type) + 1):
            await pg.fill("#ans", a.type[:i])
            await pg.wait_for_timeout(120)
            await shot(pg)
        await pg.press("#ans", "Enter")
        await pg.wait_for_selector("#cont")
        await pg.wait_for_timeout(1500)
        await shot(pg)
        await b.close()
    print(f"{n} captures a {out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="/home/claude/senri")
    ap.add_argument("--out", required=True)
    ap.add_argument("--word", default="w:197", help="id de la paraula (w:N)")
    ap.add_argument("--facet", default="prod", help="cara pendent: prod o yomi (s'hi escriu)")
    ap.add_argument("--type", default="kite", help="la resposta (equivocada) que s'escriu")
    ap.add_argument("--theme", default="light", choices=["light", "dark"])
    ap.add_argument("--lang", default="es")
    ap.add_argument("--clip", default="100,400", help="retall vertical: y,alçada (px CSS)")
    ap.add_argument("--full", action="store_true", help="pantalla sencera a 1080×1920 (per a l'escena app amb fullscreen)")
    ap.add_argument("--port", type=int, default=8766)
    a = ap.parse_args()
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *x):
            pass
    handler = functools.partial(Quiet, directory=a.repo)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", a.port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        asyncio.run(capture(a))
    finally:
        srv.shutdown()


if __name__ == "__main__":
    main()
