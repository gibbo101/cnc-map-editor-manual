---
title: Converting a Tiberian Dawn map
description: "Turning a Tiberian Dawn map into a Red Alert one for a mod with Tiberian Dawn’s theatres: what comes across, what doesn’t, and how."
tags: [convert, Tiberian Dawn, Tiberian Factions, theatre]
holds_for: editor 0.10.0
status: working
unproven: [a converted map played in the game]
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Converting a Tiberian Dawn map

## When you need this
You have a Tiberian Dawn map or mission and want it in Red Alert, with GDI and Nod.

## What you need
A Red Alert mod that has Tiberian Dawn's theatres and types. Tiberian Factions has them from the version that plays co-op
missions. With an older one, the editor says it can't convert the map.

## How
1. Tick the mod in **Game and mods…**, with **Red Alert** as the game.
2. Press **Open…** and choose the map's `.ini`. Its `.bin` must be in the same folder: it holds the ground.
3. Say whether the players are **GDI** or **Nod**, and press Convert.

   ![The question the editor asks](../img/convert.png)

4. Read the list of what was left out, then save the new map. Your Tiberian Dawn file stays as it is.

![A converted map: Tiberian Dawn's buildings in the editor, for Red Alert](../img/converted.png)

## What comes across
| Comes across | Doesn't |
|---|---|
| Ground, trees, Tiberium, walls, craters | Things the mod has no type for |
| Buildings, units, infantry | How far the player can build |
| Waypoints, houses, the rebuild list | Triggers that Tiberian Dawn would never set off |
| Name and briefing | |
| Teams and [triggers](../editing/triggers.md) | |

**Play a converted mission through before you share it.** Its triggers do what they did in Tiberian Dawn, but Red Alert's
teams fight in their own way: one with an attack order keeps attacking, where Tiberian Dawn's stops after a time.

**A mission becomes co-op** in one step after that: [Co-op missions](co-op-missions.md#from-a-single-player-mission).

**In a tight base, a building may move a cell or be left out**, as some of the mod's buildings take more room than Tiberian
Dawn's. Construction yards and superweapon buildings go in first. The list names each one left out and where it stood.

## Where it goes
A converted map sits in the middle of the new one. If you mean to add more maps to it, tick **Put it in the top left corner**:
[Several maps in one](several-maps-in-one.md).

## The game's own missions
The missions that come with the game are inside its archives, not loose files. Convert them for your own use, but what you make
from them holds EA's work: check what you may share before you share it.

## How it was verified
- **The conversion:** the editor's tests convert a map with one of everything and compare the results cell by cell. It has also
  been run over all of the game's own Tiberian Dawn missions.
- **Teams and triggers:** the tests convert 81 of the game's missions and compare each with the same mission in Tiberian
  Factions, which has its own converter. They match.
- **The pictures:** from a small map made for this page, converted with the editor.
