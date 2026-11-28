# System Design Course

Slide decks for the System Design course, built with [Slidev](https://sli.dev/).

## Structure

- `sessions/` — one deck per session, zero-padded to 3 digits so 100+ sessions stay in order (e.g. `sessions/003-scalability.md` or `sessions/003-scalability/slides.md`).
- `shared/` — shared theme, styles (`styles/index.css`, `styles/scalability.css`, `styles/hashing.css`), diagram components (`ScGlyph`, `ScArrow`, and the hash-ring set `ScRing`, `ScRingArc`, `ScRingNode`), footer (`global-bottom.vue`), and Slidev/Vite setup loaded automatically for every session.

## Commands

```bash
pnpm install

pnpm sessions              # list all sessions
pnpm dev 003               # run session 003 (also accepts "3" or "scalability")
pnpm build 003             # static build into dist/003-scalability/
```

While presenting:

| Action | URL / key |
| --- | --- |
| Audience view | http://localhost:3030 |
| Presenter notes + timer | press `p` or http://localhost:3030/presenter/ |
| Overview | press `o` |
| Fullscreen | press `f` |
| Next / previous | Space or arrow keys |

## Adding a new session

Create a new file in `sessions/`, for example `sessions/004-load-balancing.md`, and run:

```bash
pnpm dev 004
```
