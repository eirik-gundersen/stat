# TMA4245 Øv

Øveside for TMA4245 Statistikk: fagstoff, flashcards og eksamensoppgaver i samme rekkefølge som emnematrisa.

## Struktur

- `site/` – ferdige HTML-sider. Det er denne mappen Cloudflare publiserer.
- `site/index.html` – forsiden.
- `site/tema/N.html` – én side per tema i emnematrisa.
- `wrangler.jsonc` – forteller Cloudflare-Workeren `stat` at den skal servere `site/`.

## Publisering

Workeren `stat` er koblet til dette repoet. Hver push til hovedbranchen publiseres automatisk.
Build command står tom, og deploy command er `npx wrangler deploy`.
