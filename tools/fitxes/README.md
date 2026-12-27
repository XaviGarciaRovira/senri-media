# Fitxes d'hiragana

`build-fitxes.mjs` genera tres PDF (A4): fitxes per a professors en català i en castellà, i la fitxa del repte de 21 dies.

```bash
git clone --depth 1 https://github.com/KanjiVG/kanjivg.git
pip install segno   # el codi QR
NODE_PATH=$(npm root -g) node build-fitxes.mjs --senri ../../../senri --kanjivg kanjivg --out out
```

- El contingut surt de Senri i el script s'atura si una paraula no hi és o fa servir un kana que encara no s'ha vist.
- Avisa si algun contingut no cap a la pàgina.
- Traços: KanjiVG (CC BY-SA 3.0); el crèdit surt a cada pàgina i s'ha de mantenir.
- Els QR porten `utm_campaign` `fitxa-ca`, `fitxa-es` i `reto-ficha`.
- Els PDF no es desen aquí: són als fitxers del projecte (carpeta `fitxes`).
