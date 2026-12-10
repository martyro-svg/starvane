# Starvane

**Starvane: Sky Clan Builder** — a long-term browser city builder about a Norse sky clan on a floating island. Rune-tech Vikings: turf-roofed longhouses, dragon-prowed sky ships and glowing rune circuits, growing from a small clan hearth to a realm among the stars.

![Starvane art preview](art/preview-day.png)

## What's in this repo (so far)

| Folder | Contents |
|---|---|
| `docs/GAME_DESIGN.md` | The full game design document |
| `art/` | Era 1 art as SVG files + `preview.html` (playable UI demo: collect, upgrade, quests, shop, EN/DE/ES, day/night) |
| `tools/` | Python art generator that draws all buildings in the Starvane style (+ free fonts in `tools/fonts/`) |
| `locales/` | Game texts in English (`en.json`), German (`de.json`) and Spanish (`es.json`) |

## View the art

Open `index.html` (the same game as `art/preview.html`) in any browser. After loading, sign in (simulated in the preview) and name your kingdom; the game then glides into the island. Tap the bubbles to collect (Runecoin and Starsteel go to the top bar; flour, vegetables and apples go to the **Clan Storage**), tap the **Hearth Bakery** to bake, deliver goods at the **Jarl's Order Board**, tap buildings to upgrade them (builders, growing timers, Great Hall era limits), open Quests, Gifts and the Shop, and change language, day/night or log out in **Settings**. Drag to look around; scroll or pinch to zoom.

**Live:** https://starvane.foxfrosted.workers.dev

**Accounts:** sign-in (email + password, Google, Facebook), unique usernames and kingdom names run on the Cloudflare Worker in `worker/` with a D1 database. Setup steps: [docs/SETUP_ACCOUNTS.md](docs/SETUP_ACCOUNTS.md). Without the server (e.g. opening the file directly) the game runs in demo mode.

## Rebuild the art

Requires Python 3 (no extra packages).

```bash
python3 tools/build_art.py
```

This regenerates every SVG in `art/buildings/` and the preview page. To change a building, edit `tools/buildings.py`; to change colours or materials for the whole game, edit the palette and textures in `tools/iso.py`.

The art style is a mix of Clash of Clans (chunky shapes, thick outlines, bold colours) and Civilization (natural materials: stone, timber, tiled and thatched roofs). Fonts: Lilita One and Cinzel (SIL Open Font License).

## Languages

All player-facing text lives in `locales/`. Every file uses the same keys. When you add a text, add it to all three files.

## Tech plan

GitHub + Cloudflare (Pages, Workers, D1, Durable Objects) + Stripe. See section 17 of the design document.
