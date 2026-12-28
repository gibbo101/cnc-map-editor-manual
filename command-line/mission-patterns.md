---
title: Missions from patterns
description: Write win, lose, reinforcements, attack waves and ambushes as a short file, and let cncmap make the triggers and teams. Red Alert only.
tags: [command line, expand-mission, triggers, teams, patterns]
holds_for: editor 0.9.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Missions from patterns

## When you need this
You want a working mission's triggers and teams without setting up each by hand.

You write what should happen in a small file, run one command, and get a map with the triggers and teams in it. Then change
them in [the editor](../editing/triggers.md) as you like. Red Alert only.

```bash
cncmap expand-mission base.mpr mission.json --out mission.mpr
```

## The patterns
| Pattern | What it makes |
|---|---|
| `win`, `lose` | Won or lost when a house is destroyed. `win` needs the `enemy` to destroy |
| `reinforce` | A team that arrives after a time, follows a `route` of waypoints, and may attack a `target` |
| `attack-wave` | A team sent again and again, `every` so long |
| `arrive` | Won when `by` reaches a `zone` |
| `ambush` | A team that arrives and attacks when `by` enters a `zone` |
| `team-lost` | Lost when all or any of a team's units are gone |
| `capture` | Won by capturing a `building`, lost if it is destroyed |
| `raw` | Rows written just as the game's files hold them |

- A **zone** is `[x, y, width, height]` in cells. It becomes [cell triggers](../editing/waypoints-and-cell-triggers.md#cell-triggers).
- **Times** are in tenths of a minute: 10 is one minute.
- **Units** are written `TYPE:number`.
- Names can have 4 characters. Place the waypoints a `route` uses first.

## An example: a convoy
Three trucks cross the map. An ambush waits, and the mission is lost with the last truck. Greece is the player here, so
set **Player** to Greece in [Settings](../editing/map-settings.md#scenario) first, or change the name.

`house` in `win`, `lose`, `arrive`, `team-lost` and `capture` has to be the map's player. If it isn't, the command warns you: the
game would turn a win into a loss.

```json
{ "patterns": [
  { "pattern": "reinforce", "name": "conv", "house": "Neutral", "units": ["TRUK:3"], "at": 0, "route": [1, 2, 3], "after": 3 },
  { "pattern": "team-lost", "name": "lost", "team": "conv", "house": "Greece" },
  { "pattern": "ambush", "name": "amb1", "house": "USSR", "by": "Neutral", "units": ["E1:4"], "at": 10, "zone": [29, 8, 1, 25] },
  { "pattern": "arrive", "name": "arrv", "house": "Greece", "by": "Neutral", "zone": [60, 20, 3, 3] }
] }
```

If anything in the file is wrong, nothing is written, and it says what.

An enemy that is to build its teams also needs a trigger with ["Production begins…"](../editing/triggers.md#triggers-to-copy).

## How it was verified
The editor's tests run each pattern and compare the triggers and teams it makes. The example was run as written, on an empty map.
