---
title: Waypoints and cell triggers
description: Numbered places on the map that players, teams and triggers use, and cells that set off a trigger when something enters them.
tags: [waypoints, cell triggers, player start, Home]
holds_for: editor 0.9.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Waypoints and cell triggers

## When you need this
A player must start somewhere, a team must go somewhere, or something must happen when a unit crosses a line.

## Waypoints
A waypoint is a numbered place. Each number is in one cell at a time: placing it again moves it.

![Waypoints 1, 2 and Home on a map, with their names showing](../img/waypoints.png)

| Waypoint | What it is for |
|---|---|
| 0 to 7 (P0 to P7 on a lobby map) | Where players 1 to 8 start. On a single-player map they are ordinary numbers |
| 8 to 97 | Yours to use for [teams](teams.md) and triggers |
| Home | Where the view starts in a single-player mission |
| Reinf. | Where aircraft bring reinforcements down |
| Special | The game sets it itself, for a paradrop |

Those are Red Alert's. Tiberian Dawn has 0 to 24, Home, Reinf. and Flare.

Choose any waypoint on the tab and the names of all of them show on the map.

## Cell triggers
A cell trigger ties a cell to a [trigger](triggers.md). When a unit enters the cell, the trigger's event happens.

![A line of cell triggers named amb across the units' way](../img/cell-triggers.png)

1. In **Triggers…**, make a trigger with an event that a cell can set off, such as **Entered by…**, and choose the
   house whose units count.
2. On the **Cell trig.** tab, choose it. Only triggers with such an event are listed. An empty list means there are none
   yet.
3. Click or drag over the cells. A cell holds one trigger, and one that has a trigger already is left alone.

Lay a line right across the path, or units walk round it.

## How it was verified
The editor's tests place, move and erase both, and check that the names are drawn at every zoom. The pictures are from a
map made for this page.
