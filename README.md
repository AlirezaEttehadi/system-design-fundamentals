# Caches

A [Slidev](https://sli.dev/) talk from the Caches working doc. Dark deck, presenter notes on every slide, 50-minute timer.

## Present today

The server is already running if you just generated this. Otherwise:

```bash
pnpm install
pnpm dev
```

Then:

| What | URL / key |
| --- | --- |
| Audience view | http://localhost:3030 |
| **Presenter notes + timer** | press `p` or http://localhost:3030/presenter/ |
| Overview / skip around | press `o` |
| Fullscreen | press `f` |
| Next / previous | Space or arrow keys |
| Phone remote | the `remote control` URL printed in the terminal |

Put **presenter view on your laptop** and **the audience view on the projector**.

## If you are short on time

Keep **hits/misses**, **strategies**, **invalidation**, and **stampede**. Compress eviction and CDN from the overview.

## Scalability deck (Persian-narrated video)

`scalability.md` is a separate 24-slide deck: English on-slide text, Persian presenter notes on every slide.

```bash
pnpm dev:scale     # http://localhost:3032 (notes: press p)
pnpm build:scale   # static build into dist-scale/
pnpm export:scale  # PDF/PNG export
```

Diagrams use the shared `ScGlyph` / `ScArrow` SVG components (`components/`) and styles scoped to `.sc` in `styles/scalability.css`. Set `section: Name` in a slide's frontmatter to show a section marker in the footer.

## Export a PDF later

```bash
pnpm add -D playwright-chromium
pnpm export
```
