# TMA4245 Øv

Øveside for TMA4245 Statistikk: fagstoff, flashcards og eksamensoppgaver i samme rekkefølge som emnematrisa.

## Struktur

- `src/` – kilden: felles stil (`style.css`), felles skript (`app.js`) og innholdet på hver side (`pages/`).
- `build.py` – bygger alle sidene. Kjør `python3 build.py` etter endringer i `src/`.
- `site/` – ferdige HTML-sider. Det er denne mappen Cloudflare publiserer.
- `wrangler.jsonc` – forteller Cloudflare-Workeren `stat` at den skal servere `site/`.

## Publisering

Workeren `stat` er koblet til dette repoet. Hver push til hovedbranchen publiseres automatisk.
Build command står tom, og deploy command er `npx wrangler deploy`.
