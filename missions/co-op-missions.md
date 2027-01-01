---
title: Co-op missions
description: "Making a mission that two or more players win or lose together: seats, starts, bases, factions, winning and testing."
tags: [co-op, multiplayer, missions, Tiberian Factions, LAN]
holds_for: editor 0.10.3
status: working
unproven: [a mission made from scratch in this editor played by two people]
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Co-op missions

## When you need this
You want a mission that friends play together against the computer.

You need a mod that plays such missions. **Tiberian Factions** does, from the version whose LAN lobby has a Co-op tab. The
names of units below are its own.

## How one works
A co-op mission is a Red Alert map with triggers and teams, as in the campaign. Each player is a house of their own,
**Multi1**, **Multi2** and so on, and they win or lose as one. It is started from the LAN lobby.

## Seats
In **Settings…**, on the **Co-op** tab, tick **Co-op mission**, set the number of players, and pick the side each plays or
leave it to them.

![The Co-op tab](../img/settings-co-op.png)

Then give each player what they need:

1. **A start.** [Waypoint](../editing/waypoints-and-cell-triggers.md) 0 is player 1's, waypoint 1 is player 2's, and so on.
2. **Something to begin with.** Nobody gets an MCV by itself. Place a base, units or an MCV for each player's house, or send
   it with a trigger.
3. **Money and technology.** Under Houses, set Credits, in hundreds, and Tech level for Multi1, Multi2 and the rest. A tech
   level the map sets wins over the lobby's.

## From a single-player mission
When the map has a single player with forces of their own, the Co-op tab offers to give player 1 all of it: units, buildings,
teams, triggers, the win and the loss. Every player gets that house's credits, tech level, edge and allies, and a start beside
the single player's. Undo takes it back in one step.

A mission's own teams may use waypoints 0, 1 and so on for their routes, which are the players' starts here. The editor gives
those points other numbers, so you can move the starts without moving a route. Version 0.10.0 doesn't: leave them where they
are there.

Then share it out:

1. Change the owner of what the other players should have. To change everything one house has, see
   [Change a house to another](../editing/map-settings.md#change-a-house-to-another).
2. For each of them, add a trigger with the event "All Destroyed..." for their house and the action "Loser is...".

## Which construction yard
In Tiberian Factions, each side has its own construction yard, and it decides what the player can build. The same goes for
these:

| Side | Construction yard | MCV | Helipad | War factory |
|---|---|---|---|---|
| Allies | `AFACT` | `AMCV` | `AHPAD` | `AWEAP` |
| Soviet | `SFACT` | `SMCV` | `SHPAD` | `SWEAP` |
| GDI | `TDGFACT` | `TDGMCV` | `TDGHPAD` | |
| Nod | `TDNFACT` | `TDNMCV` | `TDNHPAD` | |

## The enemy
Give each enemy house its own Credits, leave the players out of its allies, and start its factories with a trigger:
["Production begins…"](../editing/triggers.md#triggers-to-copy).

In Tiberian Dawn's own missions the computer is paid up to 28 times what a player gets for the same Tiberium, as far as its silos
can hold it. Tiberian Factions pays both alike unless you say otherwise:

1. Under **Settings… > Houses**, choose the enemy's house.
2. Tick **Harvests pay far more, as in Tiberian Dawn**. Do it for each enemy house that should have it.

It works only for a house the computer plays, in missions and co-op, and it needs a refinery and a harvester. If the box isn't
there, your version of the mod doesn't have this yet. More Credits help then. They are in hundreds: 1000 gives it 100,000.

## Winning and losing
**The mission ends only by its triggers.** Losing every building doesn't end it. It needs one trigger with the action "Winner
is…" and one with "Loser is…".

After each save, the status line says if a player has no start, or if no trigger wins or loses the mission.

## Taking things away
On the [Rules tab](../editing/map-settings.md#rules), `TechLevel=-1` stops one thing being built.

## Playing it
Save it as `.mpr` in [the folder the editor suggests](../editing/saving-and-playing.md#where-to-save). In the game, host a LAN
game and pick the map on the **Custom** tab. It starts only when every player it is made for is there and no computer player is in the lobby, so testing
takes as many people as it has players.

**The lobby can show more seats than that.** The game counts every waypoint on your own map as a seat, up to 8. Leave the extra
seats empty.

## How it was verified
The editor's tests make a co-op mission in the Settings window, save it, read it back, and check each warning. What the mod
does with it was read in the mod's own source. The seats the lobby shows were seen with a map for three
players, and how it counts them was read in the game's own program.
