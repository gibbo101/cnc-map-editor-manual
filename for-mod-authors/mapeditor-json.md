---
title: Teaching the editor your mod
description: A mapeditor.json beside your mod’s ccmod.json puts your buildings, units and theatres into the editor. What to write first, and how to test it.
tags: [mod authors, mapeditor.json, manifest, types]
holds_for: editor 0.10.3
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Teaching the editor your mod

## When you need this
Your mod adds buildings, units, infantry, terrain, walls or theatres to the game, and map makers should be able to use them.

A mod that only changes numbers or pictures of things the game already has needs none of this.

## How it works
The game's types are numbered in its DLL. The editor can't read yours, so you list them in a file named `mapeditor.json`, beside
`ccmod.json` in your mod's folder. When someone ticks your mod, the editor reads it, takes the art from your mod, and offers
the types. In [the Game and mods window](../getting-started/installing.md#the-first-start) your mod gets a ★.

## A first one
```json
{
  "format": 1,
  "game_type": "RA",
  "buildings": [
    { "id": 91, "name": "mysilo", "display_name": "My Silo",
      "power_usage": 10, "storage": 1500, "capturable": true,
      "width": 2, "height": 1, "owner": "Greece", "flags": ["Bib"] }
  ],
  "units": [
    { "id": 24, "kind": "vehicle", "name": "mytank", "display_name": "My Tank",
      "owner": "Greece", "body_frames": ["Frames32Full"],
      "turret_frames": ["Frames32Full"], "flags": ["Armed", "Turret"] }
  ]
}
```

- **`id`** is the type's number in your DLL's list, and **`name`** the short name your DLL gives it, in small letters.
- **`display_name`** is what the editor shows. If the game has a text for it, use `text_id` instead.
- **`owner`** is a house, and decides which group it is listed in.

## Everything it can hold
Buildings, units, infantry, ground, overlays, terrain, resources, theatres, names and colours for houses, yes or no settings for a house (`house_switches`), targets for the "attack a
type" order, and maps larger than the game's own. The
[format's full description](https://github.com/gibbo101/cnc-map-editor/blob/main/docs/mapeditor-json.md) is in the editor's
source, where it stays in step with the program.

## Test it
```bash
cncmap validate some-map.mpr --mod path/to/your-mod
```

A mistake never stops the editor: it skips the entry and says so. `validate` prints each one. If a name or number is one the game
or an earlier mod already has, yours is the one skipped.

Then open the editor, tick your mod, search for the new type and place it. If it is listed with no picture, the art's name
doesn't match: see `graphics_source` in the full description.

**Many types?** Write a script that makes the file from your DLL's source, so the two can't drift apart. Tiberian Factions does.

## If your mod has no file
Maps with your types still open, and keep them when saved. The editor just can't show or place them.

## How it was verified
The example above was loaded with `cncmap validate`, with no complaints. The editor's tests cover each kind of entry and each kind
of mistake.
