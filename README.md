[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vu4292361-hub/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vu4292361-hub/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# 4 December 2026 — The World in One Page

Entry for the make.fun bounty **“Sum up 4 December's world news in one image”**
(https://make.fun/bounty/news-image-20261204).

## What this is

A one-page newspaper front page summarising the seven biggest world stories
of Friday 4 December 2026:

1. **Senate grills Nvidia chief over China chips** — CEO Jensen Huang faces a
   fiery US Senate hearing on export-controlled AI chips reported to have
   reached China; senators accuse him of misleading the public.
2. **Kyiv under fire** — Russian strikes hit a shopping centre in Kyiv in a
   fresh wave of deadly attacks across Ukraine.
3. **Strongest El Niño on record** — the UN says the strongest El Niño ever
   recorded is set to peak in December–January.
4. **Norway ousts Nobel chair** — Norway's ruling party removes the Nobel
   Peace Prize committee chair in a rare move.
5. **India passes women's seats bill** — both houses of parliament pass bills
   on women's reservation and delimitation.
6. **UN seeks $2.8bn for Africa** — the UN appeals for $2.8 billion to tackle
   famine and malnutrition in the Horn of Africa.
7. **Trump issues 63 pardons** — including a posthumous pardon for
   heavyweight great Joe Louis.

## How the image was made

The image is **drawn entirely in code** (`draw_frontpage.py`, Python + Pillow,
DejaVu Serif/Sans) — no text-to-image generation, so no garbled or misspelled
text. Every fact was checked against same-day reporting (BBC, NBC News, The
Daily Jagran, Jagran Josh, UN/WMO, 4 Dec 2026); sources are credited in the
image footer. No figures were invented.

## How the entry program works

`main.py` (Python 3.13, stdlib only) copies the bundled `entry.png` to
`/output/entry.png`. No network, no randomness, no clock — two runs write
byte-identical output, as the brief requires. (The brief explicitly allows
“the simplest program copies an image the repository holds”.)

## Files

- `entry.png` — the image, 1024×1024, 141,758 bytes (limit: 1 MiB)
- `main.py` — the entry program
- `draw_frontpage.py` — the script that drew `entry.png` (kept for transparency)
- `TRANSCRIPTS.md` — build-session transcript summary
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
