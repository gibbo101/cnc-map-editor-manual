---
title: When something goes wrong
description: Messages the editor shows and what to do, and maps that don’t show up or look wrong in the game.
tags: [troubleshooting, errors, problems]
holds_for: editor 0.9.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# When something goes wrong

## When you need this
The editor won't do what you want, or the game won't show the map.

## In the editor
| You see | Do this |
|---|---|
| "Game install not found" | **Game and mods…**, then Browse… to the folder named `CnCRemastered` |
| Two mods can't be used together | They define the same thing. Untick one |
| Something is drawn as a grey box | No ticked mod has its picture. A mod may keep its art in a second mod: for Tiberian Factions, tick **Tiberian Sun HD Assets** too |
| A unit of your mod isn't listed | Is the mod ticked, with a ★? If it has no ★, it doesn't [tell the editor its types](for-mod-authors/mapeditor-json.md) |
| A piece of ground isn't listed | It has no art on this map's [theatre](editing/ground-and-trees.md#why-a-piece-isnt-there) |
| Cell trig. is empty | [No trigger yet](editing/waypoints-and-cell-triggers.md#cell-triggers) has an event a cell can set off |
| "Save failed: …" | The rest of the line says why. [What a map needs](editing/saving-and-playing.md#what-a-map-needs) |
| "… is a Tiberian Dawn map" | [Convert it](missions/converting-tiberian-dawn.md), or choose Tiberian Dawn under Game and mods… |
| "No loaded mod adds Tiberian Dawn's … theatre" | Tick a mod that has it, in a version that has it |
| "… load note(s)" | Something in the file was unknown or changed on opening. What is unknown is kept |

![What the editor says when no ticked mod has the theatre](img/convert-refused.png)

## In the game
| You see | Do this |
|---|---|
| The map isn't on the Custom tab | Is it `.mpr`, in [the right folder](editing/saving-and-playing.md#where-to-save), with its `.json` and `.tga`? |
| Buildings or units are missing | Was the mod that has them ticked in the game? |
| The computer builds nothing | It needs a trigger with ["Production begins…"](editing/triggers.md#triggers-to-copy) |
| The mission never ends | It needs a trigger that wins it and one that loses it |
| A co-op mission won't start | It needs a person for each of its players, and no computer players |
| The lobby shows more seats than your map has starts | The game counts every waypoint as a seat, up to 8. Leave the extra seats empty, or on a skirmish map take the other waypoints away |

## Ask or report
Open an [issue](https://github.com/gibbo101/cnc-map-editor/issues). Say what you did, what you saw, the editor's version, which
is in the window's title, and your mods. Add the map if you can.

## How it was verified
The messages are the editor's own, from its source and its tests.
