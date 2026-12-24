// Fitxes d'hiragana per imprimir (A4, PDF) amb l'ordre dels traços, quadrícules i un codi QR cap a Senri.
//   node build-fitxes.mjs --senri <repo senri> --kanjivg <clon de github.com/KanjiVG/kanjivg> --out <carpeta>
// Fa tres PDF: hiragana-fitxes-ca.pdf i hiragana-fichas-es.pdf (per a professors, una pàgina per fila de la taula)
// i reto-hiragana-21-dias.pdf (el repte: dos dies per pàgina, en el mateix ordre que l'app amb 5 minuts al dia).
// Els kana, els exemples i les pistes surten de js/data.js i js/explain.js; les paraules per llegir, de data/vocab.json.
// Cal Playwright (Chromium) i `python3 -m segno` (el QR; --python per indicar un altre Python).
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const SENRI = path.resolve(arg('senri', '../../../senri'));
const KVG = path.resolve(arg('kanjivg', '../../../kanjivg'));
const OUT = path.resolve(arg('out', 'out'));
const PY = arg('python', 'python3');
fs.mkdirSync(OUT, { recursive: true });

const { KANA } = await import(pathToFileURL(SENRI + '/js/data.js'));
const { _tables } = await import(pathToFileURL(SENRI + '/js/explain.js'));
const { UNITS } = await import(pathToFileURL(SENRI + '/js/data.js'));
const vocabFile = JSON.parse(fs.readFileSync(SENRI + '/data/vocab.json', 'utf8'));
const VOCAB = Array.isArray(vocabFile.words) ? vocabFile.words : Object.values(vocabFile.words);
const BASIC = KANA.filter((k) => k.script === 'h' && k.group === 'basic');
const BY = Object.fromEntries(BASIC.map((k) => [k.char, k]));
const ORDER = BASIC.map((k) => k.char).join('');
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

// ---------- Traços (KanjiVG) ----------
const strokes = {};
for (const c of ORDER) {
  const svg = fs.readFileSync(`${KVG}/kanji/${c.codePointAt(0).toString(16).padStart(5, '0')}.svg`, 'utf8');
  const paths = [...svg.matchAll(/<path[^>]* d="([^"]+)"/g)].map((m) => m[1]);
  const nums = [...svg.matchAll(/matrix\(1 0 0 1 ([\d.-]+) ([\d.-]+)\)">(\d+)</g)].map((m) => [+m[1], +m[2], m[3]]);
  if (!paths.length || paths.length !== nums.length) throw new Error('traços de ' + c);
  strokes[c] = { paths, nums };
}
const start = (d) => d.match(/^M\s*([\d.]+)[ ,]([\d.]+)/i).slice(1).map(Number);
const guide = '<path class="g" d="M54.5 2V107M2 54.5H107"/>';
const box = (inner, cls = '') => `<svg class="b ${cls}" viewBox="0 0 109 109"><rect x=".6" y=".6" width="107.8" height="107.8" rx="3"/>${guide}${inner}</svg>`;
const model = (c) => box(strokes[c].paths.map((d) => `<path class="i" d="${d}"/>`).join('') + strokes[c].nums.map(([x, y, n]) => `<text x="${x}" y="${y}">${n}</text>`).join(''), 'model');
const step = (c, i) => box(strokes[c].paths.slice(0, i + 1).map((d, j) => `<path class="${j === i ? 'i now' : 'i old'}" d="${d}"/>`).join('') + (([x, y]) => `<circle cx="${x}" cy="${y}" r="5.5"/>`)(start(strokes[c].paths[i])), 'step');
const trace = (c) => box(strokes[c].paths.map((d) => `<path class="i ghost" d="${d}"/>`).join(''), 'pr');
const empty = box('', 'pr');

// ---------- Textos ----------
const T = {
  ca: {
    title: 'Hiragana: fitxes per practicar', sub: 'Els 46 hiragana bàsics, amb l’ordre dels traços',
    name: 'Nom', date: 'Data', read: 'Ja ho pots llegir. Escriu-ho en romaji:', page: 'Pàgina',
    how: 'Com fer-les servir', steps: [
      'Mira el model: els números diuen l’ordre dels traços i on comença cadascun.',
      'Segueix els traços pas a pas: el nou surt en verd i el punt vermell és on poses el llapis.',
      'Repassa els kana grisos i omple la resta de caselles sense mirar el model. Digues el so en veu alta.',
      'Al peu de cada fitxa hi ha paraules fetes només amb els kana que ja has vist. Les solucions són al final.'],
    free: 'Pots imprimir-les, fotocopiar-les i repartir-les a classe lliurement.',
    qr: 'Practica’ls amb àudio a Senri, gratis', qrBig: 'Practica aquests kana amb àudio i repàs diari a Senri. És gratis i no té anuncis.',
    table: 'La taula de l’hiragana', wo: 'es pronuncia «o»', sol: 'Solucions', look: 'Hiragana que es confonen',
    strokes: (n) => (n === 1 ? '1 traç' : `${n} traços`), credit: 'Traços: KanjiVG, CC BY-SA 3.0',
  },
  es: {
    title: 'Hiragana: fichas para practicar', sub: 'Los 46 hiragana básicos, con el orden de los trazos',
    name: 'Nombre', date: 'Fecha', read: 'Ya puedes leerlo. Escríbelo en romaji:', page: 'Página',
    how: 'Cómo usarlas', steps: [
      'Mira el modelo: los números indican el orden de los trazos y dónde empieza cada uno.',
      'Sigue los trazos paso a paso: el nuevo sale en verde y el punto rojo es donde pones el lápiz.',
      'Repasa los kana grises y rellena las demás casillas sin mirar el modelo. Di el sonido en voz alta.',
      'Al pie de cada ficha hay palabras hechas solo con los kana que ya has visto. Las soluciones están al final.'],
    free: 'Puedes imprimirlas, fotocopiarlas y repartirlas en clase libremente.',
    qr: 'Practícalos con audio en Senri, gratis', qrBig: 'Practica estos kana con audio y repaso diario en Senri. Es gratis y no tiene anuncios.',
    table: 'La tabla del hiragana', wo: 'se pronuncia «o»', sol: 'Soluciones', look: 'Hiragana que se confunden',
    strokes: (n) => (n === 1 ? '1 trazo' : `${n} trazos`), credit: 'Trazos: KanjiVG, CC BY-SA 3.0',
  },
};

// Paraules per llegir a cada fila: [lectura, romaji, significat curt ca, es]. Es comprova que siguin a Senri i que només
// facin servir kana ja vistos.
const W = {
  いえ: ['ie', 'casa', 'casa'], あおい: ['aoi', 'blau', 'azul'], うえ: ['ue', 'a sobre', 'encima'],
  かお: ['kao', 'cara', 'cara'], えき: ['eki', 'estació', 'estación'], いけ: ['ike', 'estany', 'estanque'],
  あさ: ['asa', 'matí', 'mañana'], かさ: ['kasa', 'paraigua', 'paraguas'], おいしい: ['oishii', 'bo, deliciós', 'rico, delicioso'],
  くち: ['kuchi', 'boca', 'boca'], つくえ: ['tsukue', 'escriptori', 'escritorio'], ちかてつ: ['chikatetsu', 'metro', 'metro'],
  ねこ: ['neko', 'gat', 'gato'], いぬ: ['inu', 'gos', 'perro'], さかな: ['sakana', 'peix', 'pescado'],
  ひと: ['hito', 'persona', 'persona'], はこ: ['hako', 'caixa', 'caja'], ふたつ: ['futatsu', 'dos (coses)', 'dos (cosas)'],
  うみ: ['umi', 'mar', 'mar'], みみ: ['mimi', 'orella', 'oreja'], なまえ: ['namae', 'nom', 'nombre'],
  やま: ['yama', 'muntanya', 'montaña'], ゆき: ['yuki', 'neu', 'nieve'], へや: ['heya', 'habitació', 'habitación'],
  くるま: ['kuruma', 'cotxe', 'coche'], とり: ['tori', 'ocell', 'pájaro'], しろ: ['shiro', 'blanc', 'blanco'],
  わたし: ['watashi', 'jo', 'yo'], にほん: ['nihon', 'Japó', 'Japón'], おんな: ['onna', 'dona', 'mujer'],
  いい: ['ii', 'bo, bé', 'bueno'], あう: ['au', 'trobar-se', 'quedar con alguien'], あか: ['aka', 'vermell', 'rojo'],
  いす: ['isu', 'cadira', 'silla'], すし: ['sushi', 'sushi', 'sushi'], くつ: ['kutsu', 'sabates', 'zapatos'],
  とけい: ['tokei', 'rellotge', 'reloj'], さいふ: ['saifu', 'cartera', 'cartera'], そら: ['sora', 'cel', 'cielo'],
  ほん: ['hon', 'llibre', 'libro'], おはよう: ['ohayou', 'bon dia', 'buenos días'], わたる: ['wataru', 'travessar', 'cruzar'],
  すみません: ['sumimasen', 'perdoni', 'perdone'], さようなら: ['sayounara', 'adeu', 'adiós'], おやすみなさい: ['oyasuminasai', 'bona nit', 'buenas noches'],
  こんにちは: ['konnichiwa', 'hola', 'hola'],
  みず: ['mizu', 'aigua', 'agua'], かぎ: ['kagi', 'clau', 'llave'], まど: ['mado', 'finestra', 'ventana'], たまご: ['tamago', 'ou', 'huevo'],
};
const inVocab = new Set(VOCAB.map((w) => w.r));
const checkWords = (list, seen, where) => list.forEach((w) => {
  if (!W[w]) throw new Error('falta ' + w);
  if (!inVocab.has(w)) throw new Error(`${w} no és a Senri (${where})`);
  for (const c of w) if (!seen.includes(c)) throw new Error(`${w}: ${c} encara no s'ha vist (${where})`);
});
const mean = (w, lang) => W[w][lang === 'ca' ? 1 : 2];

const ROWS = [
  ['いえ', 'あおい', 'うえ'], ['かお', 'えき', 'いけ'], ['あさ', 'かさ', 'おいしい'], ['くち', 'つくえ', 'ちかてつ'],
  ['ねこ', 'いぬ', 'さかな'], ['ひと', 'はこ', 'ふたつ'], ['うみ', 'みみ', 'なまえ'], ['やま', 'ゆき', 'へや'],
  ['くるま', 'とり', 'しろ'], ['わたし', 'にほん', 'おんな'],
];
const HU = UNITS.filter((u) => u.script === 'h').slice(0, 10);

const qrSvg = (url) => 'data:image/svg+xml;base64,' + execFileSync(PY, ['-c',
  'import segno,sys,io,base64\nb=io.BytesIO()\nsegno.make(sys.argv[1],error="m",micro=False).save(b,kind="svg",border=2,scale=4,dark="#1D2A22",light="#ffffff")\nsys.stdout.write(base64.b64encode(b.getvalue()).decode())', url]).toString();
const link = (lang, camp) => `https://senrijapanese.com/?lang=${lang}&utm_source=other&utm_campaign=${camp}`;

const font = (stem) => {
  const f = fs.readdirSync(SENRI + '/fonts').filter((x) => x.startsWith(stem + '.v')).sort((a, b) => a.match(/v(\d+)/)[1] - b.match(/v(\d+)/)[1]).pop();
  return `data:font/woff2;base64,${fs.readFileSync(`${SENRI}/fonts/${f}`).toString('base64')}`;
};
const LOGO = 'data:image/png;base64,' + fs.readFileSync(SENRI + '/icons/icon-192.png').toString('base64');
const CSS = `
@font-face{font-family:Z;font-weight:400;src:url(${font('zen-kaku-400')})}
@font-face{font-family:Z;font-weight:500;src:url(${font('zen-kaku-500')})}
@font-face{font-family:Z;font-weight:700;src:url(${font('zen-kaku-700')})}
@font-face{font-family:K;font-weight:600;src:url(${font('klee-one-600')})}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:400 10pt/1.4 Z;color:#1D2A22;background:#fff}
.p{width:210mm;height:297mm;padding:11mm 12mm 9mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden;position:relative}
.p:last-child{page-break-after:auto}
.k{font-family:K;font-weight:600}
header{display:flex;align-items:flex-end;justify-content:space-between;gap:8mm;border-bottom:.5mm solid #36563C;padding-bottom:2.2mm}
header h2{font-size:17pt;line-height:1.1;font-weight:700;color:#36563C} header h2 .k{margin-right:3mm}
.who{display:flex;gap:4mm;font-size:9pt;color:#4A564D;white-space:nowrap} .who i{display:inline-block;border-bottom:.25mm solid #7a857c;width:38mm} .who i.s{width:20mm}
.tip{font-size:9.5pt;color:#4A564D;margin:2mm 0 0}
.main{flex:1;display:flex;flex-direction:column;justify-content:space-evenly}
.kb{display:grid;grid-template-columns:27mm 1fr;column-gap:4mm;break-inside:avoid}
.b{display:block;overflow:visible} .b rect{fill:#fff;stroke:#9AA79D;stroke-width:1.1}
.b .g{stroke:#C3CCC4;stroke-width:.8;stroke-dasharray:3 3;fill:none}
.b .i{fill:none;stroke:#1D2A22;stroke-width:4.6;stroke-linecap:round;stroke-linejoin:round}
.b .old{stroke:#AEB8B0} .b .now{stroke:#2F7D4A;stroke-width:5.6} .b .ghost{stroke:#CBD2CC;stroke-width:5}
.b circle{fill:#C8432B} .b text{font:700 9.5px Z;fill:#C8432B}
.model{width:27mm;height:27mm} .model rect{stroke:#36563C;stroke-width:1.6}
.top{display:flex;align-items:center;gap:1.5mm;margin-bottom:1.6mm;height:12mm} .step{width:12mm;height:12mm}
.ro{font-size:17pt;font-weight:700;color:#36563C;line-height:1;margin-right:2mm;min-width:13mm}
.ex{margin-left:auto;text-align:right;font-size:9.5pt;line-height:1.25} .ex .k{font-size:14pt}
.grid{display:grid;grid-template-columns:repeat(11,1fr);gap:0} .grid .b{width:100%} .grid .b rect{rx:0}
.cnt{font-size:8pt;color:#5B675E;text-align:center;margin-top:1mm}
.read{border:.3mm solid #36563C;border-radius:2.5mm;padding:2.2mm 4mm 2.8mm;margin-bottom:3mm} .read b{font-size:9.5pt;color:#36563C}
.ws{display:flex;gap:6mm;margin-top:1mm} .w{flex:1;display:flex;align-items:baseline;gap:2mm;font-size:9pt;color:#4A564D;white-space:nowrap} .w .k{font-size:16pt;color:#1D2A22} .w i{flex:1;border-bottom:.25mm solid #7a857c;min-width:14mm}
footer{display:flex;align-items:center;gap:3mm;font-size:8pt;color:#5B675E;border-top:.25mm solid #C3CCC4;padding-top:2mm}
footer img.q{width:23mm;height:23mm;margin:-1mm 0} footer .t{flex:1} footer .t b{display:block;font-size:10.5pt;color:#36563C} footer .r{text-align:right}
.brand{display:flex;align-items:center;gap:3mm;font-weight:700;font-size:14pt;color:#36563C} .brand img{width:11mm;height:11mm;border-radius:2.5mm}
h1{font-size:27pt;line-height:1.1;color:#36563C;margin:5mm 0 1mm} .sub{font-size:12.5pt;color:#4A564D}
h3{font-size:13pt;color:#36563C;margin:6mm 0 2.5mm}
.tab{display:grid;grid-template-columns:repeat(5,1fr);gap:1.2mm} .c{border:.25mm solid #AEB8B0;border-radius:1.5mm;height:11.4mm;display:flex;align-items:center;justify-content:center;gap:3mm} .c .k{font-size:21pt;line-height:1} .c span:last-child{font-size:10pt;color:#4A564D} .c.x{border-color:transparent} .c.bl{height:17mm;align-items:flex-end;justify-content:flex-start;padding:1mm 2mm}
ol{padding-left:6mm} li{margin-bottom:1.4mm;font-size:10.5pt}
.look{display:grid;grid-template-columns:auto 1fr;gap:2.6mm 5mm;align-items:center;font-size:10pt} .look .k{font-size:19pt;line-height:1.1;white-space:nowrap}
.sol{display:grid;grid-template-columns:auto 1fr;gap:1mm 5mm;font-size:10pt} .sol b{color:#36563C}
.call{display:flex;align-items:center;gap:5mm;border:.3mm solid #36563C;border-radius:3mm;padding:3mm 5mm} .call img{width:30mm;height:30mm} .call div{font-size:11.5pt} .call b{display:block;font-size:15pt;color:#36563C}
.day{font-size:9.5pt;font-weight:700;color:#fff;background:#36563C;border-radius:9mm;padding:.8mm 3.5mm;display:inline-block}
.dh{display:flex;align-items:center;gap:3mm;justify-content:space-between;margin-bottom:1.5mm} .dh .ws{margin:0;flex:1;justify-content:flex-end} .dh .w{flex:0 1 auto} .dh .w i{width:20mm;flex:none}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:1.6mm} .cal div{border:.3mm solid #9AA79D;border-radius:2mm;height:25mm;padding:1.5mm 2mm;font-size:8.5pt;line-height:1.2;color:#4A564D;position:relative} .cal b{color:#36563C;font-size:10pt;display:block} .cal .k{font-size:15pt;color:#1D2A22;display:block;margin-top:2mm;white-space:nowrap} .cal div::after{content:"";position:absolute;right:1.5mm;top:1.7mm;width:3.4mm;height:3.4mm;border:.35mm solid #C8432B;border-radius:50%}
.ln{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm 6mm} .ln .w .k{font-size:19pt}
`;

const TIPS = _tables.LOOK_TIPS;
const kanaBlock = (c, t, lang, rows, cols = 11) => {
  const k = BY[c], ro = k.char === 'を' ? 'wo' : k.romaji, n = strokes[c].paths.length;
  const cells = [trace(c), trace(c), trace(c), ...Array(cols * rows - 3).fill(empty)].join('');
  return `<div class="kb"><div>${model(c)}<div class="cnt">${t.strokes(n)}</div></div><div>
    <div class="top"><span class="ro">${ro}</span>${strokes[c].paths.map((_, i) => step(c, i)).join('')}
    <span class="ex"><span class="k">${esc(k.example.word)}</span> ${esc(k.example.romaji)}<br>${c === 'を' ? esc(t.wo) + ' · ' : ''}${esc(k.example.meaning[lang])}</span></div>
    <div class="grid" style="grid-template-columns:repeat(${cols},1fr)">${cells}</div></div></div>`;
};
const foot = (t, qr, n, of) => `<footer><img class="q" src="${qr}"><div class="t"><b>${t.qr}</b>senrijapanese.com</div><div class="r">${t.page} ${n}/${of}<br>${t.credit}</div></footer>`;
const wordLine = (w, lang) => `<div class="w"><span class="k">${w}</span>(${esc(mean(w, lang))})<i></i></div>`;
const chart = (fill) => {
  const R = ['あいうえお', 'かきくけこ', 'さしすせそ', 'たちつてと', 'なにぬねの', 'はひふへほ', 'まみむめも', 'や ゆ よ', 'らりるれろ', 'わ   を', 'ん    '];
  return `<div class="tab">${R.flatMap((r) => [...r]).map((c) => (c === ' ' ? '<div class="c x"></div>' : fill ? `<div class="c"><span class="k">${c}</span><span>${c === 'を' ? 'wo' : BY[c].romaji}</span></div>` : `<div class="c bl"><span>${c === 'を' ? 'wo' : BY[c].romaji}</span></div>`)).join('')}</div>`;
};
const lookGroups = ['さき', 'さち', 'るろ', 'ねれわ', 'ぬめ', 'はほ', 'いり', 'こに', 'あお', 'くへ', 'たな'];
const looks = (lang, list = lookGroups) => `<div class="look">${list.map((g) => `<span class="k">${[...g].join(' ')}</span><span>${esc(TIPS[g][lang])}</span>`).join('')}</div>`;

function teacher(lang) {
  const t = T[lang], qr = qrSvg(link(lang, 'fitxa-' + lang)), N = 12, pages = [];
  pages.push(`<section class="p"><div class="brand"><img src="${LOGO}">Senri</div><h1>${t.title}</h1><p class="sub">${t.sub}</p>
    <h3>${t.how}</h3><ol>${t.steps.map((s) => `<li>${esc(s)}</li>`).join('')}</ol>
    <h3>${t.table}</h3>${chart(true)}<div style="flex:1"></div>
    <div class="call"><img src="${qr}"><div><b>senrijapanese.com</b>${t.qrBig}</div></div>
    <p class="cnt" style="margin-top:3mm;font-size:8.5pt">${t.free} ${t.credit} · ${t.page} 1/${N}</p></section>`);
  let seen = '';
  HU.forEach((u, i) => {
    const chars = u.kana.map((id) => id.slice(2));
    seen += chars.join('');
    checkWords(ROWS[i], seen, u.name?.ca || u.key);
    const rows = chars.length === 3 ? 3 : 2;
    pages.push(`<section class="p"><header><h2><span class="k">${u.jp}</span>${esc(u.name[lang])}</h2><div class="who"><span>${t.name} <i></i></span><span>${t.date} <i class="s"></i></span></div></header>
      <p class="tip">${esc(u.tip[lang])}</p>
      <div class="main">${chars.map((c) => kanaBlock(c, t, lang, rows)).join('')}</div>
      <div class="read"><b>${t.read}</b><div class="ws">${ROWS[i].map((w) => wordLine(w, lang)).join('')}</div></div>${foot(t, qr, i + 2, N)}</section>`);
  });
  pages.push(`<section class="p"><header><h2>${t.look}</h2></header><div style="margin-top:5mm">${looks(lang)}</div>
    <h3 style="margin-top:9mm">${t.sol}</h3><div class="sol">${ROWS.map((r, i) => `<b>${esc(HU[i].name[lang])}</b><span>${r.map((w) => `<span class="k">${w}</span> ${W[w][0]}`).join(' · ')}</span>`).join('')}</div>
    <div style="flex:1"></div>${foot(t, qr, N, N)}</section>`);
  return pages.join('');
}

// ---------- El repte ----------
const DAYS = []; for (let i = 0; i < ORDER.length; i += 3) DAYS.push([...ORDER.slice(i, i + 3)]);
const DW = [['いい', 'あう'], ['いえ', 'かお'], ['えき', 'あか'], ['あさ', 'かさ'], ['いす', 'すし'], ['くち', 'くつ'], ['とけい', 'さかな'], ['ねこ', 'いぬ'],
  ['ひと', 'はこ'], ['さいふ', 'ふたつ'], ['うみ', 'なまえ'], ['やま', 'へや'], ['ゆき', 'そら'], ['くるま', 'とり'], ['しろ', 'わたし'], ['ほん', 'にほん']];
function challenge() {
  const lang = 'es', t = T.es, qr = qrSvg(link('es', 'reto-ficha')), N = 11, pages = [];
  const extra = [['17', 'Los que se confunden'], ['18', 'Las rayitas ゛'], ['19', 'De memoria'], ['20', 'Saludos'], ['21', 'La tabla entera']];
  const cal = [...DAYS.map((d, i) => `<div><b>Día ${i + 1}</b><span class="k">${d.join(' ')}</span></div>`), ...extra.map(([n, s]) => `<div><b>Día ${n}</b><span style="display:block;margin-top:3mm">${s.replace('゛', '<span class="k" style="display:inline;font-size:11pt">゛</span>')}</span></div>`)].join('');
  pages.push(`<section class="p"><div class="brand"><img src="${LOGO}">Senri</div><h1>Reto: hiragana en 21 días</h1><p class="sub">3 hiragana al día. Primero los 46 básicos; después, a leer.</p>
    <h3>Cómo funciona</h3><ol>
      <li>Entra en senrijapanese.com, elige <b>5 min</b> al día y empieza desde cero. Con ese ritmo, Senri te enseña los mismos hiragana que esta ficha, en el mismo orden. Cuando acabes los 46, sigue con los que llevan rayitas.</li>
      <li>Cada día, primero la sesión en Senri (la lectura y el sonido) y después la ficha (la mano).</li>
      <li>Marca el círculo del día. Si te saltas uno, sigue por donde ibas: no hace falta recuperar nada.</li>
      <li>Cada día trae dos palabras hechas solo con lo que ya sabes. Léelas en voz alta y escríbelas en romaji.</li></ol>
    <h3>Tus 21 días</h3><div class="cal">${cal}</div><div style="flex:1"></div>
    <div class="call"><img src="${qr}"><div><b>senrijapanese.com</b>Escanea para empezar. Es gratis y no tiene anuncios.</div></div>
    <p class="cnt" style="margin-top:3mm;font-size:8.5pt">${t.credit} · ${t.page} 1/${N}</p></section>`);
  let seen = '';
  for (let i = 0; i < 16; i += 2) {
    const block = (d) => {
      seen += DAYS[d].join(''); checkWords(DW[d], seen, 'dia ' + (d + 1));
      return `<div><div class="dh"><span class="day">Día ${d + 1}</span><div class="ws">${DW[d].map((w) => wordLine(w, lang)).join('')}</div></div>
        <div style="display:grid;gap:2mm">${DAYS[d].map((c) => kanaBlock(c, t, lang, DAYS[d].length === 1 ? 4 : 2, 13)).join('')}</div></div>`;
    };
    pages.push(`<section class="p" style="padding-top:8mm;padding-bottom:7mm"><div class="main">${block(i)}${block(i + 1)}</div>${foot(t, qr, i / 2 + 2, N)}</section>`);
  }
  const all = ORDER, dak = ['みず', 'かぎ', 'まど', 'たまご'], greet = ['おはよう', 'こんにちは', 'すみません', 'さようなら', 'おやすみなさい'];
  checkWords(dak, all + 'がぎぐげござじずぜぞだぢづでど', 'dia 18'); checkWords(greet, all, 'dia 20');
  const produce = ['ねこ', 'やま', 'くるま', 'さかな', 'ほん', 'いぬ', 'ゆき', 'わたし'];
  pages.push(`<section class="p"><div class="main" style="justify-content:space-between">
    <div><p><span class="day">Día 17</span></p><h3 style="margin-top:2mm">Los que se confunden</h3>${looks('es', ['さち', 'るろ', 'ぬめ', 'はほ', 'ねれわ', 'いり'])}</div>
    <div><p><span class="day">Día 18</span></p><h3 style="margin-top:2mm">Las rayitas <span class="k">゛</span> cambian el sonido</h3><p>Los mismos kana con dos rayitas: <span class="k">か</span> ka, <span class="k">が</span> ga · <span class="k">さ</span> sa, <span class="k">ざ</span> za · <span class="k">た</span> ta, <span class="k">だ</span> da. Lee y escribe en romaji:</p>
      <div class="ln" style="margin-top:4mm;grid-template-columns:repeat(2,1fr)">${dak.map((w) => wordLine(w, lang)).join('')}</div></div>
    <div><p><span class="day">Día 19</span></p><h3 style="margin-top:2mm">De memoria: escríbelas en hiragana</h3><div class="ln">${produce.map((w) => `<div class="w" style="padding-top:7mm"><b style="color:#1D2A22;font-size:11pt">${W[w][0]}</b><i></i></div>`).join('')}</div></div>
    <div><p><span class="day">Día 20</span></p><h3 style="margin-top:2mm">Saludos que ya puedes leer</h3><div class="ln" style="grid-template-columns:repeat(2,1fr)">${greet.map((w) => wordLine(w, lang)).join('')}</div>
      <p class="tip">En <span class="k">こんにちは</span>, la última <span class="k">は</span> se lee wa.</p></div>
    </div>${foot(t, qr, 10, N)}</section>`);
  pages.push(`<section class="p"><p><span class="day">Día 21</span></p><h3 style="margin-top:2mm">La tabla entera, de memoria</h3>${chart(false)}
    <h3>Soluciones</h3><p style="font-size:9pt">${[...DW.flat(), ...dak, ...greet, ...produce].filter((w, i, a) => a.indexOf(w) === i).map((w) => `<span class="k">${w}</span> ${W[w][0]}`).join(' · ')}</p>
    <div style="flex:1"></div>${foot(t, qr, N, N)}</section>`);
  return pages.join('');
}

const { chromium } = createRequire(import.meta.url)('playwright');
const br = await chromium.launch();
for (const [name, title, lang, body] of [
  ['hiragana-fitxes-ca', T.ca.title, 'ca', teacher('ca')], ['hiragana-fichas-es', T.es.title, 'es', teacher('es')],
  ['reto-hiragana-21-dias', 'Reto: hiragana en 21 días', 'es', challenge()]]) {
  const pg = await br.newPage();
  await pg.setContent(`<!doctype html><html lang="${lang}"><meta charset="utf-8"><title>${title} · Senri</title><style>${CSS}</style><body>${body}`);
  await pg.evaluate(() => document.fonts.ready);
  // Res pot sortir de la pàgina: cada secció ha de cabre sencera.
  const over = await pg.$$eval('.p', (ps) => ps.map((p, i) => {
    const r = p.getBoundingClientRect(); let bad = p.scrollHeight > p.clientHeight + 1;
    p.querySelectorAll('.main,.kb,footer,.w,.call,.top').forEach((e) => { const q = e.getBoundingClientRect(); if (q.bottom > r.bottom - 15 || q.right > r.right - 30 || e.scrollWidth > e.clientWidth + 2 || (e.matches('.main') && e.scrollHeight > e.clientHeight + 1)) bad = true; });
    return bad ? i + 1 : 0;
  }).filter(Boolean));
  if (over.length) console.warn(`${name}: contingut que no hi cap a les pàgines ${over.join(', ')}`);
  await pg.pdf({ path: `${OUT}/${name}.pdf`, preferCSSPageSize: true, printBackground: true, tagged: true });
  await pg.close();
  console.log(name);
}
await br.close();
