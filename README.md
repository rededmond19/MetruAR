# Colonia Dacica

City-builder izometric (three.js) plasat în Dacia romană, în jurul anului 200 p.Chr.
Situri jucabile: Apulum, Potaissa, Porolissum, Drobeta, Ampelum, Micia, Tibiscum, Romula, Dierna, Ulpia Traiana Sarmizegetusa.

## Structură

| Folder | Conținut |
|---|---|
| `game/` | Jocul propriu-zis (`index.html`, `lib/` three.js r147, `tex/`, `mdl/`, `art/`) și `manifest.json` |
| `android/` | Învelișul Android (WebView) + `build.sh` (fără Gradle) |
| `tools/make_manifest.py` | Regenerează `game/manifest.json` |
| `dev/` | Sursele de lucru: `index.src.html` + `patch.py`/`patch2.py`, scripturile Blender (`trees.py`, `leaves.py`, `houses.py`) și fișierele `.blend` |
| `.github/workflows/` | `apk.yml` (construiește și publică APK-ul), `manifest.yml` (ține manifestul la zi) |

## Cum se actualizează jocul

1. Modifică fișierele din `game/`.
2. `python3 tools/make_manifest.py` (dacă uiți, workflow-ul `Manifest` o face după push).
3. `git commit` + `git push` pe `main`.

La următoarea pornire aplicația compară `game/manifest.json` de pe GitHub cu versiunea locală,
descarcă doar fișierele schimbate (verificate SHA-256) și pornește noua versiune.
Fără rețea, pornește ultima versiune descărcată. Salvările nu sunt afectate.
GitHub ține `raw.githubusercontent.com` în cache circa 5 minute, deci o actualizare poate apărea cu această întârziere.

## APK

APK-ul curent: [Releases → apk](../../releases/tag/apk) · link direct:
`https://github.com/rededmond19/ColoniaDacica/releases/download/apk/ColoniaDacica.apk`

Se reconstruiește doar când se schimbă `android/`. Pentru ca un APK nou să se instaleze peste cel vechi
trebuie semnat cu aceeași cheie: secretele `KEYSTORE_B64` (keystore JKS în base64, alias `colonia`) și `KS_PASS`.
Fără ele, `build.sh` semnează cu o cheie temporară.

Build local: `ANDROID_HOME=/cale/sdk bash android/build.sh`.

## Rulare în browser

`cd game && python3 -m http.server 8000`, apoi `http://localhost:8000`.

## Credite

- three.js r147 (MIT), `waternormals` din exemplele three.js (MIT)
- Texturi ambientCG `Ground037`, `Rock023` (CC0); HDRI și modele Poly Haven (CC0)
- Arbori, frunziș, stânci și case modelate în Blender (scripturile din `dev/blender/`)
