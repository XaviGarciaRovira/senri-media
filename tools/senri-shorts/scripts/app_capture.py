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

SEED = """async ([W, facets, facet, theme, lang]) => {
  const d = await import('/js/data.js');
  const store = await import('/js/store.js');
  const now = Date.now(), far = now + 400 * 864e5, past = now - 30 * 864e5;
  const good = { s: 300, d: 3, reps: 8, lapses: 0, last: past, due: far };
  const cards = {}, intro = [];
  for (const k of d.KANA) { intro.push(k.id); for (const f of ['pick', 'read', 'listen']) cards[k.id + '|' + f] = { ...good }; }
  if (!W.startsWith('h:') && !W.startsWith('k:')) intro.push(W);
  for (const f of facets) cards[W + '|' + f] = { ...good };
  cards[W + '|' + facet] = { s: 4, d: 6, reps: 3, lapses: 0, last: now - 5 * 864e5, due: now - 3600e3 };
  // Avui ja s'han après els nous del dia: la sessió és només el repàs pendent.
  const days = { [store.dayKey(now)]: { reviews: 0, correct: 0, newCount: 3, xp: 0, done: false } };
  localStorage.setItem('senri-v1', JSON.stringify({ placed: true, seen: 999, introduced: intro, cards, days,
    settings: { lang, newPerDay: 3, speak: false, theme }, streak: { current: 12, best: 12, lastDone: null, freezes: 1 } }));
}"""

# Punts de cada traç de KanjiVG (unitats 0-109), amb la direcció bona.
STROKE_PTS = """([paths, n]) => paths.map((d) => {
  const p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  p.setAttribute('d', d);
  const L = p.getTotalLength(), out = [];
  for (let i = 0; i <= n; i++) { const q = p.getPointAtLength((L * i) / n); out.push([q.x, q.y]); }
  return out;
})"""


RAIN_SEED = """async ([ids, theme, lang]) => {
  const store = await import('/js/store.js');
  const now = Date.now(), cards = {};
  for (const id of ids) for (const f of ['pick', 'read', 'listen'])
    cards[id + '|' + f] = { s: 300, d: 3, reps: 8, lapses: 0, last: now - 30 * 864e5, due: now + 400 * 864e5 };
  localStorage.setItem('senri-v1', JSON.stringify({ placed: true, seen: 999, introduced: ids, cards,
    days: { [store.dayKey(now)]: { reviews: 20, correct: 19, newCount: 3, xp: 0, done: true } },
    settings: { lang, newPerDay: 3, speak: false, theme }, streak: { current: 6, best: 6, lastDone: store.dayKey(now), freezes: 1 } }));
}"""


async def rain(a):
    """Grava la Pluja de kana (joc de debò, amb els kana de --kana) i en fa un mp4 de 1080×1920 a 30 fps.

    El rellotge de la pàgina es mou a mà, un fotograma cada cop, perquè la gravació vagi fluida encara que
    cada captura trigui. Escriu cada resposta quan la gota arriba a --hit-at (part de l'alçada del cel)."""
    import subprocess
    from playwright.async_api import async_playwright
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg",
                            "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    hits = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 432, "height": 768}, device_scale_factor=2.5, locale="es-ES", has_touch=True)
        await ctx.route("**/_vercel/**", lambda r: r.fulfill(body="", content_type="text/javascript"))
        # Atzar fix: la mateixa gravació surt igual cada vegada.
        await ctx.add_init_script(f"let s={a.seed};Math.random=()=>(s=(s*16807)%2147483647)/2147483647;")
        pg = await ctx.new_page()
        await pg.goto(f"http://localhost:{a.port}/")
        await pg.evaluate(RAIN_SEED, [["h:" + k for k in a.kana], a.theme, a.lang])
        await pg.reload()
        await pg.click('[data-go="rain"]')
        await pg.wait_for_selector("#play")
        await pg.wait_for_timeout(500)
        await pg.clock.install()
        await pg.click("#play")
        await pg.wait_for_selector("#ri")
        # Aturat del tot: si no, el temps real de cada captura s'hi suma i el joc surt més ràpid que a l'app.
        await pg.clock.pause_at(await pg.evaluate("Date.now() + 1000"))
        await pg.evaluate("""() => { window.__a = (ms) => document.getAnimations().forEach((x) => {
            x.pause(); x.currentTime = (x.__t = (x.__t ?? 0) + ms); }); }""")
        typed, busy = "", 0
        total = round((a.skip + a.seconds) * 30)
        for f in range(total):
            await pg.clock.run_for(33 if f % 3 else 34)
            await pg.evaluate("window.__a(33.33)")
            if busy:
                busy -= 1
            else:
                r = await pg.evaluate("""(at) => { const H = document.querySelector('#field').getBoundingClientRect();
                  const d = [...document.querySelectorAll('.drop:not(.hit):not(.miss)')].map((e) => [e.textContent, (e.getBoundingClientRect().top - H.top) / H.height])
                    .sort((x, y) => y[1] - x[1])[0];
                  return d && d[1] >= at ? d[0] : ''; }""", a.hit_at)
                if r:
                    rom = a.roma[r]
                    typed += rom[len(typed)] if rom.startswith(typed) and len(typed) < len(rom) else rom[0]
                    await pg.evaluate("""(v) => { const i = document.querySelector('#ri'); i.value = v;
                        i.dispatchEvent(new Event('input', { bubbles: true })); }""", typed)
                    if typed == rom:
                        typed = ""
                        hits.append(round(f / 30 - a.skip, 2))
                        busy = 14
                    else:
                        busy = 4
            if f >= a.skip * 30:
                enc.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        await b.close()
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg ha fallat")
    print(f"{out} · encerts (s): {[h for h in hits if h >= 0]}")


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
    timeline = []  # draw: (captura, segon, anim) per a shots.json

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
        facets = {"type": ["mean", "listen", "yomi", "prod"], "draw": ["kmean"], "listen": []}[a.mode]
        for attempt in range(40):
            await pg.evaluate(SEED, [a.word, facets, a.facet, a.theme, a.lang])
            await pg.reload()
            await pg.wait_for_selector("#start")
            await pg.click("#start")
            if a.mode != "listen":
                break
            await pg.wait_for_selector(".choice")
            # Les opcions surten a l'atzar: es torna a començar fins que hi ha la que es vol triar.
            if await pg.query_selector(f'.choice[data-id="{a.pick}"]'):
                break
            await pg.goto(f"http://localhost:{a.port}/")
        if a.mode == "type":
            await pg.wait_for_selector("#ans")
            await pg.wait_for_timeout(900)
            await shot(pg)
            for i in range(1, len(a.type) + 1):
                await pg.fill("#ans", a.type[:i])
                await pg.wait_for_timeout(120)
                await shot(pg)
            await pg.press("#ans", "Enter")
        elif a.mode == "listen":
            await pg.wait_for_timeout(900)
            await shot(pg)
            await pg.click(f'.choice[data-id="{a.pick}"]')
        else:  # draw: un traç equivocat (si --wrong) i després tots els bons, una captura per punt
            # Abans: una captura cada 4 punts (~5 imatges/s) i el traç anava a salts (28/12/2026, el Xavi).
            # Ara: una captura per punt i shots.json amb els temps a `--fps` (20 per defecte), per enganxar-lo
            # tal qual a l'escena `app` de render_short.py (anim «cut», sense fos entre imatges).
            await pg.wait_for_selector("#drawRoot canvas")
            await pg.wait_for_timeout(900)
            await shot(pg)
            timeline.append((n, 0.0, None))
            t = 0.6
            step = 1 / a.fps
            paths = a.paths
            pts = await pg.evaluate(STROKE_PTS, [paths, a.pts])
            box = await (await pg.query_selector("#drawRoot canvas")).bounding_box()
            to = lambda q: (box["x"] + q[0] / 109 * box["width"], box["y"] + q[1] / 109 * box["height"])
            order = ([a.wrong] if a.wrong is not None else []) + list(range(len(pts)))
            for j, si in enumerate(order):
                st = pts[si]
                await pg.mouse.move(*to(st[0]))
                await pg.mouse.down()
                for q in st[1:]:
                    await pg.mouse.move(*to(q), steps=2)
                    await shot(pg)
                    timeline.append((n, round(t, 3), "cut"))
                    t += step
                await pg.mouse.up()
                await pg.wait_for_timeout(350)
                await shot(pg)
                timeline.append((n, round(t, 3), "cut"))
                t += 0.25
                if j == 0 and a.wrong is not None:
                    await pg.wait_for_timeout(500)
                    await shot(pg)
                    timeline.append((n, round(t, 3), "show"))
                    t += 1.5  # temps per llegir l'avís del traç fora d'ordre
        if a.mode == "draw":  # encertat: el full de correcció surt i l'app pot passar sola a la següent
            await pg.wait_for_timeout(1300)
        else:
            await pg.wait_for_selector("#cont")
            await pg.wait_for_timeout(1500)
        await shot(pg)
        await b.close()
    if timeline:
        import json
        timeline.append((n, round(timeline[-1][1] + 0.4, 3), "show"))
        rel = out.name
        shots = [{"src": f"{rel}/{k:02d}.png", "at": at, **({"anim": an} if an else {})} for k, at, an in timeline]
        (out / "shots.json").write_text(json.dumps(shots, ensure_ascii=False, indent=1))
        print(f"shots.json: {len(shots)} imatges, {timeline[-1][1]} s (afegeix els `title` als que toqui)")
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
    ap.add_argument("--mode", default="type", choices=["type", "draw", "listen", "rain"],
                    help="type: s'escriu la resposta · draw: es dibuixa el kanji (--word j:中) · listen: escolta de kana (--word h:ひ --pick h:い)")
    ap.add_argument("--pick", help="listen: l'opció (equivocada) que es toca")
    ap.add_argument("--wrong", type=int, help="draw: índex del traç que es fa primer, fora d'ordre")
    ap.add_argument("--pts", type=int, default=12, help="draw: punts (i captures) per traç")
    ap.add_argument("--fps", type=float, default=20, help="draw: captures per segon als temps de shots.json")
    ap.add_argument("--kana", default="あいうえおかきくけこさしすせそ", help="rain: els hiragana que cauen")
    ap.add_argument("--seconds", type=float, default=9, help="rain: durada de la gravació")
    ap.add_argument("--skip", type=float, default=8, help="rain: segons de joc abans de començar a gravar")
    ap.add_argument("--hit-at", type=float, default=0.42, help="rain: alçada (0-1) a què es respon cada gota")
    ap.add_argument("--seed", type=int, default=11, help="rain: llavor de l'atzar")
    a = ap.parse_args()
    if a.mode == "rain":
        import json, subprocess
        a.roma = json.loads(subprocess.check_output(["node", "--input-type=module", "-e",
            "import { pathToFileURL } from 'node:url'; const d = await import(pathToFileURL(process.argv[1] + '/js/data.js'));"
            "console.log(JSON.stringify(Object.fromEntries(d.KANA.map((k) => [k.char, k.romaji]))))",
            str(Path(a.repo).resolve())]))
    if a.mode == "draw":
        import json, subprocess
        k = json.loads(subprocess.check_output(["node", str(Path(__file__).with_name("lookup.mjs")), "--repo", a.repo,
                                                "--lang", a.lang, a.word.split(":", 1)[1]]))[0]
        a.paths = k["paths"]
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *x):
            pass
    handler = functools.partial(Quiet, directory=a.repo)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", a.port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        asyncio.run(rain(a) if a.mode == "rain" else capture(a))
    finally:
        srv.shutdown()


if __name__ == "__main__":
    main()
