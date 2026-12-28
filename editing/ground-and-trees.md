---
title: Ground, trees, walls and ore
description: The Tiles, Terrain, Overlay and Smudge tabs, how pieces of ground fit together, and why some aren’t offered on every theatre.
tags: [tiles, templates, terrain, overlay, smudge, ore, walls, theatre]
holds_for: editor 0.9.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Ground, trees, walls and ore

## When you need this
You are shaping the land.

## The four tabs
| Tab | What is on it | Good to know |
|---|---|---|
| Tiles | The ground: grass, water, shores, cliffs, rivers, roads, bridges | The numbers say how many cells it covers, such as `sh02 (5x5)` |
| Terrain | Trees and rocks | They block building and movement in the cells under the trunk |
| Overlay | Walls, fences, ore, gems, crates, and a mod's own resources | Walls join up by themselves, and ore gets thicker towards the middle of a field |
| Smudge | Craters and scorch marks | |

![A 5 x 5 piece of shore at the pointer](../img/placing-ground.png)

## Tips
- A piece of ground needn't be a full rectangle. The cells its picture leaves out stay as they were.
- **`clear1` is plain ground.** Paint with it, or use the Eraser, to take ground away.
- The game's shores, cliffs and rivers come in numbered families whose pieces fit end to end. Put one down, zoom in,
  and look for the next that continues its line.
- Drag with a small water tile to fill a lake, then put shores round it.
- The game stops at 500 trees and rocks on a map. The editor refuses to save more.

## Why a piece isn't there
The list holds only what the game can draw on the map's **theatre**. A piece with no art for it would turn to plain
ground in the game, so the editor doesn't offer it.

A mod's own theatre can have its own set. On the Tiberian Dawn theatres that Tiberian Factions adds, the ground is
Tiberian Dawn's, and its pieces start with `td`.

A map's theatre is chosen when it is made and can't be changed afterwards.

## How it was verified
The editor's tests place and erase each kind, check that walls join and ore thickens, and compare the offered tiles with
the art each theatre holds. The limit is the one the editor checks when it saves.
