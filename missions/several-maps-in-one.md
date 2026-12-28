---
title: Several maps in one
description: Putting another map into the open one, side by side or laid over each other where they show the same place. Experimental.
tags: [stitch, join, merge, add map, experimental]
holds_for: editor 0.9.0
status: working
unproven: [a joined map played in the game]
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Several maps in one

## When you need this
You want one big mission made of two or three smaller ones.

> [!WARNING]
> This is new and has been tried on few maps. Save often and look the result over.

## How
1. Open the first map. If it is a Tiberian Dawn one, tick **Put it in the top left corner** when
   [converting](converting-tiberian-dawn.md), or there is no room beside it.
2. Press **Add map…** and choose the next: a Red Alert or a Tiberian Dawn map, of the same theatre.

   ![The Add map window, with a place where the two maps meet](../img/add-map.png)

3. The editor looks for a place where the two **meet** and suggests it. Change X and Y or press a corner's button to put it
   somewhere else.
4. Press Add, and read what was left out.

   ![What was left out](../img/add-map-done.png)

5. Repeat for more. The result can be 126 x 126 cells.

**Need more room?** With a mod that supports larger maps, start with **New…** and a size over 126, then add every map to
that one, up to 254 x 254. An open map never becomes a larger kind by itself.

Undo takes a whole map out again.

## Where two maps meet
| The editor finds | It suggests |
|---|---|
| Ground that both maps show | Laying one over the other, so the ground fits |
| The same landmark, once in each: a Temple of Nod, an Advanced Communications Center, or one of Red Alert's superweapon buildings | Laying one over the other at that building |
| Neither | The first free place beside the open map |

Here is a river in two halves that overlap, before and after:

![The northern half](../img/join-before.png)

![Both halves, joined into one river](../img/join-after.png)

If you know two maps belong together and the editor doesn't see it, **start from the other one**. The first may have lost the
building they meet at.

## A real one
The last GDI mission of Tiberian Dawn comes in three versions, `SCG15EA`, `SCG15EB` and `SCG15EC`. They are one battlefield seen
from three sides, with the Temple in the middle. Added in that order, they make one map of 105 x 110 cells.

## What to know
- **Where maps overlap, the added one wins:** ground, buildings, units and trees. Add the one you want to keep last.
- **Only its playable area comes in.** The open map's playable area grows to hold it.
- **Triggers and teams don't come in.** The open map keeps its own, with its name, briefing and settings.
- **Waypoints** keep their numbers where those are free. The rest get new ones, and the list says which. 0 to 7 of a
  single-player mission always get new ones, as those are the players' starts here. Set the starts
  yourself.
- **One house rebuilds its base in a map.** An added base joins the list if it belongs to the same house.
- **Edges aren't blended.** Unless the maps share their ground, rivers, roads and cliffs stop where they meet. Join them by hand,
  or hide the seam with trees.

## How it was verified
The editor's tests join small maps side by side, over shared ground and at a landmark, and undo each. The three GDI missions were
joined in two different orders with the same result, and checked by the editor. The pictures are from a map made for this page.
