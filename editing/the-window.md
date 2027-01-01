---
title: The window and its controls
description: What each part of the editor’s window does, the mouse, the keys, zooming, the search box and the status line.
tags: [window, mouse, keyboard, zoom, search, undo]
holds_for: editor 0.10.2
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# The window and its controls

## When you need this
You want to know what a button does, or how to do something quickly.

![The editor with a map open](../img/window.png)

- **Top:** the buttons, then the House that new objects belong to, the Eraser and the map's name.
- **Left:** a search box, nine tabs and what the chosen tab offers.
- **Middle:** the map. The blue-green line is the edge of the playable area.
- **Right:** the properties of what you selected. It is empty when nothing is.
- **Bottom:** the status line. It names the cell under the pointer and what is there, and it is where messages appear.

## The buttons
| Button | What it does |
|---|---|
| Game and mods… | The game folder, which game, and which mods: [Installing and starting](../getting-started/installing.md) |
| New…, Open…, Save, Save as… | [Saving and playing](saving-and-playing.md) |
| Add map… | Puts another map into this one: [Several maps in one](../missions/several-maps-in-one.md) |
| −, + | Zoom |
| Undo, Redo | Every change can be undone, dialogs included |
| Settings… | [Map settings](map-settings.md) |
| Triggers…, Teams… | [Triggers](triggers.md), [Teams](teams.md) |
| House | Whose the next building, unit or soldier is |
| Eraser | [Erasing](#erasing) |

## The mouse
| Do this | With a brush chosen | With no brush |
|---|---|---|
| Left click | Places it | Selects the object there |
| Hold left and drag | Places it all along the way | Moves the object |
| Right click | Puts the brush away | Deselects |
| Wheel | Zooms | Zooms |

A **brush** is whatever you chose on the left. Its shape follows the pointer, so you see what will be placed before you
click.

## The keys
| Key | What it does |
|---|---|
| W A S D, or the arrow keys | Move the view |
| Ctrl+Z | Undo |
| Ctrl+Y, or Ctrl+Shift+Z | Redo |
| Ctrl+S | Save |
| Delete | Removes the selected object |

The keys that move the view don't work while you type in the search box or have just chosen from a list. Click the map and they
work again. Right-click first if you have something chosen, or the click places it.

**Undo after dragging:** ground, overlay, craters and cell triggers come off as one step. Buildings, units, infantry and trees
come off one by one. A waypoint is placed by a click only.

## Finding things
Type in the search box to narrow every tab at once. It looks in names and in the game's own short names, so `tesla` and
`tsla` both find the Tesla Coil. Clear the box to see everything again.

![Searching for "tesla" on the Buildings tab](../img/search.png)

## Erasing
Press **Eraser**, then click or drag. It removes the top thing at the pointer, whichever tab is open: a building, a unit, a
soldier, a tree, then walls or ore, then a crater. The red box shows what will go. Press Eraser again, or the right mouse
button, to stop.

- **One object:** click it with no brush chosen and press **Delete**.
- **The ground stays.** To clear ground, paint with `clear1`, or press Eraser while a piece of ground is chosen.
- **Cell triggers and waypoints** go only while their tab is open. There they go first.

![The eraser over a Tesla Coil](../img/eraser.png)

## How it was verified
The editor's window tests press these buttons and keys and check the map afterwards. The pictures are from the editor
itself.
