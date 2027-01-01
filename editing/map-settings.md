---
title: Map settings
description: What is on each tab of the Settings window, and the few settings most maps need.
tags: [settings, scenario, houses, credits, tech level, rules, briefing]
holds_for: editor 0.10.3
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Map settings

## When you need this
You want to name the map, say who plays, set money and technology, or change a rule for this map alone.

Press **Settings…**. Nothing changes until you press OK, and then one Undo takes it all back.

## Scenario
![The Scenario tab](../img/settings-scenario.png)

| Setting | What it means |
|---|---|
| Name, Author | The name is what the lobby shows |
| Player | The house you play in a single-player mission |
| Base player | The house that [rebuilds its base](buildings-and-units.md#a-base-the-computer-rebuilds) |
| Build level % | Nothing: the game reads it and never uses it. Technology is set by Tech level, under Houses |
| Carry-over money %, Carry-over cap | How much of the last mission's money comes along, and the most it can be |
| Single-player mission | On for a mission one person plays, off for a map in the lobby. It decides what the map needs before it can be saved |
| Expansion units enabled | Counterstrike's and Aftermath's units |

## Music and movies, Mission flags, Briefing
- **Music and movies:** the piece of music, and the films before, during and after a mission.
- **Mission flags:** what carries over between missions, and what is skipped at the end.
- **Briefing:** the text a player reads before a mission.

These matter to missions. A lobby map can do without them.

## Houses
![The Houses tab](../img/settings-houses.png)

Choose a house at the top, then set what it has.

- **Credits are in hundreds:** 50 gives 5000.
- **Tech level** is the highest technology it can build.
- **IQ** is how much the computer does by itself. At 5 the house [builds without being told to](triggers.md#triggers-to-copy).
- **Edge** is the side of the map its reinforcements come from, when their team has no Origin.
- **Allies** are the houses it doesn't attack. Alliance goes one way, so tick it for both.
- **Your mod's own settings:** a mod can add tick boxes here, under "Player controls this house". Rest the mouse on one to see
  what it does. Tiberian Factions has one for [the enemy's income](../missions/co-op-missions.md#the-enemy). They are greyed out for
  Multi1 to Multi8.

### Change a house to another
Choose the house at the top. The line under it counts what it has on the map. Pick another house at **Give it all to** and
press OK. Everything moves at once:

- its buildings, units and soldiers, and the base it was to build, if it was the base player;
- its teams and triggers, and the triggers of others that name it, as in "Winner is...";
- being the map's player or base player. In a co-op mission the player stays Multi1.

**And the settings and allies below** also gives the other house this one's credits, tech level, edge, limits, mod settings and allies. Every other
house is then its ally or its enemy as it was this one's. It is ticked by itself when the other house has nothing on the map yet.

To swap two houses, give each to the other before pressing OK. One Undo takes it all back.

## Co-op
[Co-op missions](../missions/co-op-missions.md) has its own page. The tab is there when you edit Red Alert maps.

## Rules
![The Rules tab, with a rule that takes away the Obelisk](../img/settings-rules.png)

What you write here applies to this map alone, written as in the game's `rules.ini`: the short name of a thing in square
brackets, then what changes. This stops the Obelisk of Tiberian Factions being built:

```ini
[TDOBLI]
TechLevel=-1
```

The short name is the one in brackets in the editor's lists.

## How it was verified
The editor's tests change settings on each tab, press OK and Cancel, save, and read the file back. They give a mission's houses
away, swap two, and undo both. The meanings
were read in the game's released source, not tried one by one.
