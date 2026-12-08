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

Open `art/preview.html` (or `index.html`) in any browser. After the loading screen the game glides into the kingdom. Tap the bubbles to collect (gold and supplies go to the top bar; flour, vegetables and apples go to the **Kingdom Storage**), tap the **Bakery** to bake bread and pies, deliver goods at the **Royal Order Board**, tap buildings to see info and upgrade them, open Quests and the Shop, and change language or day/night in **Settings**. Drag to look around; scroll or pinch to zoom.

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
