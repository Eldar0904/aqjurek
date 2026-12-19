# Ақжүрек (Aqjurek) — nanny directory for Kazakhstan

Aqjurek ("kind heart" in Kazakh) is the product name. This repository replaces the earlier Eldar0904/nanny-listing-app-for-kazakhstan, which keeps the history up to the move.

A directory that lists only nannies working in Kazakhstan, in Kazakh and Russian (Қаз / Рус switch).

- **Families** filter profiles by city, language, child's age (babies to primary school and older), help needed (school pickup, homework, clubs, walks, cooking…), schedule and hourly rate in ₸, then contact the nanny by phone, WhatsApp or Telegram.
- **Nannies** sign in and publish, edit or remove their own profile. A profile needs a Kazakhstan city and a Kazakhstan mobile number (+7 7xx).

## How it runs

The whole app is one file, `index.html`. It is published as a Claude artifact and stores profiles with the artifact's `db` capability, so it only loads data when opened on claude.ai.

- Artifact: https://claude.ai/artifact/Q8cw96LBMLtfmdCDcnCTbQ
- Capabilities declared on the artifact:
  - `db` rules: `nannies` read `view`, write `owner`; `nannies/{self}` write `interact` (each nanny writes only her own profile, the owner can moderate)
  - `user` (to know who is signed in)
- Data: one document per nanny at `nannies/<user id>` with `name, city, district, exp, rate, phone, tg, langs[], ages[], tasks[], avail[], about, updated`. Cities, languages, ages, tasks and schedules are stored as fixed English keys and translated only on screen.

## Landing page and social kit

- `docs/index.html` — public landing page in Kazakh and Russian (Қаз / Рус switch, `?lang=ru` also works). Live at https://eldar0904.github.io/aqjurek/. It is served from `public/aqjurek/` in the Eldar0904.github.io repository, because GitHub Pages is not enabled for this one: after changing `docs/`, copy it there. The old address https://eldar0904.github.io/nannies/ redirects to it. `.github/workflows/pages.yml` can publish straight from here once Pages is on (Settings → Pages → Source: GitHub Actions); it runs by hand only for now.
- `docs/socials/` — feed posts for families and for nannies (1080×1350), a Story (1080×1920), each in Kazakh and Russian, plus `og-image.png` (1200×630) and `captions.txt` (captions, alt text, posting notes). Nothing has been posted.
- `socials-src/` — the template and script that render the images: `node socials-src/render.js` (needs Playwright).

Headings use Montserrat because it covers every Kazakh letter (Қ, Ғ, Ү, Ұ, Ә, Ө, Ң, І, Һ).

## Status

- The Kazakh text needs a check by a native speaker before wider sharing.
- The catalog is a pilot: it opens by invitation and needs a Claude account.
