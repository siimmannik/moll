# MÖLL

3D areenimäng brauseris: https://moll.cofoundergame.com/

Online-mäng: loo tuba ja saada sõbrale link.

## Arendus

Lähtekood ja ehitus on samas repos:

- `src/` – mängu kood (tuum `index_v53_backup.html`, kihid `v54/`, `v56.js`, `v58.js`, `v61.js`, `v65.js`, `vm.js`, stiilid `themes.js`)
- `tools/` – ehitus (`rebuild.sh`, `patch_*.py`) ja testide abifailid
- `build/` – pakkija (`build.mjs`), teegid (`vendor/`), ikoonid ja manifest (`static/`)
- `blender/` – mudelite skriptid
- juurkaust (`index.html`, `models/`, `vocals/`) – ehitatud mäng, mida näitab GitHub Pages

Muudatuse tegemine: muuda faile kaustas `src/`, siis

    bash tools/repo_build.sh

See ehitab mängu ja uuendab juurkausta `index.html`-i. Juurkausta `index.html`-i käsitsi ei muudeta. Vaja on Node'i ja Python 3.

## Tekstid ja keeled

Kõik mängijale nähtavad tekstid on failis `src/i18n/et.json` (võti → tekst või repliikide loend). Koodi sisse teksti ei kirjutata.

- koodis: `TX('võti')`, muutujatega `TX('hud.wave',{n:state.wave})` (tekstis `LAINE {n}`), repliikide loend `TXL('võti')`
- HTML-is (ka koodi sees olevas HTML-tekstis, mis käib läbi `TXH('…')`): `{{võti}}`
- nimed, mille võti selgub töö käigus (kaardid): `TXD('map.',nimi)`; kaardi nimi ise (`Krüpt`, `Linn` …) on koodis tunnus ja seda ei tõlgita
- uus keel = uus fail `src/i18n/<keel>.json` samade võtmetega

Keeled: eesti (`et.json`, mängu nimi MÖLL) ja inglise (`en.json`, mängu nimi RUMBLE).

- Eesti leht on juurkaustas, inglise leht kaustas `en/` (moll.cofoundergame.com/en/). `en/index.html` teeb ehitus ise: sama leht, kus on `window.MOLL_LANG="en"`, oma manifest ja ikoonid (`build/static/en/`); mudelid ja hääled on ühised.
- Keel on lehe avamisel paigas: aadressi `?lang=en` või `?lang=et` (jääb brauserisse meelde), siis lehe enda keel, siis viimati valitud keel, muidu eesti.
- Menüü all on keelenupp, mis salvestab valiku ja viib teise keele lehele.
- `node tools/langtest.js` (vajab Playwrighti) avab mõlemad lehed, mängib kummaski keeles neli režiimi läbi ja kontrollib nime, keelenuppu ning seda, et inglise lehele ei jääks eestikeelset teksti.

Ehitus (`tools/rebuild.sh`) käivitab `node tools/check_i18n.js` ja katkeb, kui võti on puudu, kui keeltes on eri võtmed või kohatäited, või kui koodis on nähtav tekst väljaspool tabelit. Nimed, mida mängija ei näe (animatsioonid, klahvid, salvestuste võtmed), on erandite failis `tools/i18n_allow.json`.

Reegel: iga uus tekst lisatakse samas muudatuses kõigisse keelefailidesse.

## Sujuvuse mõõtmine

Aadressi lõppu `?perf` (nt https://moll.cofoundergame.com/?perf) toob ekraaninurka mõõtja: kaadrisagedus (keskmine, halvim 1%, jõnksud), mängu loogika ja joonistamise aeg, joonistuskäsud, kolmnurgad, tuled, mälu. Nupud `bloom`, `ssao`, `varjud`, `teravus` lülitavad efekte ajutiselt (ei salvestu), et näha, mis selles seadmes kui palju maksab; `raport` kopeerib mõõdetu tekstina. Ilma `?perf`-ita mõõtja ei käivitu. Kood: `src/perf.js`.

`node tools/perf/measure.js` mõõdab ehitatud mängu kindlates stsenaariumides (areenid, boss, kahekesi, ilm, mobiil) ja trükib tabeli; `--json fail.json` salvestab kõik arvud. Pilves on graafika tarkvaraline, seega FPS-i sealt ei saa: võrreldavad on loendused (joonistuskäsud, kolmnurgad) ja JS-ajad. Enne ja pärast optimeerimist käivita sama skript ja võrdle.
