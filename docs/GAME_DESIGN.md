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

### Age III — The Starsteel Age

| # | Era | Example goods | Target time |
|---|---|---|---|
| 11 | Aether Alchemy | Elixirs, Salts, Brass | ~10 weeks |
| 12 | Clockwork Runes | Gears, Springs, Automatons | ~10 weeks |
| 13 | Storm Age | Storm Glass, Thunder Coils, Mana Ink | ~11 weeks |
| 14 | Age of Wonders | Gilded Statues, Mosaics, Relics | ~11 weeks |
| 15 | Golden Mead Age | Gold Leaf, Perfume, Golden Mead | ~12 weeks |

### Age IV — The Dragon Age

| # | Era | Example goods | Target time |
|---|---|---|---|
| 16 | Cloud Raiders | Cloud Silk, Sky Hulls, Wind Crystals | ~13 weeks |
| 17 | Obsidian Citadels | Skystone, Floatwood, Sun Mirrors | ~13 weeks |
| 18 | Wyvern Riders | Lightning Glass, Thunder Cores, Storm Charts | ~14 weeks |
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

## Vault tools, daily requests and era limits (v0.10)
- **Each era has its own look** (like Clash of Clans Town Hall levels): every building gets an era-specific variant on top of its age design. Planned for the art pass (step 3).
- **Building upgrades are capped per era** by the Great Hall level (3 Great Hall levels per era).
- **Land is capped per era:** 8 plots per era (era 1: 8, era 2: 16, …). Free plots come with each era; extra plots cost Runecoin or Stargems.
- **Storage grows ONLY with vault tools** (Starsteel Bolt, Rune Hinge, Aether Lock). No Runecoin price. Tool cost rises ~30% per storage level: level 1 needs 3/2/1, level 10 needs 32/22/11, level 20 needs 439/293/147.
- **Rune Vault:** the tools' own magic storage. Tools never use Clan Storage space. Max 1,000 of each.
- **Bonus room on top:** +10 storage space per Great Hall level, +20 for every new era. Runecoin/Starsteel limits get +5% per Great Hall level.
- **Where tools come from (all rare):**
  - Daily requests: 4 medium tasks a day (collect, bake, deliver, clear, sell, upgrade). Finishing ALL of them gives 1 tool.
  - Rare Jarl's Orders (bigger orders) give 1 tool.
  - Harder quests give a tool.
  - Clearing trees and stones: 4% chance.
  - Trading Stall: sell tools to neighbours (Hay Day style) and sometimes buy them from the Sky Herald (about 1 offer in 8).
  - Shop: buy with Stargems (bolt 8, hinge 12, aether lock 20).
  - Drop weights: bolt 50%, hinge 35%, aether lock 15%.

## Research and eras (v0.11)
- **Forge of Empires–style research:** put Knowledge into a topic bit by bit. When it's full, pay Runecoin + Starsteel to finish it. Every topic unlocks something real.
- **Topics per era:** 8 main topics (all needed for the next era) plus 2 bonus side topics.
- **Era 1 tree:**
  - Plasma Millstones: mills twice as fast
  - Nova Beekeeping: Nova Apiary, which makes Nova Honey
  - Volt Shepherding: Volt Sheep Pen, which makes Static Wool
  - Honey Baking: Nova Honey Cake and Nova Loaf
  - Glowthread Spinning: Glowthread Loom
  - Rune Oven: 2nd oven slot, 25% faster baking
  - Clan Feast: Jarl's Star Feast (600)
  - Star Charts: opens the next era
  - Bonus: Lucky Axes (double tool chance when clearing)
  - Bonus: Market Criers (+1 stall slot)
- **Light sci-fi names:**
  - Starflour, Glowroots, Ion Apples, Rune Bread, Glowroot Pie, Ion Apple Pie
  - Nova Honey, Nova Honey Cake, Nova Loaf
  - Static Wool, Glowthread
  - Jarl's Star Feast
- **Value ladder:** Starflour 10 → Rune Bread 30 → Nova Loaf 150 → Star Feast 600.
- **Crafting stations:** Bakery and Loom, each with slots. Jobs keep running while you're offline.
- **Mastery stars:** craft an item 25 / 100 / 500 times. Each star adds +10% to its value and gives a reward: 300 Runecoin, then a vault tool, then 5 Stargems.
- **Mystery crates:** 4% chance from crafting, 6% from orders. They arrive in Gifts.
- **Entering a new era** (Great Hall maxed + all main topics done):
  - Great Hall gets +3 levels
  - Buildings get +5 levels (max level = 5 × era)
  - +3 free land plots and +8 land slots
  - +20 storage space
  - Building limits grow by 1 every 3 eras
  - A new research tree

## Era 2 · Turf Village (v0.12)
- **New buildings:**
  - Glowcap Grove (makes Glowcaps)
  - Rootbrew Still (crafting: Rootbrew, Festival Chest)
  - Weaver's Hall (crafting: Aether Cloth, Rune Cloak)
- **New goods and values:**
  - Glowcaps 12
  - Glowcap Stew 85
  - Rootbrew 110
  - Aether Cloth 170
  - Rune Cloak 420
  - Skald's Festival Chest 2,400
- **Research:**
  - Main topics: Glowcap Cultivation → Glowcap Stew → Rootbrew Distilling → Pressure Coils, and Aether Weaving → Rune Tailoring. Both lines lead to Skald Festival → Sky Compass.
  - Bonus: Seer Lenses (+2 Knowledge storage)
  - Bonus: Turf Insulation (homes +10% Runecoin)
- **Era look:**
  - Every building gets a stone-and-turf plinth and a rune menhir.
  - Homes and the Great Hall get blue clan pennants.
  - A floating aether crystal hovers over the Great Hall.
  - Later eras add their own kits.

## Era 3 · Longhouse Age: metalwork (v0.13)
- **New buildings:**
  - Starore Drill (digs Starore)
  - Aether Smelter (crafting: Rune Ingot, Aether Lantern)
  - Runesmith (crafting: Rune Tools, Skyforged Blade, Jarl's Armory Crate)
- **New goods and values:**
  - Starore 14
  - Miner's Pie 160
  - Rune Ingot 120
  - Aether Lantern 300
  - Rune Tools 380
  - Skyforged Blade 1,100
  - Jarl's Armory Crate 5,200
- **Research:**
  - Main topics: Deep Drilling → Aether Smelting → Runesmithing → Star Anvil, and Miner's Rations → Lanterncraft. Both lines lead to Skyforging → Market Charters.
  - Bonus: Rich Veins (+50% ore)
  - Bonus: Silver Tongue (orders +10% Runecoin)
- **Era look:**
  - Dark slate plinth with a copper band and a rune line.
  - Iron lampposts with rune lanterns.
  - Teal pennants.
  - Copper shards orbit the Great Hall crystal.

## Era 4 · Rune Market: dairy and preserving (v0.14)
- **New buildings:**
  - Skyox Pasture (gives Volt Milk)
  - Rune Creamery (crafting: Rune Butter, Star Cheese)
  - Rune Smokehouse (crafting: Ion Apple Preserve, Smoked Star Cheese, Grand Market Hamper)
- **New goods and values:**
  - Volt Milk 16
  - Rune Butter 110
  - Star Cheese 200
  - Ion Apple Preserve 260
  - Starcream Cake 300
  - Smoked Star Cheese 480
  - Grand Market Hamper 8,800
- **Research:**
  - Main topics: Skyox Herding → Rune Dairy → Smoke & Preserve → Cold Cellar, and Cream Baking → Smoked Delicacies. Both lines lead to Grand Market → Shield Oaths.
  - Bonus: Big Herds (+50% milk)
  - Bonus: Rune Market Fair (stall sales twice as fast)
- **Era look:**
  - Violet plinth with gold trim.
  - Violet crystal posts.
  - Purple-and-gold pennants.
  - A golden rune halo around the Great Hall crystal.

## Era 5 · Shieldwall: timber, shields and skyships (v0.15). Age I complete.
- **New buildings:**
  - Skywood Lumberyard (cuts Skytimber)
  - Shieldwright (crafting: Rune Planks, Rune Shield)
  - Skyship Dock (crafting: Skyship Rigging, Longship Export Cargo)
- **New goods and values:**
  - Skytimber 18
  - Rune Planks 75
  - Shieldbread 380
  - Rune Shield 520
  - Skyship Rigging 700
  - Longship Export Cargo 22,000. Its order pays 36,000, a vault tool and 3 Stargems.
- **Research:**
  - Main topics: Skywood Felling → Shieldwrights → Rune Shields → Rune Keels, and Warrior Rations → Skyship Docks. Both lines lead to Longship Trade → Jarl's Crown.
  - Bonus: Rune Saws (+50% timber)
  - Bonus: Longhouse Feasts (+25% order XP)
- **Era look:**
  - Timber palisade plinth with a row of painted round shields.
  - Spear posts with rune shields.
  - Red-and-gold pennants.
  - Shields orbit the Great Hall crystal.
- **Age I value ladder:** Starflour 10 → … → Longship Export Cargo 22,000. Each era's luxury good uses goods from earlier eras.

## Age II · The Age of Jarls (eras 6–10) (v0.16)
- **Age-up event (era 5 → 6):** a full-screen cinematic ("A NEW AGE BEGINS · AGE II"), a white flash, and the whole village is rebuilt at once.
  - Rewards:
    - 60 Stargems
    - 80,000 Runecoin and 15,000 Starsteel
    - 6 bolts, 4 hinges and 3 aether locks
    - +1 builder forever
    - 8 extra free land plots
    - +5 Knowledge storage
    - +100 storage space
    - 3 Mystery Crates
    - 500 XP
- **Age II redesign:** Great Hall, homes, Jarl's Longhouse, Rune Forge, Aether Mill, Clan Vault, Seer's Spire and Bakery are redrawn in pale stone, blue slate and gold, with towers, turrets, an observatory dome and a stone tower mill.
- **Resource limits per era:** Runecoin ×1, 1.6, 2.4, 3.6, 5 | 9, 12, 16, 21, 28. Starsteel ×1, 1.5, 2.2, 3.2, 4.4 | 7, 9.5, 12.5, 16, 21. The resource bar turns red and shows FULL when it's full.
- **Era looks:**
  - 6, Jarls: marble, gold, set gems, braziers, a gold crown over the Hall.
  - 7, Forge Guilds: riveted iron, an ember line, steam vents, a turning gear ring.
  - 8, Skyship Age: a hover-glow plinth, balloon masts, streamers, a skyship circling the Hall.
  - 9, Seers: a midnight plinth with stars, floating seer orbs, a constellation over the Hall.
  - 10, High Kingdom: white and gold, statues with gold orbs, a double halo and crown.
- **Chains (each era's luxury good contains the previous era's luxury good):**
  - 6, Age of Jarls:
    - Aether Crystal Mine → Aether Shard
    - Jeweler's Hall: Rune Ring 900 → Jarl's Circlet 2,600 → **Jarl's Regalia 40,000** (needs Export Cargo)
    - Royal Meadhall: Starmead 420 → Royal Starmead 1,300
    - Bakery: Jarl's Honeyroast 1,100
  - 7, Forge Guilds:
    - Emberstone Pit → Emberstone
    - Guild Foundry: Starsteel Gear 700 → Aether Steam Core 2,200
    - Clockwright: Rune Clockwork 2,800 → **Guild Automaton 65,000** (needs Regalia)
    - Bakery: Guild Pasty 900
  - 8, Skyship Age:
    - Cloud Harvester → Cloud Silk
    - Sailmaker's Loft: Sky Sail 1,200 → Storm Canvas 2,600
    - Skyship Yard: Aether Engine 5,200 → **Rune Skyship 100,000** (needs Automaton)
    - Bakery: Skyfarer Rations 1,500
  - 9, Age of Seers:
    - Starbloom Garden → Starbloom
    - Alchemist's Tower: Seer's Elixir 1,100, Aether Ink 1,500
    - Scriptorium: Rune Scroll 2,800 → Star Atlas 9,000 → **Codex of the Stars 150,000** (needs Skyship)
  - 10, High Kingdom:
    - Skymarble Quarry → Skymarble
    - Royal Stonemason: Marble Block 600 → Jarl Statue 4,800
    - Court Workshop: Crown Jewels 9,000 → **Starsteel Throne 240,000** (needs Codex)
    - Bakery: Royal Banquet 4,200
- **Bonus topics:**
  - Royal Tithe (homes +15%)
  - Gem Luck (crates ×2)
  - Guild Bellows (all stations 10% faster)
  - Guild Dues (Starsteel +20%)
  - Skyship Couriers (orders +10%)
  - Cloud Scouts (daily requests give 2 tools)
  - Seer's Dreams (+3 Knowledge storage)
  - Seer's Insight (research −10% Knowledge)
  - High Treasury (Runecoin storage +25%)
  - Royal Builders (+1 builder)
- **Luxury orders** pay much more than the item and include a vault tool and Stargems: 5, 6, 8, 10 and 15 Stargems for eras 6–10.
- **Age III** isn't built yet. Era 10's last topic (Ascension Rite) can be researched, but the Great Hall says Age III is on its way.

## Age III · The Starsteel Age (eras 11–15) (v0.17)
- **Age-up (era 10 → 11):**
  - Rewards:
    - 120 Stargems
    - 400,000 Runecoin and 60,000 Starsteel
    - 12 bolts, 8 hinges and 6 aether locks
    - +1 builder forever
    - **Rune Courier Drone**
    - 10 extra free land plots
    - +8 Knowledge storage (13 in total from Ages)
    - +150 storage space (250 in total)
    - 5 Mystery Crates
  - The **Courier Drone** flies to ready Runecoin and Starsteel bubbles and collects them by itself (about every 24 s in the demo, every 12 s with Drone Swarm).
  - **Rune pylons** float around the island's edge, linked by energy beams.
- **Age III redesign:**
  - Starsteel plating with rivets and rune bands, teal rune-glass, steel roofs, copper storm coils, glass domes, hovering crystals.
  - Great Hall: a storm tower with a needle, a glass observatory dome and a glass upper floor.
  - Mill: a rune wind turbine.
  - Vault: a round gold vault door and hovering crates.
  - Seer's Needle: counter-rotating rings.
  - Bakery: a glass shop front and a copper steam oven.
  - Forge: a robotic arm.
- **Resource limits:** Runecoin ×45, 65, 95, 135, 190. Starsteel ×32, 45, 62, 85, 115.
- **Era looks:**
  - 11, Aether Alchemy: teal glass with a green aether line, bubbling tanks, an alchemy sigil.
  - 12, Clockwork Runes: brass with gear teeth, rune-golem sentinels, interlocking gears.
  - 13, Storm Age: storm-dark with lightning, mini tesla coils, a storm cloud over the Hall.
  - 14, Age of Wonders: prism glass, rainbow obelisks, an orrery.
  - 15, Golden Mead Age: a golden honeycomb base, golden hive lanterns, a radiant sun.
- **Chains:**
  - 11:
    - Aether Wellspring → Liquid Aether
    - Aether Refinery: Aether Cell 6k, Elixir of Vigor 3.8k
    - Transmuter: Rune Alloy 4.5k → **Philosopher's Engine 400k** (needs Starsteel Throne)
    - Bakery: Aether Tart
  - 12:
    - Quicksilver Spring
    - Runecircuit Lab: Rune Circuit 3.8k → Servo Core 12k
    - Golem Foundry: Drone Kit 9k → **Rune Golem 640k**
    - Bakery: Gearwheel Pie
  - 13:
    - Storm Catcher
    - Capacitor Hall: Thunder Cell 10k → Storm Lantern 14k
    - Thunder Forge: Stormsteel 9.5k → **Storm Engine 1M**
    - Bakery: Thunderbread
  - 14:
    - Prism Dunes
    - Rune Glassworks: Rune Glass 2.6k → Stained Rune Window 15k
    - Orrery Workshop: Star Lens 18k → **Grand Orrery 1.6M**
    - Bakery: Prism Candy
  - 15:
    - Golden Hives
    - Golden Meadery: Golden Mead 6k → Sunfire Mead 24k
    - Rune Mint: Gilded Relic 16k → **Feast of Ages 2.5M**
    - Bakery: Golden Honeycake
- **Bonus topics:**
  - Aether Flux (producers 20% faster)
  - Lucky Transmutation (10% double crafts)
  - Drone Swarm (drone twice as often)
  - Auto-Ovens (+1 bakery slot)
  - Storm Surge (Starsteel +25%)
  - Lightning Rods (2% tool per craft)
  - Wonder Tourism (homes +25%)
  - Great Lenses (+5 Knowledge storage)
  - Golden Vaults (Runecoin storage +25%)
  - Feast Days (daily requests +5 Stargems)
- **Luxury orders** pay 1.5× the item's value, plus a tool and 20, 25, 30, 35 and 50 Stargems for eras 11–15.
- **Age IV** isn't built yet. The Great Hall says the next Age is on its way.

## Real-time pacing (v0.18)
- **Live game uses real timers.** Add `?fast` to the address for the quick demo speed used in testing.
  - Building refills ×15: a home refills in about 5 minutes.
  - Crafting ×12: Rune Bread 2 minutes, Feast of Ages about 11 hours.
  - Construction and upgrades ×10. Upgrades are capped at 24 hours (Great Hall 48 hours).
  - Clearing ×10, new trees ×5, stall buyers ×6.
- **Knowledge refills by itself:** 1 point every 15 minutes at Seer's Spire level 1, 10% faster per Spire level. It keeps filling while you're offline, up to Knowledge storage (10 + 2 per Spire level + Age bonus). The Spire bubble is a bonus on top.
- **Income per era:** Runecoin +30% and Starsteel +50% per era.
- **Upgrade costs:** steep for levels 1–5, then +25% per level and +30% per era of that level, so they keep pace with income.
- **Crafting buildings can be upgraded:** 5% faster per level, up to 50%. The gear button in a crafting window opens Move/Upgrade; the same goes for the Trading Stall and Order Board.
- **Pacing model** (8 check-ins a day): Era 1 about 1 day, Era 5 about 2–3 days, Era 10 about 4 days, Era 15 about 6 days. All 15 eras take about 3½ months.

## v0.19 — Tutorial, sound and juice
- **Guided start:** Pip walks new players through 7 steps (collect, build, place, upgrade, bake, research, quests) with a pulsing finger pointing at the next tap. Each step finishes on its own; reward +10 Stargems and XP. Skippable; old saves skip it automatically.
- **Sound:** all effects synthesised with Web Audio (coins, goods, taps, panels, building, finish chime, level-up fanfare, error, Age-up swell). Gentle generative background music. Sound and Music have separate ON/OFF switches in Settings, saved on the device.
- **Juice:** buildings flash and throw confetti when an upgrade finishes; resource counters bump when they rise; level-ups get a fanfare and confetti.

## v0.20 — Design pass: a living, themed world
- **Living island:** villagers (and a sky-fox) walk the roads; their clothes change each Age (wool and horned helmets → royal colours and gold → starsteel with glowing visors), and they carry lanterns at night. Dirt trails wear in from any building that isn't next to a road. Chimney smoke puffs, pennants and banners wave, and a sky-whale with her calf drifts past now and then.
- **Construction and work states:** building and upgrading shows scaffolding with a hammering worker (a worker with a pick when clearing); new buildings stay see-through until done, then pop with a squash-and-stretch. Crafting stations show smoke, sparks or rune motes while working, and a "Zzz" when idle.
- **Menus per Age:** wood, bronze studs and parchment (Age I); white marble, gold and sapphires (Age II); starsteel with teal light strips (Age III). Panels bounce open; quest and order rewards fly into the counters.
- **Decorations and Village Charm:** 10 new decorations unlock across the eras (Skybloom Bed, Rune Lantern, Hero Statue, Rune Fountain, Dragon Prow, Gold Obelisk, Royal Topiary, Royal Fountain, Crystal Tree, Star Fountain). Decorations (and wells, bonfires, beacons, runestones, pylons) add Charm: +0.5% Runecoin from homes per point, up to +20%.
- **Characters:** Pip has faces (happy, surprised, sleepy) and pops up to cheer level-ups; the Jarl now has a portrait on the order board.
- **Weather:** rain and snow come and go (snow is likelier in winter). Rain makes fields, orchards and pastures grow 10% faster.
- **Loading screen:** a floating island with the Great Hall, a passing sky-whale, and Pip flying along the loading bar; new tips.
- Light-effects mode turns off the weather streaks and the whale, and uses fewer walkers.

## v0.21 — Login rewards, live events, expeditions, Age IV
- **Daily login calendar:** 7 days (Runecoin, Starsteel, Stargems, Knowledge, a vault tool, more Runecoin, then 8 Stargems + an Aether Lock). Missing a day starts over at day 1. Rewards scale with the era.
- **Live events:** Yule Festival (1 Dec – 6 Jan), and otherwise a weekly event from Monday: Rune Hunt, Sky Regatta, Forge Frenzy. Normal play earns event tokens (orders 6, research 5, upgrades 4, clearing 3, crafting 2, daily requests 15, collecting ⅓). Six milestones (Stargems, tools, Runecoin, an exclusive decoration) and an event shop (the event's decoration, vault tools, Stargems).
- **Expeditions:** 8 sky islands unlock from era 1 to 14. Send a longship crew with Starsteel and baked goods; it returns with Runecoin, goods and sometimes tools, Stargems or relic pieces. Three pieces complete an island's relic, which gives a lasting bonus (+5% farm speed, crafting, Runecoin, storage, orders; faster expeditions; more Knowledge; +1 crew). Crews: 1, +1 Skyship Dock, +1 Skyship Yard, +1 Star Core relic.
- **Age IV · The Dragon Age (eras 16–20):** Cloud Raiders, Obsidian Citadels, Wyvern Riders, Dragon Roost, Crystal Age. Obsidian citadels with gold trim, crimson dragon-scale roofs, gold horns and ember windows. 15 new buildings, 30 goods (5 luxury goods from 3.5M to 15M Runecoin), 50 research topics with 10 bonuses, 30 orders. Age-up reward: Ember, a young dragon that burns away trees and rocks for free (rewards still drop). Age V gate at the end of era 20.

## v0.22 — Launch pieces
- **Forgot password:** sign-in screen link → email with a 1-hour, single-use link (sent with Resend, in the player's language) → choose a new password; all other sessions are signed out. The server never reveals whether an email has an account, and requests are rate-limited.
- **Stargem purchases:** Stripe Checkout. Prices live on the server. Before paying, the player ticks that Stargems are delivered right away and the 14-day right of withdrawal ends. A signed Stripe webhook records each payment; the game claims new Stargems on load (and retries a few times right after returning from Stripe), each payment exactly once. Guests must sign in with an account to buy.
- **Legal pages:** `privacy.html`, `terms.html`, `imprint.html` in English, German and Spanish, linked from the sign-in screen, Settings and the shop. Owner details are placeholders to fill in.
- **Private source:** `.assetsignore` stops the server from handing out `worker/`, `tools/`, `docs/` and settings files.
- Setup steps: `docs/SETUP_PAYMENTS.md`.

## v0.23 — Callings (player classes)
Every clan shares the same island, buildings and story. A **Calling** adds a class chain on top:
- **Healer** (herbs → salves, elixirs, potions), **Forgemaster** (ore → tools, armour, machines), **Skytrader** (spices, silk, crystals, amber → luxury trade goods), **Runeseer** (ink, moonstone, glyphs → scrolls, charms, star charts), **Beastmaster** (feed, griffin down, storm wool, wyrm milk → beasts, saddles, mounts).
- Per Age each Calling gets 2 buildings: a **producer** (makes the Age's class ingredient, up to 2) and a **workshop** (1). Every era unlocks one new class recipe; the workshop gets a 2nd slot in the 3rd era of its Age. 8 buildings and 24 goods per Calling (40 buildings, 120 goods in total), each restyled for its Age.
- Class goods are worth about 1.55× their ingredients. The Calling's **patron** (Healers' Lodge, Forgemasters' Guild, Merchant Council, Circle of Seers, Beast Wardens) has a permanent slot on the order board, wants class goods and pays about twice their value, sometimes with Stargems.
- **Bonuses:** Healer: producers +8% faster, patron pays +25%. Forgemaster: upgrades −10% cost and time, double vault-tool finds when clearing. Skytrader: market +20%, Jarl orders +10%. Runeseer: Knowledge +20% faster, research −10%. Beastmaster: farms +15% more often, expeditions +20% loot.
- Chosen right after the tutorial (older saves are asked on load). **Switching** costs 150 Stargems in Settings; Calling buildings turn into the new Calling's buildings of the same Age with their levels, goods stay in storage. Other Callings' goods never appear in expedition loot.

## v0.24 — Cleaner, more minimal buildings
- No more extra pieces around buildings: removed the per-era lamp posts and pennant poles, and the level-up props (banner pole with barrels, lantern posts, flower kerb). Each era now shows only as a subtle coloured base plate; the Great Hall keeps its era crown. Level 5 buildings keep a soft glow.
- Age II redesigned to be simpler: houses are a pale stone ground floor, a smooth upper floor, a plain slate roof and one chimney (no flower box or lamp post). Removed the manor's side tower, the storehouse crane and turret, the bakery's yard oven, the windmill's granary hut, the Seer's annex and the yard banners. Only the Great Hall keeps the horned ridge.
- Age III and IV houses no longer have a lamp or brazier standing beside them.
- **No attached towers:** the Great Hall (all four Ages) and the Age III/IV manors lost their towers. The Great Hall is now one hall with the Starvane (crystal, ring and vane) floating just above its roof; the separate era "crown" over the Great Hall is gone. Stand-alone tower buildings (Seer's Spire, windmill, watchtower) keep their shape.

## v0.25 — Friendlier play
- **Next-goal guide:** a banner under the Builders chip always shows the single most useful next step (choose a Calling, collect, deliver, open expedition loot, finish research, claim the daily reward, start crafting at an idle workshop, upgrade, build something new, spend Knowledge, daily requests). Tap it to go there. Hidden during the tutorial and while a panel is open.
- **Item lookup:** tap any good anywhere (orders, recipes, storage, album) to see how much you have, its value, which building makes it (with a Go button that focuses and opens it, or opens the Build menu if it isn't built yet), what it is used for, and which orders want it right now.
- **Collect all:** a green button appears when 3+ harvests are ready and collects them all in one tap.
- **Crafting queue:** when every slot is busy, up to 3 more items can be queued per workshop (ingredients are taken when queued and returned if you cancel). Queued items start the moment a slot frees up, including while you are away.
- **Welcome back:** after 10+ minutes away, a summary shows ready harvests, finished crafts, builds and expeditions, and Knowledge gained, with a Collect-all button.
- **Status icons:** a green arrow over the 3 cheapest upgrades you can start right now, and a red “!” over the storehouse when storage is full. Upgrade info now also shows workshop speed gains and the Great Hall's storage bonus.
- **Your Kingdom (tap your name/level):** Profile (portrait, Calling, level, era, 12 stats), Achievements (12 achievements × bronze/silver/gold medals: 5/10/25 Stargems), Album (every good you have ever had, grouped by era and by your Calling's Ages; completing a set gives Stargems and XP). A badge shows unclaimed rewards.

## v0.26 — Rune-forged interface
- New look for the whole UI: warm parchment panels in a gold-and-iron frame with rune corner ornaments; titles on forged ribbon plaques.
- Buttons are chamfered plates: gold leaf for the main action, forged metal with a rune-light line for secondary, crimson for close.
- HUD: forged dock with a hexagonal gold Build stone, engraved resource plaques with gem sockets, medallion side buttons, gold-leaf Collect-all, forged toasts.
- Each Age tints the metal and glow (oak/bronze, sapphire/gold, starsteel/teal, obsidian/ember) inside the same frame.
- Type: Cinzel for titles, buttons and numbers; Alegreya Sans for body text; Lilita One kept only for in-world labels.
- Emoji replaced by drawn glyphs (clock, lock, check, star, medals and more); toasts are emoji-free text.
- The whole style hangs off `body.forged`, so removing that class restores the old look.

## v0.27 — Phone performance
- Panning and pinching move the last drawn picture of the island as one GPU layer and only redraw the SVG when the finger pauses (160 ms) or lifts, plus a refresh every 600 ms during long drags.
- Touch devices get `body.touch`: the island bob, clouds, aurora, ships, whales, stars and birds stand still, the aurora blur and the multiply night tint are off.
- Touch devices start in light effects (all scenery animation off, villagers still walk) unless the player picked full effects in Settings.
- Outlined text uses text-shadow rings instead of `-webkit-text-stroke` (Safari paints the stroke over the letters, which made small text unreadable on iPhone). Dark labels on parchment have no outline.
- The world SVG is fixed to the large viewport (`100lvh`) so Safari's toolbars showing or hiding no longer resize and jump the island; gesture maths uses the size measured at the last commit.
- Pinch zoom keeps the point between the fingers in place, and two fingers can pan while zooming.
- Landscape phones: Collect All sits left of the side buttons and is smaller.

## v0.28 — Key art and characters
- Loading screen is a Clash-style key art (`tools/keyart.py`): sunset sky, the home island, a longship, and the Jarl and a shieldmaiden standing on a floating rock; gold logo, forged gold loading bar, tips. Sign-in uses the same art, dimmed, with a parchment card.
- Villagers are redrawn larger (about 46 units) with faces, cheeks, hair or helmets per Age, swinging arms and legs, and a wave plus head nod when they stop.
- Calling portraits, the patron portraits and the Jarl in Jarl's Orders share one shaded portrait builder (gold ring, lit background, shaded face, eyes with highlights).
- Pip the raven is redrawn with shaded feathers, gold beak, shiny helmet and a rune pendant; all four moods kept.
- The goal banner honours `hidden` (it used to show an empty box while menus were open).

## v0.29 — Anime battle theme ("brawl")
- Whole look switched to an anime battle-game style (Bakugan / Beyblade feel). `body.brawl` replaces the rune-forged CSS: bright halftone cards with thick navy outlines, slanted energy headers and buttons, neon glow in each Age's energy colour (I cyan, II volt gold, III violet, IV ember), spinning-top rings on the side buttons, a round launcher for Build. Fonts: Russo One (titles, buttons, numbers) and Exo 2 (text).
- Loading screen (`tools/anime.py`): versus-split energy sky with speed lines, the young Jarl with a Storm Dragon spirit and the shieldmaiden with a Star Wolf spirit; eyes blink, scarf and ponytail sway, spirits float (still on phones).
- Buildings and icons: navy line art, bolder outlines and hard cel shading (two-tone bands instead of soft gradients), brighter palette.
- Villagers, portraits and Pip get anime eyes and navy line art.
- Motion-comic trailers (`#trailer`): a 6-scene intro plays once on a player's first login (skippable, replay in Settings → Story), and each Age-up plays a 3-scene trailer (island surge, spirit beast evolves in the Age colour, title card) before the reward card. Seen trailers are stored in `S.movies`.

## v0.30 — Back to the original look, polished, with story scenes
- The parchment, forged, key-art, brawl and anime themes are removed. Art, buildings, villagers, Pip, portraits and loading screen are the original style again (as of v0.25).
- Kept from the later work: phone performance (GPU-layer panning, still scenery on touch screens), iPhone text outlines, `100lvh` world, pinch around the fingers.
- Polish pass on the controls (one `<style>` block marked POLISH in `tools/ui.py`):
  - every button, tab, card and round button has a quick press-down and a soft hover; the close and gem `+` buttons have bigger touch areas than they look;
  - resource bars show a full glossy gauge in a dark groove instead of a thin line;
  - the player name sits on a plate and the XP bar has a shine;
  - Collect all is a green pill with the count on a red badge; on landscape phones it moves to the bottom left;
  - `[hidden]` always hides (the next-goal guide and Collect all no longer show as empty boxes);
  - the chosen tab is gold; on phones the tab row scrolls sideways instead of stacking;
  - build cards use dark readable names and price chips;
  - panels fade and pop without `transition: all`, and scroll without dragging the page.
- Story (`tools/story.py`, `#trailer`): short motion-comic scenes drawn with the game's own islands, buildings, longships and Pip, narrated by Pip in a speech box.
  - Intro (6 scenes) plays once on the first visit, skippable, replay in Settings → Story.
  - A 3-scene micro story plays before each Age-up card: Age II (longships arrive, grand halls, the High Jarl is crowned), Age III (Pip finds glowing ore, Starsteel is forged, rune machines hum), Age IV (an egg falls in a storm, it hatches, the dragons return).
  - Scenes sit in a `<template>` and are only built the first time a story plays; every animation uses transforms and opacity. Portrait phones get a taller crop of each scene.

## v0.31 — Full screen and landscape phones
- Phones are played in landscape. Held upright, a phone shows a "Turn your phone sideways" screen with a turning-phone animation (not on tablets or desktop).
- On phones the first tap opens full screen and locks landscape where the browser allows it (Android Chrome and others). Settings → Full screen switches it on or off and remembers the choice; desktop has a small full-screen button next to the player name.
- iPhone Safari cannot put a web page in full screen, so there Settings shows "How?" and the sideways screen explains Share → "Add to Home Screen"; the home-screen app opens full screen (manifest `display: fullscreen`, `orientation: landscape`).
- Short landscape screens: smaller logo and sign-in card, Pip's tutorial box stays visible next to the left buttons, smaller story captions.

## v0.32 — An honest fresh start and a calmer tutorial
- New kingdoms (no save yet) start at level 1 with 2,500 Runecoin, 600 Starsteel and 25 Stargems, and a small village at level 1:
  the Great Hall, two Turf Huts, a field, the mill, the workshop, a vegetable garden, the bakery, the Seer's Spire, storage, the stall, the order board, the well, a bonfire and two runestones.
  Trees, rocks and bushes stay to be cleared. The rest of the showcase village is removed (`freshStart()`, stored in `S.removed`). Existing saves are untouched.
- One welcome gift instead of six gifts from made-up neighbours; the fake "5" badge on Neighbours is gone.
- While Pip's tutorial runs (`body.tut`), red badges, the event timer, the next-goal bar and Collect all stay hidden, so the only thing asking for attention is Pip's finger.

## v0.33 — First-time explainers
- The first time a player opens a screen (Build, Quests, Research, Expeditions, Market, Storage, Gifts, Events, Shop, Order Board, production buildings, trees and rocks, new land) or taps a kind of building (Great Hall, homes, Rune Forge, Seer's Spire, Clan Vault, farms, happy places), Pip shows a short card: what it does, and ★ what it can grow into.
- Shown once per player (`S.seen['h_<key>']`, saved with the island), never during the tutorial or a story. A blue **?** in the corner of each of those screens shows it again.
- Texts live in `hint.*` in EN/DE/ES. v0.35: rewritten in very simple words, one short sentence for what it does and one short tip (about 6–10 words each).

## v0.34 — Bold game text (style B)
- Lilita One with a full black ring and a hard drop for titles, numbers, buttons and labels; **Nunito ExtraBold** (bundled, OFL) replaces the device's default font for all sentences, so text looks the same on iPhone, Android and PC.
- Panels: warm sand card, full-width title bar in the Age colour (slate, royal blue, steel teal, crimson), close and help buttons inside the bar.
- Rows and cards: light cards with a tan rim; dark gauges with bright fills; squarer, brighter buttons with a deeper drop.
- HUD: bare outlined player name and round-button labels, darker resource gauges, bigger outlined numbers; toasts are big outlined words (gold for rewards, red for warnings).
- Pip's speech, explainer cards and story captions use the same sand card with a black rim and an orange title.
- Research map: bigger topics (128×98) with outlined 14.5 px names.

## v0.36 — Smooth, cartoony story scenes
- Each story scene is still authored as one SVG (`tools/story.py`), but the first time it plays the game turns it into stacked pictures: every element with an `st-*` class becomes its own `<div>` layer and the still parts between them become `<img>`s (`trBuildScene` in `tools/ui.py`). The browser only slides and scales these layers on the graphics chip, so scenes run at full frame rate on phones instead of redrawing the whole SVG every frame. The next scene is prepared while the current one plays.
- Intro scene 1: one whole island floats in a storm; at 1.2 s lightning strikes its World Tree (flash, bolt, shake, thunder) and it splits along two glowing cracks into three pieces (the same island clipped three ways) that drift apart while rocks fall.
- Cartoon motion: buildings pop in with squash and stretch, islands float, ships rock, Pip bobs with a squash, flaps his wing and blinks, the camera slowly pushes in, and a white cloud wipes across between scenes.
- `window.__story` (open/set/build) lets the recorder step scenes frame by frame for a perfectly smooth preview video (60 fps).

## v0.37 — Clash-style loading screen
- Full-screen key art (`story.keyart`): a big busy village island (every building on whole tiles inside the island; the build stops if a story building hangs over an edge or overlaps another), Pip waving, longships, little isles and a cloud bank, with slowly turning sun rays behind.
- Chunky gold **STARVANE** logo in Lilita One: dark outline and extrusion, a gold face drawn on top (`.logo::after`) with a shine sweeping across, the star above, and a red ribbon "Raise Your Sky Clan".
- Fat dark loading bar with a striped green fill at the bottom and the tip in a dark pill.
- The intro's last scene uses the same key art (as moving layers) with the logo popping in.

- Intro scene 6 (new, before the title): a glimpse of a fully grown Dragon-Age kingdom — Age IV hall ringed by roads and late-game buildings, side isles, longships, dragons and fireworks — so new players see what they can grow into.

- Story islands grow with the story the way islands grow in play: the Age I village is the plain square start island; Age II adds 2–3 fused 3×3 land plots, Age III five plots and a crystal islet on a rope bridge, Age IV seven plots and a dragon islet, and the 'one day' kingdom has plots on every side and three bridged islets. Villagers in walker style walk and chat on the clan's first isle.
- Story score: every story scene has its own short music cue timed to the picture (storm with a thunder hit on the lightning, a lonely lyre and flute on the clan's isle, bells when Pip finds the Starvane, a rowing drum for the longship, building lyre and choir as the village rises, horns, choir and timpani for the grown kingdom and crowning, a big final chord on the title). All cues share one Starvane melody, use synthesised lyre, flute, horn, choir, bells, drums and a hall reverb, follow the Music switch and fade back to the village music.

## Invites (v0.38)
- Friends button on the bottom bar opens **Invite Friends**: a personal link (`/?invite=CODE`), Copy and Share buttons, the rewards, milestones and the list of invited friends.
- When a new player joins with the link (account needed, within 14 days of creating it) and **finishes the tutorial**, BOTH players get: **75 Stargems, 3 Aether Locks** (the rarest vault part) and **1 Star Core relic piece** (otherwise only from the Starfall Crater expedition; if the relic is already complete, 25 Stargems instead).
- Milestones for the inviter: 1 friend → **Raven Stone** decoration (the invited friend gets one too), 3 friends → **a permanent extra builder**, 5 friends → **Golden Longship**, 10 friends → **Bifröst Arch**. These decorations exist only through invites.
- Rules enforced by the server: one code per account; you can't use your own code or swap codes with the friend you invited; each side is rewarded once per friend; the inviter is rewarded for at most 10 friends; qualification is read from the friend's saved game.
- Server: tables `invite_codes` and `referrals`; endpoints `GET /api/invite`, `POST /api/invite/accept`, `POST /api/invite/claim`. They are created automatically on first use, no manual database step.

## Add to Home Screen (v0.39)
- On phones that don't have Starvane installed, Pip suggests "Play Starvane like an app" once, about 45 seconds after the tutorial (never during a story or with a window open).
- Android: one **Install** button that opens the browser's own install prompt; without it, three picture steps (⋮ menu → Add to Home screen / Install app → Install).
- iPhone: three picture steps (Share → Add to Home Screen → Add), with a note to use Safari.
- Settings has a "Home screen" row to open the steps again; it hides once the game runs from the home screen.
- The first time the game is opened from the home screen the player gets +10 Stargems, once per kingdom.

## Phone polish (v0.40)
- Screen height is measured in code (`--apph`), because iPhone Safari and home-screen apps report CSS screen units wrongly in landscape. This had squeezed the buttons upwards (gap at the bottom) and pushed windows over the top edge.
- The sky is a fixed background of its own, so panning and zooming never show an edge. While a finger moves the view, only one finished picture slides (GPU) and the scene's small animations pause; the view is redrawn once when the finger lifts or pauses.
- The suggestion bar is gone from the top: a light-bulb button next to Builders shows how many suggestions there are and opens the list ("Things you could do").
- The Builders pill opens a Builders window: what each builder works on, time left, Show (camera goes there), finish with Stargems, and a Build button for free builders.
- Windows fit one phone screen without scrolling: obstacle and decoration windows put the picture beside the text; Research lays its tree out to fill the box with the topic details in a strip below; Invite Friends and Expeditions use two columns; Your Kingdom uses compact tiles.
- Expeditions: islands are drawn like the player's own island; names are white with the ink ring (they were dark blobs). Each island has three voyage levels: Scout (1×), Raid (2.5×, after 3 Scouts) and Legend (6×, after 5 Raids), with bigger loot each step. Relic pieces only come from Raids (30%) and Legend voyages (65%). Base Scout times: 1h, 1.5h, 2h, 3h, 4h, 5h, 6h, 8h.
- Names: modern-tech words were replaced with Norse ones across all three languages, e.g. Plasma Millstones → Rune Millstones, Nova Honey → Meadow Honey, Volt Sheep Pen → Fjord Sheep Pen, Ion Apples → Idun's Apples, Glowthread → Wool Yarn, Aether Engine → Aether Wheel, Rune Circuit → Rune Knot, Capacitor Hall → Thunderstone Hall, Servo Core → Dwarf Heart, Courier Drone → Courier Raven, Clockwork Runes → Cogwork Runes. Starsteel, Stargems, Aether and the rune magic stay: they are the game's own words.
- Research on phones: topic cards keep a comfortable size with the name on one line, the rows fill the height, and the tree scrolls sideways with ‹ › buttons on the edges; finished topics show a small ✔ badge. Knowledge sits in the title bar.
- Readability check: every window is scanned for dark letters inside the dark outline; Yule Festival milestones/headings and the daily-login days were fixed.
- House and Great Hall banners wave around their pole again (they drifted across the screen because the wave used the wrong anchor).
- Research in Forge-of-Empires style: a parchment map with arrows that turn gold once a topic is done; each card shows a picture of what it unlocks (the building, or the recipe's good), its name and a Knowledge bar. Available topics glow blue, topics ready to finish glow gold with a "!", finished ones are green with ✔, locked ones are greyed with a lock. The detail strip lists "You get:" with pictures. The tree fills the window's height on every screen and scrolls sideways with ‹ › buttons.

## v0.41 — alliances, visiting friends, own paths, edge building
- **Alliances (clans, up to 30 players).** Found one (1,000 Runecoin; name, 2–4 letter tag, banner from 12 symbols × 8 colours, description, open or closed, lowest era to join) or search and join. Closed alliances take join requests that the leader or elders accept. Roles: leader, elders, members (leader can promote, hand over leadership, remove; elders can remove members and answer requests). The last one to leave closes the alliance; a leaving leader is replaced by an elder or the longest member.
  - **Our sky:** the alliance as a small world: the Alliance Hall with the banner in the middle, every member's island around it (up to 12 on the inner ring, the rest outside). Tap an island to visit that village.
  - **Chat** (200 characters, refreshes every few seconds while open; joins, trades, donations and level-ups appear as notes).
  - **Trade:** post up to 3 offers (give X of a good, want Y of another). The goods are held until a clanmate takes the offer; taking it pays instantly; the poster's goods arrive on their next sync. Taking an offer down (or leaving / being removed) gives the goods back.
  - **Hall:** treasury (give 1k / 10k / 100k Runecoin; 10 Runecoin = 1 alliance XP), levels 1–10 (XP 0, 2k, 6k, 14k, 30k, 60k, 110k, 190k, 310k, 480k). Each level: production +1% (all producers), and a bigger daily chest (gems 1+⌈L/2⌉, Runecoin 300×L, +Rune Bolt from L4, +Hinge from L7, +Aether Lock at L10) that arrives in Gifts. Trades add 50 XP, opening the chest 20 XP.
  - Server: tables alliances, ally_members, ally_requests, ally_chat (last 200 per alliance), ally_trades, ally_deliv; endpoints under /api/ally.
- **Friends:** the Friends window has two tabs: My friends (add by username — both players become friends — remove, Visit) and Invite (the invite rewards). Invited friends count as friends too.
- **Visiting:** friends and alliance mates can visit each other's village. The page reloads into a look-only copy of their island (tap a building to see its name; nothing can be collected, built or saved), with a "My island" button. The floating Neighbour island shows your friend's kingdom name and takes you there (or to your friend list when you have several).
- **Paths are the player's own.** No more automatic dirt trails. The village road is now ordinary path tiles saved with the island (older islands keep theirs). Build → Land & Paths → Lay paths (free): drag over tiles to lay a path, start a drag on a path to remove it, two fingers move the view, ✔ keeps / ✖ undoes. Buildings can't stand on paths.
- **Land lines up with the building grid** (each land square covers whole tiles), so buildings and paths can go right up to the island edge and nothing hangs over the cliff.
- **Camera:** the world is drawn with a margin around the screen, so panning shows the land at once; the full redraw only happens when the finger stops or a gesture leaves the margin. Lifting one finger after a pinch no longer throws the view.
- Softer rain (fewer, fainter, slower drops); "Calling" renamed to **Profession** (DE Beruf, ES Profesión) and its window made readable and one-screen on phones; Build window keeps one size on every tab.
- Starting village on the tile grid (v0.41b): every object of the first village now stands on whole tiles (a few moved by hand so nothing sits on the road), the same grid the player builds on, so buildings can stand flush side by side and rows line up. Old saves: starting objects that were never moved take their new on-the-grid spot; ids are unchanged.

## v0.42 — slower economy, Hay Day-style market, gem skips
- **Levels:** XP for the next level grows: 100 at level 1, ~700 at 10, ~1,900 at 20, ~4,200 at 32, ~9,300 at 50 (was 100 every level).
- **Achievements:** 12 achievements × 5 stages with clear goals ("Collect from your buildings 250 times", progress 1/250, reward shown). Stages pay 1/2/3/5/8 Stargems and 50–2,500 XP (≈230 gems in total over a very long time; was 480 and fast).
- **Fewer Stargems and tools:** orders give gems 6% of the time (was 20%, 1–3); clearing 1% (was 3%); expeditions and their Rune tools much rarer; mastery stars 300 Runecoin / 1,200 Runecoin / 2 gems (was a tool and 5 gems); album sets 1 + era/5 gems; mystery crates no tools; login week: 1 gem on day 3, 4 gems + 1 tool on day 7; clearing gives a tool 1.5% (was 4%); alliance chest gems from level 3 (L/3).
- **Gem skips everywhere,** all on one price scale (`gemCost`: ~2 gems for 10 min, 7 for an hour, 36 for 8 h, 90 for a day): construction/upgrades, clearing, crafting jobs (💎 on each busy slot), production ("Ready now" in a building's window), expeditions. **Knowledge:** 5 Stargems per point — "+1 now" (the Seer's Spire skip; its timer starts again) and "Fill" in the Seer's Spire window, the Research header (+) and Storage.
- **Trading Stall (Hay Day-style):**
  - Buyers no longer buy by themselves. After 45–180 min unsold (cheaper = sooner; Rune Market Fair halves it; each stall level −8%, max −40%) a buyer makes an **offer at 85–95% of your price** — Sell or ✖ (the next offer comes after another wait).
  - **Friends' stalls** tab (accounts): everything your friends, invited friends and alliance mates put on sale, at their price; buying is instant and the seller's slot turns "Sold to …" on their next sync. A listing a friend buys can't also go to a buyer.
  - **Sky Herald** (the AI market, like Greg's paper): 8 village offers, new every **12 hours**; "New now" for 8 Stargems.
  - The Wandering Merchant still buys at once, but pays 70% of the fair price.
  - **Slots:** 4 + Market Criers research + 1 per invited friend who finished the tutorial (max 6) + 1 every 3 stall levels (max 4) + up to 6 for Stargems (25, 50, 90, 140, 200, 280).
  - Server: table `stall_items`; endpoints /api/stall/put, take, done, mine, friends, buy.
- **Fixes:** collected icons disappear on phones (the fade animation was switched off there, so icons stayed); the Great Hall can't be moved; "Also here" bar after a tap when another building hides behind the tapped one (e.g. a hut behind the Great Hall); workshop / stall / order windows have a clear Upgrade · Move button (hammer) next to the help "?" instead of under it; expedition loot opens a "Your crew is back!" popup listing everything; voyage progress (Scout/Raid/Legend) has its own save field — it had been written into the level XP, so it never stuck.

## v0.43 — Edit island (layout editor)
- **Edit island** button (left side, under Gifts) opens an edit mode like Forge of Empires' / Clash of Clans' layout editor. The HUD and collect icons hide, a light tile grid shows, and a bar at the bottom holds Cancel · tray · Paths · Store all · Layouts · Done.
- Drag any building or decoration with one finger straight to a new tile (green/red footprint shows if it fits; an invalid drop returns it to where it was). Empty ground still pans, two fingers pan and zoom.
- Drop a building on the bar to put it in the **tray**; tap it in the tray to bring it back near the middle of the screen. **Store all** puts everything in the tray to start from scratch. **Done** needs an empty tray; **Cancel** undoes every change (buildings and paths).
- **Paths** switches to the path brush inside edit mode.
- **Layouts:** 3 slots. "Save here" stores the current positions and paths (replacing a saved one needs a second tap). "Load" puts the saved arrangement back; buildings built after saving (or ones that no longer fit) wait in the tray; paths are laid only where tiles are free. Layouts are part of the save.
- The Great Hall stays fixed, buildings that are being built or upgraded can't move until they're done (shown faded), trees and rocks stay where they are.
- v0.43b: **Drawing order** is a real front-to-back sort of the footprints (an object wholly east or south of another is drawn in front; only objects that can overlap on screen are compared). The old gx+gy+w+d shortcut drew e.g. a 1×1 Sky Beacon beside a 2×2 Meadow Apiary behind it, so the hives covered its legs. Profession buildings' ground patch keeps the same small margin inside their tiles as other buildings (it reached the very outline and looked like it hung over island edges).
- **Knowledge is dearer and slower:** 20 Stargems per point (filling 15 costs 300), one point every 30 min at Seer's Spire level 1 (was 15).
- **Achievements:** goals doubled again (e.g. collect 500 / 3,000 / 12,000 / 40,000 / 120,000) and stages pay 1, 1, 2, 2, 3 Stargems (108 in total) — long-time players with high counts no longer cash in hundreds at once.

## v0.44 — production runs, full storage, slower crafting and alliances
- **Production runs (Forge of Empires style):** farms, mines, the Rune Workshop and Profession farms no longer refill by themselves. Tap one (its bubble shows a clock with "Zz") and choose a run: 5 min ×1, 15 min ×2, 1 h ×5, 4 h ×12, 8 h ×18, 1 day ×36 of its 5-minute batch (slow producers make proportionally less). Per hour that is 12, 8, 5, 3, 2.25, 1.5 batches — short runs are best if you come back often, long runs for nights. A timer chip shows over a working building; the finished run waits as a bubble; after collecting, the building waits for the next run (the last choice is highlighted). Homes (Runecoin) and the Seer's Spire (Knowledge) still run by themselves. New players start with one batch ready.
- **Full storage:** goods can't be collected when storage has no room (Runecoin/Starsteel when they're at the cap, Knowledge when full); the bubble stays and a "Storage is full" note shows.
- **Crafting:** finished goods go straight into storage (a bubble only waits at the workshop when storage is full). Crafting takes 5× longer: bread 10 min, pies 15 min, honey cake 30 min, feast 1.5 h, hampers 4 h.
- **Alliances at Clash of Clans pace:** levels need 5k, 15k, 35k, 70k, 125k, 200k, 320k, 480k, 700k XP; 100 Runecoin = 1 XP and each member can add at most 300 XP a day (30,000 Runecoin); trades +10 XP, chest +5. A full, busy alliance needs about 2½ months to reach level 10.
- **Trading Stall:** "New now" on the Sky Herald costs 50 Stargems; each stall level makes buyers' offers only 2% sooner (max 20%) and adds a slot every 5 levels (max 3).
- v0.44b: **Great Hall foundation:** in every Age the hall stands on a stone foundation that hugs the building (with the front stairs, banners and braziers on it) instead of a grey slab over the whole 4×4 plot. **Build menu:** every card has an "i" button that opens "What it does": picture, description, cost, build time, size, how many you have / may build, what it needs to unlock, what it makes (production runs with amounts for producers, the recipes and times for workshops, Runecoin/Knowledge for homes and the Spire), Village Charm, and what upgrading does — with Back and Build buttons.

## v0.45 — helping friends, builder timers on phones
- **Helping a friend's village:** while visiting, tap a building to see a help bar. A help makes its current job (production run, crafting job, home refill) finish 10% sooner, or — if nothing is running — its next job 10% shorter. 3 helps per day in total, one per building per day; the visit bar shows "Helps today 0/3". After the 3rd help you get 1 Stargem, 1,000 Runecoin and 200 Starsteel, delivered when you're back home. Your friends' helps arrive on your island with a note ("Astrid helped your Aether Mill −10%"). Server: table `helps`; /api/help, /api/help/today, /api/help/claim.
- **Tap Runecoin or Starsteel** in the top bar to see how much is stored and how much fits (e.g. 18,970 / 20,000, 95% full).
- **Builder timers:** the timer over a building or tree being built, upgraded or cleared is now placed where the object really stands (it ended up off-screen for trees that grew later and for buildings the player built), and it follows the building in Edit island. The builder's hammering and dust keep moving on phones (light-effects mode had stopped them).

## v0.46 — Hay-Day-style market & Rune Vault
- **Two stores.** When selling, the player picks where: **World Market** (everyone, bots may make offers) or **Friends only** (friends + alliance mates, no bots). Friends-only slots: 3 (+1 when in an alliance).
- **Market tabs:** My stall · World Market (30 random listings from all players, "More" refresh with 20 s cooldown) · Friends (everything friends sell, 🤝 marks friends-only items) · Sky Herald.
- Server: `stall_items.scope` ('world' | 'friends'); `/api/stall/world`; buying a friends-only item requires being related to the seller.
- **Rune Vault** (was Clan Vault / storehouse): upgrades no longer add goods space. They only raise the limit for vault tools: 30 + 15 per level. Goods space grows only with vault tools.
- Fix: the Build-card "i" button used the class `.binfo`, which broke the building Info window on phones; it is now `.bcinfo`.

## v0.47 — Achievement dot & expedition item details
- The rewards-ready counter now sits as a small red circle right after the player's name (it used to stretch into a long red bar above the name).
- Expedition requirements: hovering with a mouse shows a card with the item's name, how many you have vs. need, and where it is made (building + ingredients). Clicking/tapping opens the full Item panel with "Go" buttons.

## v0.48 — Steady timers, Great Hall ground, messages over windows
- Timer chips (production runs, crafting, building/upgrading) are anchored to a remembered spot on each building (re-measured only when it moves, levels up or changes Age), so turning windmill blades, smoke and builder dust no longer make them jump. Chips are 70% of the old size with a see-through background.
- The Great Hall claims 4×3 tiles (the ground under its foundation) instead of 4×4; its art is drawn one row back (`HALL_DY`). Old saves are shifted once (`S.hall43`) so the hall stays on the same spot on screen; the freed row behind it can be built on / pathed. Age IV keep's foundation trimmed to fit.
- Messages (toasts) sit above every window; while a window is open they get a dark rounded background so they read over the window's text.
- The floating Starvane (crystal in a ring with the star vane) above the Great Hall's roof is no longer drawn in the game (Age I and II halls, `vane=False`); it covered the buildings behind. The story scenes still show it.

## v0.49 — Every building fits its tiles (Clash-of-Clans alignment)
- New pixel check (`/tmp/fit.py`): draws every building alone in Eras 1/3/6/11/16 and measures how far its art spills past, or falls short of, its tile square. 438 flags → 0 (only 1×1 decorations are smaller than their tile, on purpose).
- Age I (and 2×2+ decorations in every Age): a soft worn-ground pad covers exactly the object's tiles, so narrow buildings (towers, fountains, arch, aerie) show the ground they take.
- Era 2+ stone bases are raised by their own height: the top is the building's tiles and the walls end exactly on the tile edges, instead of hanging a third of a tile over the next row.
- Art fixes: profession flag moved inside the corner; forge mound/cart, seer pool, trader crates moved in; loom frame and yarn lifted; dragon nest and pearl pool ovals fit a 2×2 diamond; skyship pier legs under the ground removed; Age II/III windmill blades and the Age III silo pulled in; Age IV hall braziers moved back; Sky Beacon eaves inside its tile.

## v0.50 — Clash-of-Clans collecting & Runecoin/Starsteel storages
- **Collecting takes only what fits.** The amount goes into storage immediately (so "Collect all" can never overfill — it used to add goods only after the fly animation, letting every bubble pass the check), and whatever does not fit stays in the building (`bubble.dataset.left`, saved as `left` in the snapshot). The building stays ready until it is emptied; no XP and no new round until then. Toast: "Storage full! Took N, M still waiting in the building."
- **Smaller volumes:** production runs 1 h/4 h/8 h/24 h now ×4/×9/×13/×24 (were ×5/×12/×18/×36). Every recipe that needs 3+ of one good needs one less.
- **Runecoin Treasury** (`coin_hoard`) and **Starsteel Depot** (`steel_depot`): Storage tab, 800 Runecoin + 150 Starsteel, one per island (`limitOf` → 1, card says "Only one per island"). Each level raises that limit by 15% (`storeBoost`), on top of the era/research limits, so no existing limit drops. The Info window shows "limit now → next level"; tapping the Runecoin/Starsteel bar tells you to build/upgrade it.

## v0.51 — Research/Build fit on phones, Great Hall foundation, tapping through faint parts
- Research: the tree is laid out again once the detail box below it is filled (recipe chips made the box taller after the first layout, cutting off the bottom row). Bonus labels sit on the card's top-left corner; tiny bonus cards show a ✦ before the name instead.
- Build (screens ≤ 520 px tall): tabs on one scrollable row; every card is exactly as tall as the free space (`--bch`, `fitBuildCards`), the picture shrinks to fit, and the locked overlay covers the whole picture.
- Great Hall foundation = exactly its 4×3 tiles in all four Ages (no green strip in front or at the sides).
- Taps: smoke, sparkles, floating extras, birds and ground shadows never catch taps; a tap opens the first *solid* thing under the finger (`solidHit`: skips outline-only, fill-opacity/opacity < 0.45), so a bush or rock seen through a faint part of a building opens. The "Also here" bar now also lists decorations, bushes and rocks.
