# Ақжүрек logo

**Idea:** a white heart (*ақ жүрек*) whose top curls like the Kazakh *қошқар мүйіз* (ram's horn) ornament, on sky blue, with a small gold sun as on the flag of Kazakhstan. Gold is only a small accent: never a wide band under blue, which reads as the flag of Ukraine.

| File | Use |
|---|---|
| `aqjurek-logo-kk.svg` / `.png` | Main logo: icon, name, Kazakh tagline. On white or light backgrounds |
| `aqjurek-logo-ru.svg` / `.png` | Same with the Russian tagline «Няни Казахстана» |
| `aqjurek-logo-latin.svg` / `.png` | Latin spelling **Aqjurek**, for domains and international use |
| `aqjurek-logo-kk-white.svg` / `.png` | All white, for sky-blue or photo backgrounds |
| `aqjurek-icon.svg`, `aqjurek-icon-1024/512/180.png` | App icon, social profile picture, favicon (180 = Apple touch icon) |
| `aqjurek-mark.svg`, `aqjurek-mark-white.svg` | The heart alone, one colour |
| `aqjurek-wordmark.svg` | The name alone |
| `logo-sheet.png` | Overview of every version |

**Colours:** sky blue `#00a3c4`, gold `#fec50c`, ink `#0d2530`, grey `#4b6470`.

**Type:** Montserrat ExtraBold (name) and SemiBold (tagline), converted to outlines, so the files need no font installed. Montserrat is under the SIL Open Font License.

**Rules:** keep clear space around the logo of at least half the icon's height; don't stretch, recolour or add effects. Below about 32 px use the icon alone.

**Rebuilding:** `build.py` and `tp.py` generate the SVGs. They need `fonttools` and `mont.ttf`, the Montserrat variable font from github.com/google/fonts (ofl/montserrat).
