# Starvane — Game Design Document

**Starvane: Sky Clan Builder**
*A long-term browser city builder about a Norse sky clan on a floating island, rising from a turf-roofed village to a rune-powered realm among the stars.*

> Status: Draft v0.9 · December 2026 — Great Hall gates eras, storage limits by era, tree clearing, extra land plots with Stargems
> All numbers in this document are **starting values for balancing**, not final. Expect them to change after playtesting.

---

## Table of contents

1. [Overview](#1-overview)
2. [Story & setting](#2-story--setting)
3. [Core gameplay loop](#3-core-gameplay-loop)
4. [Resources & currencies](#4-resources--currencies)
5. [Buildings](#5-buildings)
6. [Goods, storage & crafting](#6-goods-storage--crafting)
7. [Expanding the kingdom](#7-expanding-the-kingdom)
8. [Progression: the 25 eras](#8-progression-the-25-eras)
9. [Research tree](#9-research-tree)
10. [Expeditions into the Mists](#10-expeditions-into-the-mists)
11. [Playing together: social features](#11-playing-together-social-features)
12. [Market & trading](#12-market--trading)
13. [Events, quests & retention](#13-events-quests--retention)
14. [Monetization: Stargems](#14-monetization-stargems)
15. [Endgame: Ascension & Beyond the Stars](#15-endgame-ascension--beyond-the-stars)
16. [Art & audio direction](#16-art--audio-direction)
17. [Technical architecture & languages](#17-technical-architecture--languages)
18. [MVP scope & roadmap](#18-mvp-scope--roadmap)
19. [Open questions](#19-open-questions)

---

## 1. Overview

| | |
|---|---|
| **Name** | Starvane (store/search title: *Starvane: Sky Clan Builder*) |
| **Genre** | Persistent online city builder / idle strategy |
| **Theme** | **Rune-tech Vikings** on floating sky islands: Norse longhouses, dragon-prowed sky ships and runestones, powered by glowing rune circuits and aether crystals. Grows steadily more sci-fi and star-bound in later eras |
| **Inspiration** | Forge of Empires (progression), Clash of Clans (look, economy, premium currency), Civilization (ages, research, rich world) |
| **Platform** | Web browser (desktop + mobile), no download. Installable as a PWA later. |
| **Session style** | Short check-ins (2–10 min) several times a day |
| **Target length** | ~4.5 years for an active free player to finish era 25, plus an endless endgame |
| **Business model** | Free to play, premium currency (**Stargems** 💎), cosmetics, season pass |
| **Languages at launch** | English, German, Spanish |
| **Target audience** | 16–45, fans of casual strategy, cozy builders and idle games |

### Unique selling points

1. **Your island floats in the sky.** It grows seamlessly as you add land plots, and special islets float beside it on rune bridges.
2. **Neighbours drift past.** Friends' kingdoms float around yours and you can visit them with one tap.
3. **Every kingdom has a public link** (`starvane.com/@name`) that opens instantly in any browser, which is the main growth engine.
4. **A sky that follows real time.** Sunrise, daylight and starry nights match the player's local time; windows light up at night.
5. **Expeditions into the Mists.** A non-violent adventure layer: send sky ships to explore, loot ruins and uncover the story.
6. **From clan hearth to the heavens.** 25 eras that start as a cosy Viking village and grow into a rune-tech sky realm that reaches the stars.
7. **Better together.** Alliances, a player market, the Mead Hall, daily gifts, mentors and Twin Isles make helping friends rewarding for both sides.
8. **An island that grows with you.** Clear forests, add land plots, link special islets by bridges and later raise floating districts — every island gets a unique shape.

---

## 2. Story & setting

> *Long ago the World Tree cracked, and the old lands tore loose and rose into the sky as floating isles. Your clan survived on one small isle. Above your Great Hall turns the **Starvane**, an ancient star-shaped vane forged by the first rune-smiths, which always points toward the lost heavens. Rekindle the old rune-tech, sail your longships through the Mists, and follow the Starvane to the stars.*

### Key story beats

- **The Sundering.** The World Tree cracked and the old world broke apart. Floating isles now drift above an endless sea of clouds.
- **The Clan Hearth.** Each player is the **Jarl** of one small isle with a handful of clansfolk, a turf hut or two and an old Great Hall.
- **The Runes wake.** The isles are laced with ancient rune circuits. Each era the clan relearns more of the old rune-tech: aether mills, starsteel forges, sky ships, and finally star-gates.
- **The Mists.** A wall of glowing mist separates the isles. Ruins of the old rune-smiths, lost treasure and forgotten machines hide inside.
- **The Starvane.** The oldest relic of the clan. Research slowly reveals that it is the key to **the Bifröst**, a bridge of light to the lost heavens.
- **The Goal.** Grow from clan to realm to sky empire, open the Bifröst and sail beyond the stars (eras 21–25).

### Tone

Warm, hopeful and adventurous, with light humour: "cozy Vikings", not grim raiders. Bright and colourful, never bloody; shields and longships are for show, trade and exploring. Story is told in small pieces: sagas, old rune maps, carvings and advisor chats unlocked through research and expeditions.

### Advisors (recurring characters)

| Character | Role |
|---|---|
| **Skald Ilen Mor** | The clan's storyteller and steward, tutorial guide and saga narrator |
| **Pip, the clan raven** | Cheeky raven in a tiny horned helmet, comic relief, gives tips and daily quests |
| **Seer Sahra Venn** | Rune-reader and stargazer, introduces research and the Starvane's secrets |
| **Old Kesh** | Sky-ship captain and trader, runs the market and the expedition harbour |

---

## 3. Core gameplay loop

### Minute-to-minute (one session)

1. Open the kingdom and see what's ready (✓ icons over buildings).
2. **Collect** Runecoin, Starsteel and goods.
3. **Start new production** in workshops (choose 5 min / 1 h / 4 h / 8 h / 1 day).
4. Spend **Knowledge** on research or on Wonders.
5. **Boost** 5–10 neighbours (free, daily).
6. Check returning **sky ships** and send new expeditions.
7. Place or upgrade buildings, rearrange the kingdom.

### Day-to-day

- Daily quests from Pip (3 per day).
- Daily login reward streak.
- Alliance tasks and chat.
- Plan which research to unlock next.

### Long-term

- Finish the research tree of the current era → advance to the next era.
- Level up Wonders (landmark buildings).
- Expand the island with new land plots and special islets.
- Climb leaderboards, finish seasonal events.

### Time model (important for the server)

Production is **timestamp-based**. The server stores *when* a production started and *what* was chosen. Nothing ticks in the background. When the player collects, the server checks `now >= started_at + duration`. This keeps server costs near zero and makes cheating impossible.

---

## 4. Resources & currencies

| Resource | Icon | Source | Used for | Storage cap |
|---|---|---|---|---|
| **Runecoin** | 🪙 | Homes | Building, upgrading, expedition fuel. Gold coins stamped with a glowing rune | Yes (Treasury raises it) |
| **Starsteel** | 🔩 | Rune Forges | Building, upgrading, goods production | Yes (Clan Vault raises it) |
| **Villagers** | 👥 | Homes (population) | Required to staff workshops & goods buildings | Not stored — a balance |
| **Happiness** | 🙂 | Decorations, culture buildings | Production bonus or penalty | Not stored — a percentage |
| **Knowledge** | 📖 | Regenerates over time + Seer's Spire | Research, Wonders | 10 in the bar, unlimited as items |
| **Era goods** | 🔷 | Goods buildings (3 per era) | Era research, era buildings, Wonders | Yes |
| **Stardust** | ✨ | Expeditions, events, achievements | Special buildings, ship upgrades | No |
| **Stargems** | 💎 | Real money + small free amounts | Premium (see section 14) | No |

### Storage limits by era (Clash of Clans style)

- Each currency has its own storage building: **Treasury** (Runecoin), **Clan Vault** (Starsteel), **Clan Storage** (goods; upgraded with vault parts). Several can be built; each adds to the limit.
- Storage buildings follow the Great Hall rule: their **max level and how many you can own depend on the Great Hall level**, so limits rise step by step with every era.
- **Rule of thumb:** fully upgraded storages hold about **20% more than the most expensive upgrade of that era** (usually the Great Hall's last level). Players never need more than they can store, but can't hoard much across eras.
- When a storage is full, production of that currency stops and the collect bubble shows a red **"Full"**, a reason to spend, upgrade or deliver orders.
- Stargems have no limit. Knowledge has its own bar (see below).

| Age | Runecoin | Starsteel | Goods |
|---|---|---|---|
| I (eras 1–5) | 20k → 150k | 6k → 50k | 200 → 600 |
| II (6–10) | 200k → 1M | 70k → 350k | 700 → 1,500 |
| III (11–15) | 1.2M → 5M | 400k → 1.8M | 1,600 → 3,000 |
| IV (16–20) | 6M → 20M | 2M → 7M | 3,200 → 5,000 |
| V (21–25) | 25M → 80M | 8M → 25M | 5,500 → 8,000 |

### Happiness

`Happiness = (provided by buildings) / (required by villagers) × 100%`

| Happiness | Effect on Runecoin & Starsteel production |
|---|---|
| ≥ 140% (Joyful) | +20% |
| 100–139% (Content) | +0% |
| 60–99% (Restless) | −25% |
| < 60% (Unhappy) | −50% |

### Knowledge

- Regenerates **1 Knowledge per hour**, holding up to **10** in the bar (fills in 10 hours, so two check-ins a day keep it from going to waste).
- Extra Knowledge can be stored as **Scrolls** (items) from quests, Wonders and expeditions.
- **Bigger bar:** each Seer's Spire level adds +1 space (10 → 14). Players can also buy up to 5 permanent +1 expansions with Stargems (40 / 80 / 120 / 160 / 200 💎), so the bar can reach about 19, with a little more from later-era research.
- **Fill up with Stargems:** refill the whole bar for 30 💎, at most twice a day, so paying speeds up research without skipping it.
- Knowledge can also be bought with Runecoin in a small daily amount (price increases with each purchase that day).

---

## 5. Buildings

### Categories

| Category | Purpose | Examples (era 1) |
|---|---|---|
| **Homes** | Villagers + Runecoin | Turf Hut |
| **Workshops** | Starsteel (player picks a production time) | Rune Forge |
| **Goods buildings** | Era goods (double output next to a matching resource deposit) | Windmill + Wheat Field |
| **Culture & decorations** | Happiness | Bonfire, Village Well, banners, flower beds |
| **Utility** | Storage, Knowledge, defence look, expeditions | Clan Vault, Seer's Spire, Watchtower, Sky Harbour (era 3) |
| **Wonders** | Landmark buildings with special bonuses, levelled with Knowledge | see below |
| **Special** | Event rewards and premium cosmetics, with mixed bonuses | Statues, fountains, themed houses |

Cobblestone **roads** connect buildings to the **Great Hall**. Unconnected buildings don't produce, as in Forge of Empires.

### Era 1 buildings (Founding)

| Building | Type | Size | Cost | Build time | Output |
|---|---|---|---|---|---|
| Great Hall | Utility | 4×4 | — (start) | — | Starting point, small Runecoin storage, the Starvane on its tower |
| Turf Hut | Home | 2×2 | 40 🪙 | 30 s | +8 👥, 120 🪙 per 1 h |
| Shingle Hut | Home | 2×2 | 90 🪙 · 20 📦 | 2 min | +12 👥, 180 🪙 per 1 h |
| Jarl's Longhouse | Home | 2×2 | 3,000 🪙 · 200 📦 | 30 min | +20 👥, 1,200 🪙 per 8 h (slow but rich) |
| Vegetable Garden | Harvest | 2×2 | 80 🪙 | 1 min | 4 Vegetables per 2 h → Storage |
| Apple Orchard | Harvest | 2×2 | 120 🪙 | 2 min | 3 Apples per 3 h → Storage |
| Bakery | Crafting | 2×2 | 300 🪙 · 100 📦 | 5 min | Bread, Vegetable Pie, Apple Pie |
| Jarl's Order Board | Utility | 1×1 | — (free) | — | 3 Jarl's Orders at a time |
| Rune Forge | Workshop | 2×2 | 60 🪙 | 1 min | Uses 5 👥. 5 min: 8 📦 · 1 h: 40 📦 · 4 h: 100 📦 · 8 h: 150 📦 · 1 d: 260 📦 |
| Wheat Field | Goods (input) | 2×2 | 50 🪙 | 1 min | Grain for the Windmill |
| Windmill | Goods | 2×2 | 150 🪙 · 60 📦 | 5 min | 3 Flour per 1 h → Storage |
| Bonfire | Culture | 1×1 | 30 🪙 | 20 s | +40 🙂 |
| Village Well | Culture | 1×1 | 80 🪙 | 1 min | +70 🙂 |
| Clan Vault | Utility | 2×2 | 120 🪙 · 40 📦 | 5 min | +500 📦 storage |
| Seer's Spire | Utility | 2×2 | 200 🪙 · 80 📦 | 10 min | +1 📖 every 12 h (collect) |
| Watchtower | Decoration | 1×1 | 100 🪙 · 30 📦 | 3 min | +50 🙂, reveals nearby Mist sectors |
| Cobblestone Road | Road | 1×1 | 5 🪙 | instant | Connects buildings |

### Scaling rules

- **Upgrading within an era:** max level 5 per building. Costs and times grow with every level (see the upgrade table below). Each level gives **+20% of the base output** and a visible upgrade (new roof, banners, extra floor). Example, Turf Hut: 120 → 144 → 168 → 192 → 216 Runecoin per hour. Costs grow faster than rewards (×1.8 vs +20%), so the newest buildings of the next era are always the better deal.
- **Between eras:** each new era's buildings cost about **×2.2** more Runecoin/Starsteel than the previous era's but produce about **×2.4** more, so upgrading to new buildings is always worth it.
- **Era goods reset the scale:** each era introduces 3 new goods, so numbers never explode into trillions.

### Upgrade times & costs (Clash of Clans style, but gentler)

Every level costs more and takes longer, and the curve steepens with each era — but the longest timers stay far below Clash of Clans' multi-week upgrades.

| Era / Age | Level 1→2 | 2→3 | 3→4 | 4→5 | Great Hall upgrade |
|---|---|---|---|---|---|
| Era 1–2 | 1 min | 10 min | 1 h | 3 h | 6 h |
| Era 3–5 | 15 min | 1 h | 4 h | 8 h | 12 h |
| Age II (6–10) | 1 h | 3 h | 8 h | 16 h | 1 day |
| Age III (11–15) | 2 h | 6 h | 12 h | 1 day | 2 days |
| Age IV–V (16–25) | 4 h | 10 h | 1 day | 2 days | 3 days (maximum) |

- **Cost per level:** `Runecoin × 1.8^(level − 1)`; from level 3 also Starsteel (≈25% of the Runecoin cost); from Age II also era goods.
- **Builders:** players start with **2 builders**. Each upgrade or new building occupies one builder until it's finished. A 3rd builder is earned in era 3, a 4th from an achievement chain, and a 5th can be bought (500 💎) — so there's always a free path.
- **Speeding up:** Finish-now costs Stargems (`ceil(2 × hours^0.8)`), and friends' "Lend a Hand" helps cut timers too.
- **Never stuck:** while builders work, players still collect, craft, deliver orders and explore, so waiting never means doing nothing.
- **First session:** the first few upgrades are almost instant, so new players feel progress straight away.

### Wonders (landmarks)

Unique, large landmark buildings unlocked through research. Each needs era goods to build and is then levelled up with **Knowledge**, which can come from the owner *and from other players* (as with Great Buildings in Forge of Empires). Contributors get rewards back. Wonders have **no max level**.

| Wonder | Era | Bonus |
|---|---|---|
| The Golden Granary | 3 | +X% Runecoin production |
| The Great Lighthouse of the Mists | 5 | Free Starsteel every day + expedition range |
| The Seers' Observatory | 9 | Extra Knowledge regeneration |
| The Dragon Roost | 19 | Expedition rewards +X% |
| The Starvane Spire | 25 | Ascension bonus (endgame) |

---

## 6. Goods, storage & crafting

Everything a player harvests has a use. Harvesting gives **XP**, and the goods go into the **Clan Storage**, where they can be crafted into better goods, delivered to **Jarl's Orders**, traded on the **Market**, or spent on research and buildings. Every era adds new goods and recipes, so the economy keeps getting richer.

### The Clan Storage

- One shared storage for all goods (harvested and crafted). Opened from the **Storage** button or by tapping a Clan Vault.
- **Capacity** starts at 200 items; each Clan Vault adds +100, upgrades add more. A full storage stops harvest buildings from producing, which gives a reason to craft, deliver or trade.
- Runecoin and Starsteel keep their own counters (top bar). Knowledge has its own bar (10 max).
- Locked goods of future eras are shown greyed out with "Era 2", "Era 3"… so players always see what's coming.

### Vault parts (storage upgrades)

Storage upgrades need special **vault parts** as well as Runecoin, similar to the expansion tools in other builders:

| Part | Stargem price | Free sources |
|---|---|---|
| **Starsteel Bolt** | 8 💎 | Daily quests, friends' gifts, expeditions |
| **Rune Hinge** | 12 💎 | Gifts, Jarl's Orders, alliance rewards |
| **Aether Lock** | 20 💎 | Event rewards, achievement chains, rare expedition loot |

- **Upgrade level n** needs `n + 2` Bolts, `n + 1` Hinges, `n` Aether Locks and `1,500 × 1.8^(n − 1)` Runecoin, and raises capacity by **+30%** (200 → 260 → 340 → …).
- Parts can't be traded on the market (so they can't be farmed with alt accounts), but friends can gift them once a day.
- A patient free player collects one upgrade's worth of parts in about **1–2 weeks**; Stargems let impatient players skip ahead. Parts are shown in the Storage panel with a **Buy** button for each missing part.

### Goods tiers

| Tier | What it is | Era 1 examples | Later examples |
|---|---|---|---|
| **Raw harvest** | Collected from fields, gardens, mines | Flour (Windmill + Wheat Field), Vegetables (Vegetable Garden), Apples (Orchard) | Honey, Wool, Milk, Fish, Iron Ore, Grapes |
| **Crafted** | Made in a crafting building from raw goods | Bread, Vegetable Pie, Apple Pie (Bakery) | Cheese, Cloth, Tools, Wine, Honey Cake |
| **Luxury** | Made from crafted goods (2–3 steps) | — | Feast Platter, Royal Tapestry, Enchanted Elixir |
| **Era goods** | Needed for research and era buildings (section 8) | Flour, Timber, Stone | per era |

### Production chains (examples)

```
Wheat Field → Windmill → Flour ─┬─> Bakery → Bread ─────────────┐
Vegetable Garden → Vegetables ──┼─> Bakery → Vegetable Pie ─────┼─> Mead Hall → Feast Platter (era 4)
Orchard → Apples ───────────────┴─> Bakery → Apple Pie          │
Beehive (era 2) → Honey ─────────> Bakery → Honey Cake ─────────┘
Sheep Pasture (era 2) → Wool → Weaver (era 3) → Cloth → Tailor (era 5) → Royal Tapestry
Dairy (era 2) → Milk → Creamery → Cheese
Mine (era 3) → Iron Ore → Smelter → Iron → Smithy → Tools
```

### Crafting rules

- Each crafting building (Bakery, Weaver, Smithy, Creamery…) has a **queue** (1 slot at first, up to 5 with upgrades) and a list of **recipes**.
- A recipe shows its inputs, output, time and XP. Missing inputs are shown in red.
- When a craft finishes, a bubble appears above the building; tapping it moves the goods to storage (+XP).
- New recipes unlock through research and new eras, and some only through events (e.g., Pumpkin Pie during the Harvest Festival).

### Era 1 recipes

| Building | Recipe | Time | XP |
|---|---|---|---|
| Bakery | 2 Flour → 1 Bread | 5 min | 10 |
| Bakery | 1 Flour + 2 Vegetables → 1 Vegetable Pie | 15 min | 15 |
| Bakery | 1 Flour + 2 Apples → 1 Apple Pie | 15 min | 15 |
| Bakery (era 2) | 2 Flour + 1 Honey → 1 Honey Cake | 30 min | 25 |

### What goods are used for

1. **Jarl's Orders** — a board with 3 orders (e.g., "3 Bread → 400 Runecoin + 25 XP"). Delivering one immediately brings a new order. Bigger orders also give Stargems, Scrolls or decorations. This is the main Runecoin-and-XP loop for active players.
2. **Research & buildings** — many research nodes and higher-level buildings need goods (e.g., the Mead Hall needs Bread and Apple Pie).
3. **Market** — surplus goods are traded with other players (section 12).
4. **Alliance requests** — donate goods to allies (section 11).
5. **Happiness boosts** — serve a Feast at the Great Hall for +50% Happiness for 4 hours.
6. **Events** — event recipes and event orders.

### Houses: fast vs. slow-but-rich

Not every house works the same way. Players choose between **active** and **relaxed** play styles:

| House | Size | Cycle | Runecoin per cycle | Runecoin per hour | Best for |
|---|---|---|---|---|---|
| Turf Hut | 2×2 | 1 h | 120 | 120 | Players who check in often |
| Townhouse (era 2) | 2×2 | 4 h | 420 | 105 | A few visits per day |
| Jarl's Longhouse | 2×2 | 8 h | 1,200 | 150 | Playing once or twice a day; needs Happiness ≥ 100% |
| Guild Hall (era 4) | 3×3 | 12 h | 3,000 | 250 | Late game, costs Starsteel to run |
| Royal Villa (era 6) | 3×3 | 24 h | 7,500 | 312 | Once a day; big upfront cost |

Slow houses pay **more per cycle** and are worth it for casual players, while fast houses reward frequent check-ins. Higher-tier houses cost more to build and take more space, so placing them is a real decision.

### Getting more options over time

| Era | New goods & buildings |
|---|---|
| 1 | Flour, Vegetables, Apples · Bakery · Jarl's Orders |
| 2 | Honey (Beehive), Wool (Sheep Pasture), Milk (Dairy) · Townhouse · Honey Cake |
| 3 | Iron Ore (Mine), Cloth (Weaver), Tools (Smithy), Cheese (Creamery) |
| 4 | Fish (Fishing Hut on the Lake islet), Grapes (Vineyard) · Feast Platter · Guild Hall |
| 5 | Wine, Lanterns, Rope · Market expansion |
| 6+ | Luxury chains (Royal Tapestry, Perfume, Silverware), then magical goods in later ages (Elixirs, Runestones, Star Quartz…) |

---

## 7. Expanding the kingdom

Players expand their island throughout the whole game. A big, well-shaped island is both progress and a status symbol.

### Ways to grow

1. **Clear the starting island (first days).** The starting island is bigger than the buildable area: thick forest, boulders and old ruins cover parts of it. Tap a tree, rock or ruin and press **Clear**: it costs a little Runecoin and uses a builder for a short time (bigger obstacles cost more). Rewards: XP, a little Starsteel or timber, sometimes a vault part, and very rarely 1 💎. New obstacles (a pine grows, a boulder falls from the sky, a mushroom ring) appear on free land, at most a few per day, so there is always something small to tap. Decorations the player placed can be moved or sold, not cleared.
2. **Land plots (main expansion).** Small plots of **2 × 2 or 3 × 3 tiles** are placed along any edge of the island; the player chooses where, so every island grows into its own shape. An active free player gets about **6–10 plots per era**, so the island grows a little almost every session.
3. **Seamless growth.** When a plot is added, the island re-grows around it as one piece: grass, cliffs, roots, rune circuits and the waterfall blend in. The island always looks like one natural floating isle, never patched together.
4. **Great Hall growth.** Every Great Hall upgrade pushes the island's edge out a little and clears some mist, so progress is visible even without placing plots.
5. **Special islets on bridges.** Bonus islets don't fuse with the main island; they float beside it, linked by rope bridges or glowing rune bridges, giving every kingdom a skyline:

| Islet | Bonus | First available |
|---|---|---|
| 🌲 Forest islet | Timber deposit (double output for a sawmill on it) | Era 1 |
| ⛰️ Quarry islet | Stone or iron deposit | Era 2 |
| 💧 Lake islet | Fishing hut, extra Happiness, a second waterfall | Era 3 |
| 🌾 Meadow islet | Fertile soil: +50% farm output | Era 4 |
| ✨ Crystal islet | Rune-crystal deposit | Age III |
| 🐉 Dragon islet | Room for the Dragon Roost Wonder | Age IV |

6. **Floating districts (Age IV+).** Players raise districts *above* the main island, linked by stairways and sky-ship docks: a second level so the island also grows upward.

### Where plots come from

| Source | Share | Notes |
|---|---|---|
| Research & Great Hall levels | ~45% | Every era unlocks new plots |
| Runecoin & Starsteel | ~25% | Price rises with every purchase |
| Expeditions | ~15% | Plots and special islets found in the Mists |
| Events & Star Pass | ~10% | Often special islets |
| Stargems | extra | Optional, on top of the free ones (see below) |

### Extra plots with Stargems

Players who want a bigger island can buy extra plots. Each purchase costs **about €1.50 more** than the previous one (priced in Stargems at roughly 60 💎 per €):

| Purchase | Price | ≈ € |
|---|---|---|
| 1st extra plot | 90 💎 | €1.50 |
| 2nd | 180 💎 | €3 |
| 3rd | 270 💎 | €4.50 |
| 5th | 450 💎 | €7.50 |
| 10th | 900 💎 | €15 |
| nth | `90 × n` 💎 | ≈ €1.50 × n |

- Bought plots are identical to free ones; they just come earlier and on top.
- The counter is **per account**, so prices keep climbing gently; free players never run out of space because every era still gives free plots.
- If the pack prices change, these prices move with them (keep roughly €1.50 steps).
- The price is always shown in Stargems with a confirm step before buying (important for consumer rules in Germany/EU; have the shop checked before launch).

### Rough sizes

| Moment | Buildable tiles |
|---|---|
| Start | ~100 (10 × 10) |
| End of Age I (~7 weeks) | ~250 |
| End of Age II | ~450 |
| Era 25 | ~1,000+, plus floating districts |

### Rules

- Plots must touch the existing island along at least 2 tiles; the cliff and ground are regenerated so the island stays one smooth shape.
- A placed plot can't be removed, but buildings can be moved freely (rearranging is free and instant).
- Special islets attach by bridge to any edge and can be repositioned.
- Each era also raises the **building limits** for some types (e.g., max Wonders, max decorations) so new space always has a use.

---

## 8. Progression: the 25 eras

25 eras across **5 ages**. Each era adds new buildings, 3 new goods, a research section, an expedition region, new music and a new look for the clan isle. Early eras are a cosy Viking village with only a little rune glow; every age adds more rune-tech, until the clan sails sky ships between the stars.

### How you reach the next era: Great Hall + research

The **Great Hall** is the centre of progression, like the Town Hall in Clash of Clans. It has **3 levels per era** (75 in total).

| Era | Great Hall levels in this era |
|---|---|
| 1 – Clan Hearth | 1 → 3 |
| 2 – Turf Village | 4 → 6 |
| 3 – Longhouse Age | 7 → 9 |
| … | … |
| 25 – Beyond the Stars | 73 → 75 |

**Rules**
- **Two requirements to move on:** the Great Hall must be **maxed for the current era** *and* the era's **research section** must be finished. Only then does the "Enter next era" upgrade appear on the Great Hall. When it finishes, the Great Hall changes its look, the scenery shifts and the new era's buildings and goods unlock.
- **The Great Hall caps everything else:** within an era, Great Hall step 1 allows other buildings up to level 2, step 2 up to level 4, step 3 up to level 5. So the Great Hall is always the next big goal.
- **Each Great Hall level also unlocks** more copies of buildings (e.g., one more Turf Hut), an extra building slot or decoration, and from certain levels an extra builder.
- **Timers** for Great Hall upgrades grow by era (see the upgrade table in section 5): minutes to 6 h in Age I, up to 3 days (the maximum) in Age V.

 *(the hook: fast)*

| # | Era | Goods | Target time (active free player) |
|---|---|---|---|
| 1 | Clan Hearth | Flour, Timber, Stone | ~1 day |
| 2 | Turf Village | Bread, Wool, Clay | ~3 days |
| 3 | Longhouse Age | Tools, Cloth, Mead | ~1 week |
| 4 | Rune Market | Spices, Amber, Leather | ~2 weeks |
| 5 | Shieldwall | Iron, Rope, Rune Lanterns | ~3 weeks |

### Age II — The Age of Jarls

| # | Era | Example goods | Target time |
|---|---|---|---|
| 6 | Age of Jarls | Marble, Starsteel Plate, Banners | ~4 weeks |
| 7 | Forge Guilds | Glass, Dyes, Rune Ledgers | ~5 weeks |
| 8 | Skyship Age | Sailcloth, Tar, Sky Charts | ~6 weeks |
| 9 | Age of Seers | Ink, Vellum, Lenses | ~6 weeks |
| 10 | High Kingdom | Silk, Silverware, Crowns | ~7 weeks |

### Age III — The Rune Awakening

| # | Era | Example goods | Target time |
|---|---|---|---|
| 11 | Aether Alchemy | Elixirs, Salts, Brass | ~10 weeks |
| 12 | Clockwork Runes | Gears, Springs, Automatons | ~10 weeks |
| 13 | Storm Age | Storm Glass, Thunder Coils, Mana Ink | ~11 weeks |
| 14 | Age of Wonders | Gilded Statues, Mosaics, Relics | ~11 weeks |
| 15 | Golden Mead Age | Gold Leaf, Perfume, Golden Mead | ~12 weeks |

### Age IV — The Sky Realms

| # | Era | Example goods | Target time |
|---|---|---|---|
| 16 | Cloud Raiders | Cloud Silk, Sky Hulls, Wind Crystals | ~13 weeks |
| 17 | Starsteel Citadels | Skystone, Floatwood, Sun Mirrors | ~13 weeks |
| 18 | Thunder Lords | Lightning Glass, Thunder Cores, Storm Charts | ~14 weeks |
| 19 | Dragon Roost | Dragon Scales, Ember Eggs, Saddles | ~14 weeks |
| 20 | Crystal Age | Prisms, Star Quartz, Glow Moss | ~15 weeks |

### Age V — The Heavens

| # | Era | Example goods | Target time |
|---|---|---|---|
| 21 | Bifrost Gate | Star Metal, Comet Dust, Astrolabes | ~15 weeks |
| 22 | Celestial Fleet | Moonsilver, Void Sails, Nebula Ink | ~16 weeks |
| 23 | Moon Forge | Lunar Pearls, Silver Bells, Dream Glass | ~16 weeks |
| 24 | Astral Throne | Astral Thread, Crown Jewels of Night, Starlight | ~17 weeks |
| 25 | Beyond the Stars | Dawnstones, Cosmic Threads, Origin Shards | ~18 weeks |

**Total for an active free player: roughly 4.5 years** (Age I ≈ 7 weeks, Age II ≈ 7 months, Age III ≈ 1 year, Age IV ≈ 1.3 years, Age V ≈ 1.6 years). Paying players can be faster, but premium spending should never cut the total by more than about 40–50%.

### Pacing principles

- Eras 1–3 must be **fast and exciting** (first day = era 1 done) to hook new players.
- Each era should end with a **visible reward** (Great Hall upgrade, new music, story scene).
- Never make players wait with nothing to do: there are always side activities (expeditions, Wonders, events, decorating).

---

## 9. Research tree

- Each era has **15–25 research nodes** in a branching tree (like Civilization's tech tree).
- Each node costs **Knowledge** (put in gradually, so research can be spread over days) plus **Runecoin, Starsteel and/or era goods** to unlock once full.
- Research unlocks buildings, upgrades, island expansions, expedition regions, Wonders and story pieces.
- **Advancing to the next era** requires finishing the era's "keystone" research (not every node).
- Optional **side research** gives bonuses but isn't required, so players can choose their path.

Example era 1: *Thatching → Carpentry → Milling → Masonry → Cobblestones → Stargazing → Era Keystone: "Raise the Village Banner"*.

---

## 10. Expeditions into the Mists

The adventure layer, which plays the same role as Forge of Empires' campaign map, but with exploration instead of war.

### How it works

1. Build the **Sky Harbour** (unlocked in era 3) and construct **sky ships** (balloon-sailed boats early, grand airships later).
2. Open the **Mist Map**, a hex map of mist sectors that unlocks region by region with the eras.
3. Choose a sector, pick ships and send them on a timed voyage (15 min – 24 h).
4. Each voyage has a **difficulty** compared with the fleet's **Expedition Power** (ship level + harbour upgrades + bonuses).
5. Ships return with loot: Runecoin, Starsteel, goods, Stardust, Scrolls, blueprints, rare decorations and **story pieces**.

### Outcomes

| Fleet power vs. difficulty | Result |
|---|---|
| ≥ 150% | Great success: full loot + bonus roll |
| 100–149% | Success: full loot |
| 70–99% | Partial: 50% loot, ships return damaged (repair time) |
| < 70% | Failed: no loot, long repair |

### Special expedition content

- **Ruins:** multi-step voyages with small story choices (choose path A or B).
- **Storm Fronts:** weekly alliance expeditions where the whole alliance contributes ships for shared rewards.
- **Wandering Isles:** rare random islands on the map with big rewards, shareable to the alliance.

---

## 11. Playing together: social features

Helping each other is the heart of Starvane's retention. Every helping action rewards **both** sides a little, which creates reciprocity: someone helped you, so you help back, so you come back tomorrow.

### 10.1 Public kingdom links

- Every kingdom has a public page: `starvane.com/@playername`.
- It opens instantly in any browser, read-only, with **no login and no download**, in the viewer's language.
- A big **"Start your own kingdom"** button sits on the page.
- It shows the kingdom, the era, the Wonders and a **"Send a Boost"** button (which needs an account, so it's a reason to sign up).

### 10.2 Neighbours drifting by

- Friends' and allies' islands float visibly around the player's own island. Tap one to visit.
- Up to **80 friends**, plus your alliance, plus random "nearby" kingdoms of the same era.

### 10.3 Daily friendly actions

| Action | Limit | What it does | Helper gets |
|---|---|---|---|
| **Boost** | 1 per neighbour per day | Speeds up one production by 25% of its remaining time, or +Happiness for 24 h | A little Runecoin |
| **Gift** | 1 per friend per day | Sends a small free gift (Runecoin, Starsteel or a decoration piece) | Nothing, but the friend can gift back |
| **Mead Hall visit** | 1 per friend per day | Sit at a friend's Mead Hall table | A little Runecoin; the owner collects Mead Silver |

### 10.4 The Mead Hall

- A special building unlocked in era 2. Friends can sit at its tables once per day.
- Each seated friend gives the owner **Mead Silver**, spent on short boosts: +20% production for 4 h, extra expedition luck, faster research, cosmetic table decorations.
- The Mead Hall can be upgraded for more seats (5 → 30), so more friends = more Silver.

### 10.5 Alliances

- Up to **50 members**, unlocked in era 2. Alliance chat, a banner designer and an Alliance Hall building.
- **Requests & donations:** a member posts a request (e.g., "need 20 Bricks", max 1 open request per member, refresh every 8 h). Others donate from their storage. Donors earn **Alliance Points** and a little XP, so helping always pays.
- **Lend a Hand:** when a member builds or upgrades, allies can tap *Help*. Each help removes 1% of the time (at least 1 minute), up to 10 helps per construction.
- **Alliance levels:** donations, helps and events level the alliance up and unlock perks for every member:

| Alliance level | Perk |
|---|---|
| 2 | +1 help slot (11) |
| 3 | No market fee between members |
| 5 | +5% Runecoin production |
| 7 | Alliance Wonder unlocked |
| 10 | +5% Starsteel production, golden alliance banner |

- **Alliance Wonder:** one giant shared building that all members build together for a big shared bonus.
- **Storm Front (weekly):** a cooperative PvE challenge in the Mists where all members send ships. Milestone rewards go to everyone who took part. No fighting between players.
- **Alliance shop:** Alliance Points buy decorations, Scrolls and islet blueprints.

### 10.6 Kingdom Postcards

- One tap creates a beautiful image of the kingdom with the player's name, era and the Starvane logo.
- Formats for TikTok/Instagram (9:16), WhatsApp and X (1:1 / 16:9). Each postcard carries the player's invite link or QR code.

### 10.7 Inviting friends

- **Invite reward:** both players get **20 💎** when the friend reaches **era 3** (a milestone, not just signing up, to prevent fake accounts).
- **Twin Isles:** an invited friend's island docks right next to the inviter's island with a **rope bridge**, visible to everyone who visits. Unique and very shareable.
- **Mentor system:** the inviter becomes the friend's mentor. When the friend reaches eras 3, 5 and 10, **both** get rewards (Stargems, an exclusive banner, a rare decoration). Mentors see their mentees' progress and can send them a free "Mentor's Gift" once a day.
- **Invite ladder:** 3 / 10 / 25 successful invites unlock exclusive cosmetics (a statue, a golden bridge, a unique banner).

### 10.8 Leaderboards

- Kingdom Score (from buildings, eras, Wonders, island size).
- Per era, per alliance, weekly event rankings, "most helpful" weekly board (helps + donations).

### 10.9 Protection against abuse

- Helping and boosting rewards are small and capped per day, so fake accounts aren't worth it.
- Market, donations and invite rewards only unlock after era 2 **and** 3 days of play.
- Daily trade limit; every trade is checked on the server.
- Same-device / same-IP accounts can't trade with each other or count as invites.

---

## 12. Market & trading

### Why players need it

Each island gets **random resource deposits** per era (e.g., Stone but no Clay). Goods with a matching deposit are produced twice as fast. Players therefore have surplus of some goods and a shortage of others, which is a natural reason to trade.

### How it works

1. Open the **Market** (building unlocked in era 2).
2. Post an offer: "I give 40 Flour, I want 40 Timber". Up to 6 open offers (more with upgrades).
3. Anyone can accept an offer. **Alliance and friends' offers are shown first** and trade without a fee.
4. Goods arrive by a little **merchant sky ship** docking at the island (instant in game terms, animated for fun).

### Fair-trade rules

| Rule | Value |
|---|---|
| Same-era goods | Trade between 1:2 and 2:1 |
| Older-era goods | At least 2:1 (older goods are worth less) |
| Market fee (public trades) | 10% of the offered goods, removed by alliance perks |
| Daily limit | 20 trades per day |
| Never tradeable | Stargems, Runecoin, Starsteel, Knowledge, Stardust, cosmetics |

Only era goods can be traded, so the market can't be used to sell premium currency or shortcuts for real money.

### Merchant Kesh (fallback)

If no player offer fits, Old Kesh trades at a poor fixed rate (3:1) so nobody is ever completely stuck.

---

## 13. Events, quests & retention

### Daily & weekly

- **Daily quests** from Pip (3 per day), e.g. "Collect from 5 Turf Huts", "Boost 3 neighbours".
- **Weekly Challenge:** a longer chain of 10 quests with a chest at the end.
- **Login calendar:** 7-day streak (day 7 = 20 💎), plus a monthly calendar with a cosmetic at the end. Missing a day doesn't reset the monthly calendar.
- **Achievements:** hundreds of long-term goals (build 100 turf huts, visit 500 neighbours, clear 50 obstacles…).

### Seasonal events (every 4–6 weeks)

| Event | Season | Theme |
|---|---|---|
| Spring Bloom Festival | Spring | Flower decorations, a blossom-tree islet |
| Midsummer Fair | Summer | Market bonus week, fair games, a carousel |
| Harvest Festival | Autumn | Farm boosts, pumpkin decorations |
| Lantern Night | Late autumn | Night-only event with floating lanterns |
| Winter Lights | Winter | Snow skin for the island, an ice-skating pond |
| Starfall | Any | Shooting stars to catch for Stardust (also endgame) |

Events have their own currency, a reward track and a special building or islet. Rewards stay forever.

### Notifications (opt-in)

- Web push notifications (and later app notifications) for: production ready, expedition returned, friend asked for help, alliance Storm Front starting.
- Players choose which ones they want; default is minimal.

### Comeback rewards

- Players who return after 7+ days get a "Welcome back" chest and a free 24 h production boost, and their friends are told they're back.

---

## 14. Monetization: Stargems

### Packs

| Pack | Price | Stargems | Bonus |
|---|---|---|---|
| Handful | €1.99 | 100 💎 | — |
| Pouch | €4.99 | 275 💎 | +10% |
| Chest | €9.99 | 600 💎 | +20% |
| Vault | €19.99 | 1,300 💎 | +30% |
| Hoard | €49.99 | 3,500 💎 | +40% |
| Royal Treasury | €99.99 | 7,500 💎 | +50% |
| **Starter Pack** (once only) | €4.99 | 500 💎 + exclusive "Royal Garden" decoration | Best value |

Prices include VAT. Payment is handled through **Stripe Checkout**.

### Star Pass (season pass)

- 6-week seasons with a free track and a premium track (**€7.99**).
- Progress comes from normal play (quests, collecting, Boosts, expeditions).
- Premium rewards are mostly **cosmetics + convenience**, plus some Stargems back.

### What Stargems buy

| Use | Price |
|---|---|
| **Speed up** any timer | `ceil(2 × hours_remaining^0.8)` 💎 (see table) |
| **Extra builder** (2 free → max 5) | 250 / 500 / 1,000 💎 |
| **Vault parts** for storage upgrades | Bolt 8 💎 · Hinge 12 💎 · Aether Lock 20 💎 |
| **Fill missing resources** (when slightly short) | Dynamic, based on era value |
| **Extra land plot** | 90 💎 × n (the nth bought plot; ≈ €1.50 more each time), on top of free plots |
| **Cosmetics:** building skins, banner designs, island themes, ship skins | 100–1,500 💎 |
| **Extra expedition slot** | 400 💎 |
| **Refill Knowledge bar** | 30 💎 (max 2× per day) |
| **Bigger Knowledge bar** (+1 each, max 5) | 40 / 80 / 120 / 160 / 200 💎 |

#### Speed-up cost table

| Time remaining | Cost |
|---|---|
| 1 minute | 1 💎 |
| 10 minutes | 1 💎 |
| 1 hour | 2 💎 |
| 4 hours | 7 💎 |
| 8 hours | 11 💎 |
| 1 day | 26 💎 |
| 3 days | 62 💎 |
| 1 week | 121 💎 |

### Free Stargems (kept rare on purpose)

Stargems are **scarce**. Free players get a steady trickle, enough to feel valuable and to save up for something special, never enough to skip the game.

| Source | Amount |
|---|---|
| Achievements (big milestones only) | 1–10 💎 each |
| Treasure chest washing up on the shore | 1 💎, at most once per day |
| Daily quests | Mostly Runecoin, Starsteel and XP; at most 1 💎 per day from quests |
| Login streak (day 7) | 5 💎 |
| Jarl's Orders | Rare: about 1 in 10 orders gives 1 💎 |
| Alliance gifts | 1 💎 occasionally |
| Events and Star Pass free track | 10–30 💎 per event |
| Invites (per friend reaching era 3) | 20 💎 |

**Target: an active free player earns about 2–5 💎 per day (~100 per month).** A Finish-now on a 1-day upgrade costs 26 💎, so gems feel precious and players think before spending them. Regular play rewards (Runecoin, Starsteel, goods, XP) stay generous, so the game never feels stingy.

### Fairness rules

1. **Everything that gives power must also be earnable for free**, just slower.
2. **No paid random loot boxes.** Players always know exactly what they buy.
3. Cosmetics can be exclusive to paying; power can't.
4. Clear prices in euros, no confusing currency conversions in the shop.
5. Optional monthly spending limit setting; parental info for minors.

### Purchase flow (technical)

1. Player picks a pack → the Worker creates a **Stripe Checkout Session** with `player_id` in the metadata.
2. Player pays on Stripe's page.
3. Stripe calls our **webhook**. The Worker verifies the signature and checks the `stripe_session_id` against the `purchases` table, so a payment can never be credited twice.
4. Stargems are added **only** through this verified webhook, never from the browser.
5. Use Stripe **test mode** during development.

---

## 15. Endgame: Ascension & Beyond the Stars

### Ascension (prestige)

- Unlocked after completing era 25 and building the **Starvane Spire** Wonder.
- The player sends their kingdom to the stars and **restarts from era 1**, keeping:
  - **Ascension Stars**, which give permanent production, research speed and expedition bonuses
  - all cosmetics, achievements and the Stargem balance
  - an "Ascended" title and island frame
- Each Ascension is faster than the last (bonuses stack).

### Beyond the Stars (endless layer)

- For players who don't want to restart: an **infinite research layer** after era 25.
- Endless levels with growing costs (`cost × 1.08` per level) and small permanent bonuses.
- Wonders keep levelling forever.
- Seasonal **Starfall events** give fresh goals.

---

## 16. Art & audio direction

### Visual style: "Rune-tech Vikings" (Clash of Clans × Civilization, with a sci-fi glow)

A mix of three looks:
- From **Clash of Clans:** chunky, slightly exaggerated proportions, thick outlines, bold saturated colours, shiny highlights and clear silhouettes that read well on a phone.
- From **Civilization:** natural, believable materials and a rich world: slate stone, dark timber longhouses, turf and wooden-shingle roofs, cobblestone paths, fields, pine forests and layered cliffs.
- **Viking × sci-fi:** carved dragon-head gables, round shields, runestones and dragon-prowed longships, lit by **glowing cyan rune circuits**, floating **aether crystals**, riveted **starsteel** roofs and an aurora in the night sky. Sky ships sail between the isles.

The rule of thumb: **the Viking look is the base, the rune-tech is the light.** Early eras are mostly timber and turf with a few glowing runes; each age adds more starsteel, crystals and light.

### How buildings evolve through the ages

Every key building has a version per age (see `art/era-concepts.html`, built by `tools/era_concepts.py` and `tools/buildings_ages.py`):

| Age | Materials & look |
|---|---|
| I – Clan Hearth | Dark timber, turf and wooden-shingle roofs, a few rune lights |
| II – Age of Jarls | Stone ground floors with timber upper floors, slate roofs, annexes, turrets, banners, tall chimneys |
| III – Rune Awakening | Starsteel walls and roofs with glowing rune bands, storm coils, rune reactors, turbine mills |
| IV – Sky Realms | **Futuristic:** glass curtain walls in steel frames, needle towers with holo rings, domed side pods, homes hovering on anti-gravity pads, armoured vaults |
| V – The Heavens | **Star-tech:** moon-silver and gold, glass domes, a palace under an energy shield with a light beam into the sky, dome homes, a star-core forge, floating energy collectors |

The look gets steadily more futuristic each age, but the Viking soul stays: gable horns become swept metal fins, round shields stay on the walls, and runes light everything.

Old buildings keep their age's look until they are upgraded into the new era's version, so an island shows its history.

### Art pipeline (decided)

All art is **code-generated vector art (SVG)** built from a shared toolkit in `tools/iso.py`:

- **Materials:** slate stone courses, dark timber planks, turf roofs with grass tufts, wooden shingles, riveted starsteel panels with rune seams.
- **Shapes:** textured boxes, gable roofs with carved dragon horns, round towers with rune bands, cone roofs, round shields, rune strips and glyphs, aether crystals with orbit rings, sky ships, banners, the golden Starvane.
- **Nature:** pines, oaks, bushes, rocks, wheat, grass tufts, flowers, layered cliffs with glowing rune circuits, waterfalls, aether crystals, runestones.

Buildings are assembled in `tools/buildings.py`; `tools/build_art.py` exports one SVG per building plus an animated preview scene.

Why this approach:
- **One consistent style** across hundreds of buildings (same palette, outlines and lighting).
- **Tiny files** that stay sharp on any screen (phones, 4K monitors, postcards).
- **Easy to change:** recolouring a whole era or adding an upgrade level is a code change, not a redraw.
- **Animatable:** runes pulse, windows glow at night, crystals hover, sky ships drift, the aurora waves, flags wave, mill sails turn, blue rune fires flicker, the waterfall flows.
- Works directly in PixiJS (SVGs are rasterised to textures at load time).

### Style rules

| Rule | Value |
|---|---|
| Projection | 2:1 isometric, 1 tile = 64 × 32 px |
| Outline | Deep ink `#1E1A26`, ~2 px (thicker than typical, CoC-style) |
| Lighting | Light from the top-left: top faces lightest, left walls mid, right walls darkest, soft shadow at the base |
| Roofs | Turf `#6FB548`, wooden shingle `#6B4A35`, starsteel `#7E8C9E` with rune seams, purple `#4B3F8F` for seer buildings |
| Walls | Slate stone `#8C97A6`, dark timber `#5B3A26`, wood `#8A5A3A`, starsteel `#7E8C9E` |
| Accents | **Rune cyan `#4FF3FF`** (circuits, crystals, glows), aether violet `#9D7BFF`, gold `#FFC93C` (the Starvane), bronze `#D99A3D` trims, shield blue `#2F63D6` and red `#D8342F` |
| World | Grass `#6EC255`, slate-blue cliffs `#8E8C9A` with rune circuits, waterfall `#58C6F2`, deep blue sky with aurora |
| Windows | Warm hearth yellow `#FFD36B` in homes, cold rune cyan in rune-tech buildings, both glowing at night |
| Shapes | Chunky and rounded; every building has one clear "hero" detail (tower, sails, chimney, banner) |

### UI style

Premium mobile-game UI in the spirit of Clash of Clans: everything is chunky, glossy and touchable, with clear feedback for every tap.

| Element | Design |
|---|---|
| Fonts | **Lilita One** (bold rounded, with a dark outline) for UI; **Cinzel** (carved serif) for the logo — both free (SIL OFL), in `tools/fonts/` |
| Loading screen | Deep night-blue backdrop with a drifting aurora, golden STARVANE logo with a cyan rune glow and the turning Starvane star, subtitle, a starsteel loading bar filling with glowing rune-cyan stripes, rotating funny tips ("Charging the rune circuits…"). When loading finishes, the camera glides down into the clan isle automatically — no button press |
| Player badge (top-left) | Round Viking shield (bronze rim, steel-blue centre, cyan rune ring) with the level, player title ("Jarl"), XP bar |
| Resources (top-right) | Dark starsteel bars with a cyan rune edge, large illustrated icons (Runecoin, Starsteel ingots, Stargem), fill bar showing storage, green "+" on Stargems |
| Side buttons | Round steel discs with bronze rims and a cyan inner glow, with labels: Quests, Events (with countdown), Gifts on the left; Storage, Settings, Alliance, Market on the right |
| Bottom dock | Dark starsteel panel with bronze trim and a soft rune glow; the **Build** button is a large golden hero button with a pulsing ring |
| Notification badges | Red counters that pulse (e.g., 3 quests ready, 5 neighbours to boost) |
| Panels | Frost-steel cards with a dark rune-lit title plate, red close button, green/blue/golden action buttons |
| Guide | Pip the raven (tiny horned helmet, rune-blue eyes) with speech bubbles for tips |
| Feedback | Collect bubbles above buildings; tapping one pops it, shows "+120" and sends coins flying into the resource bar; toasts for level-ups and upgrades; a countdown chip over buildings being upgraded |
| Camera | Drag to pan, mouse wheel or pinch to zoom, tap buildings for info |

All icons are vector symbols in one sprite (`tools/ui.py`), so they stay crisp and consistent everywhere.

### Assets so far (era 1)

Great Hall, Turf Hut (thatch and tiled versions), Rune Forge, Windmill, Wheat Field, Clan Vault, Seer's Spire, Bonfire, Village Well, Watchtower, Cobblestone Road, oak, pine, bush, rock, the floating island with cliffs and waterfall, clouds, sky (day and night) and a neighbour island. See `art/preview.html`, which is also a small playable demo of the UI (collect, building info, upgrades, quests, shop, settings).

### Later

- Characters (Lady Mor, Pip, Sage Venn, Old Kesh) and the logo may later get a hand-drawn polish by an illustrator, using the same palette.
- Each age gets its own material set: Age I wood and thatch → Age II stone castles and banners → Age III marble, brass and magic → Age IV floating citadels and airships → Age V starlight, silver and crystal.

### Audio

- Warm, folk-fantasy music (lute, flute, light strings) that grows grander with each age.
- Satisfying feedback sounds: Runecoin "clink", build "thunk", Boost "whoosh", level-up fanfare.
- Optional and muteable, with music and sound effects controlled separately.

---

## 17. Technical architecture & languages


### Accounts & sign-in

- **First start:** after the loading screen, players sign in with **Google, Facebook or Apple** (Apple sign-in is required on iOS if other social logins are offered), or **play as guest**. A **"Keep me signed in"** box is ticked by default, so players sign in once per device and go straight into the game afterwards.
- **Guests** are saved on their device only and can link Google/Facebook/Apple later without losing progress (a reminder appears after era 2 and before any purchase).
- **Kingdom name:** right after the first sign-in, players name their kingdom (3–20 letters or numbers; spaces, ' and - allowed), with a 🎲 button for random Viking names (e.g. Frostheim, Stormvik). The name is shown in the HUD, on the public island link, to neighbours and in alliances.
  - Names go through a word filter and can be reported; the first rename is free, later renames cost Stargems.
  - Names don't have to be unique (the public link uses a unique handle such as `starvane.com/@frostheim-4821`).
- **Implementation:** OAuth 2.0 / OpenID Connect via the providers' official SDKs and official sign-in buttons (their brand rules apply), handled by the Worker; sessions as secure, HttpOnly cookies. We store only what we need (provider ID, email, display name) — list this in the privacy policy (GDPR).
- **Log out** is in Settings.

### Stack

| Part | Technology |
|---|---|
| Code hosting & CI | **GitHub** + GitHub Actions |
| Game client | **TypeScript** + **Vite** + **PixiJS** (isometric rendering) |
| Hosting (client) | **Cloudflare Pages** |
| Game server / API | **Cloudflare Workers** with **Hono** |
| Database | **Cloudflare D1** (SQLite) |
| Real-time & shared state | **Durable Objects** (alliance chat, Storm Fronts, live neighbour updates) |
| Images (postcards, avatars) | **Cloudflare R2** |
| Payments | **Stripe Checkout** + webhooks |
| Auth | Email magic link and/or "Sign in with Google"; secure HTTP-only session cookies |

### Repository layout (monorepo)

```
starvane/
├── apps/
│   ├── web/              # Game client (Vite + PixiJS) → Cloudflare Pages
│   └── api/              # Worker API (Hono) → Cloudflare Workers
├── packages/
│   └── shared/           # Game data (eras, buildings, research as JSON),
│                         # formulas, TypeScript types used by client AND server
├── db/
│   └── migrations/       # D1 SQL migrations
├── art/                  # Generated SVG art + preview.html
├── tools/                # Art generator (iso.py, buildings.py, build_art.py) + fonts
├── locales/              # en.json, de.json, es.json
├── docs/
│   └── GAME_DESIGN.md    # This document
└── .github/workflows/    # Deploy on push to main
```

### Core principles

1. **Server-authoritative.** The browser only *asks*; the server decides. All costs, timers and rewards are checked on the server.
2. **Shared game data.** Building stats, costs and formulas live once in `packages/shared` and are used by both client and server.
3. **Timestamp-based production** (no background ticking).
4. **Idempotent payments** (see section 14).
5. **Rate limiting** on all write endpoints.

### Languages & localisation

The game launches in **English, German and Spanish**.

| | |
|---|---|
| Translation files | `locales/en.json`, `locales/de.json`, `locales/es.json` (same keys in every file) |
| Language choice | Detected from the browser on first visit, can be changed anytime in Settings, saved to the account |
| Plurals | ICU message format, e.g. `{count, plural, one {# day} other {# days}}` |
| Numbers & dates | `Intl.NumberFormat` / `Intl.DateTimeFormat` (12,480 in English, 12.480 in German and Spanish) |
| Prices | Always shown in **EUR** from Stripe, formatted per language |
| Text length | German is often ~30% longer than English, so UI buttons must allow longer labels |
| Public pages | Kingdom links and postcards use the *viewer's* language |
| Store/search titles | EN *Starvane: Sky Kingdom Builder* · DE *Starvane: Himmelskönigreich-Aufbauspiel* · ES *Starvane: Constructor de reinos celestes* |
| Premium currency | EN Stargems · DE Sternjuwelen · ES Gemas Estelares |

Spanish uses neutral wording (*tú*, no regional slang) so it works for Spain and Latin America. All new text must be added to all three files before release; a small script should check that no key is missing.

### Main database tables (first version)

| Table | Key columns |
|---|---|
| `players` | id, name, email, language, created_at, era, stargems, knowledge, knowledge_updated_at |
| `sessions` | id, player_id, expires_at |
| `resources` | player_id, resource_key, amount |
| `buildings` | id, player_id, type, x, y, level, state, production_option, started_at |
| `research` | player_id, node_key, knowledge_spent, completed_at |
| `expeditions` | id, player_id, sector, ships, started_at, duration, outcome |
| `neighbours` | player_id, friend_id, last_boost_at |
| `alliances` / `alliance_members` | id, name, banner / alliance_id, player_id, role |
| `purchases` | stripe_session_id (unique), player_id, pack, stargems, created_at |
| `plots` | id, player_id, x, y, w, h, source (free/bought), placed_at |
| `islets` | id, player_id, type, bridge_edge, bridge_pos, placed_at |
| `obstacles` | id, player_id, type, x, y, cleared_at |
| `market_offers` | id, player_id, give_good, give_amount, want_good, want_amount, created_at, accepted_by |
| `alliance_requests` | id, alliance_id, player_id, good, amount, filled, expires_at |
| `helps` | construction_id, helper_id, created_at |
| `gifts` / `tavern_visits` | from_id, to_id, day |
| `mentorships` | mentor_id, mentee_id, milestones_reached |

---

## 18. MVP scope & roadmap

### Milestone 1 — Playable prototype (core loop)

- [ ] Account + login
- [ ] Isometric island grid: place, move, delete buildings
- [ ] Runecoin, Starsteel, villagers, Happiness
- [ ] Homes, workshops, decorations, roads
- [ ] Timestamp-based production + collecting
- [ ] Era 1 and era 2 with a small research tree
- [ ] Everything saved on the server
- [x] Art style + era 1 buildings (SVG)
- [x] Translation files (EN / DE / ES)
- [ ] Language switch in settings

### Milestone 2 — First real players

- [ ] Eras 1–5 (Age I) with goods buildings
- [ ] Public kingdom links (`/@name`)
- [ ] Neighbours + daily Boosts + Gifts
- [ ] Obstacles to clear + first land plots (seamless island regrowth)
- [ ] Kingdom Postcards
- [ ] Tutorial with Lady Mor and Pip

### Milestone 3 — Monetization & retention

- [ ] Stargem shop with Stripe (test mode first)
- [ ] Speed-ups, extra builders, cosmetics
- [ ] Daily quests, login rewards, achievements
- [ ] Invite system + Mentor rewards + Twin Isles
- [ ] Mead Hall
- [ ] Legal pages (Impressum, terms, privacy policy)

### Milestone 4 — Depth

- [ ] Expeditions + Mist Map
- [ ] Alliances + chat, requests/donations, Lend a Hand, alliance levels
- [ ] Market & trading
- [ ] Wonders
- [ ] Age II (eras 6–10)
- [ ] First seasonal event + Star Pass
- [ ] Web push notifications (opt-in)

### After that

- Ages III–V released over time (content updates keep pace ahead of the fastest players).
- Ascension and Beyond the Stars.
- Floating districts (Age IV).
- PWA / mobile app wrappers.
- More languages later (e.g., French, Portuguese, Italian) based on player numbers.

---

## 19. Open questions

- ~~**Art:** which approach?~~ → **Decided:** code-generated SVG art, Clash of Clans × Civilization mix (section 16).
- ~~**Theme?**~~ → **Decided:** rune-tech Vikings on floating islands — Norse look, glowing rune-tech, star-bound later eras (sections 2 and 16).
- ~~**Languages at launch?**~~ → **Decided:** English, German and Spanish (section 17).
- **Translation review:** have native speakers check the German and Spanish texts before launch.
- **Floating islands:** keep the sky-island setting (current plan, unique hook) or put the kingdom on solid ground like Clash of Clans?
- **PvP:** keep the game fully peaceful, or add optional friendly competition later (e.g., expedition races, alliance tournaments)?
- **Mobile apps:** web/PWA only at first, or App Store / Play Store later? (Store versions would need Apple/Google in-app purchase rules.)
- **Name protection:** trademark check for "Starvane", plus domain and social handles (@starvane).
- **Balancing:** all numbers here are first guesses and need a spreadsheet model + playtesting.

---

*This is a living document. Update it as the game evolves.*
