---
title: Your first map
description: A small skirmish map from nothing to the game’s lobby, in ten steps.
tags: [tutorial, skirmish, new map]
holds_for: editor 0.9.0
status: working
unproven: [the finished map played in the game]
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Your first map

## When you need this
You have the editor running and want to see the whole way through once.

## The steps
1. Press **New…**. Choose a theatre, which decides the kind of ground, and a size. **Small (48 x 48)** is plenty to
   start with. Press Create.

   ![The New map window](../img/new-map.png)

2. Turn the mouse wheel to zoom in, and move the view with W, A, S and D or the arrow keys.
3. On the **Tiles** tab choose a piece of ground, such as `sh02`, a stretch of shore. It follows the pointer. Click to
   put it down. Hold the button and drag to put down more.

   ![A piece of shore at the pointer, before it is placed](../img/placing-ground.png)

4. Press the **right mouse button** to put the brush away.
5. On **Terrain**, place some trees. On **Overlay**, place ore: drag for a field.
6. On **Waypoints**, choose the first entry, player 1's start, and click where that player begins. Do the same with the
   next one for player 2. A skirmish map can't be saved with fewer than two.
7. Press **Settings…** and give the map a name. That is what the lobby shows.
8. Press **Save**. The editor suggests the folder the game reads your own maps from. Keep it, and keep the ending
   `.mpr`.
9. Start the game and open a skirmish or LAN lobby. Your map is on the **Custom** tab.
10. Something isn't right? Change it, press Ctrl+S, and pick the map again in the lobby.

Undo takes back any step: Ctrl+Z.

## Where next
- [The window and its controls](../editing/the-window.md)
- [Buildings, units and infantry](../editing/buildings-and-units.md), for enemies and bases already on the map
- [Triggers](../editing/triggers.md), to turn a map into a mission

## How it was verified
Each step was done in the editor, and its tests cover them one by one: making a map, painting, placing starts, saving,
and the refusal to save with fewer than two starts. Playing the finished map is in [Still open](../still-open.md).
