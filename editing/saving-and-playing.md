---
title: Saving and playing
description: Where to save so the game finds a map, what a map needs before it can be saved, the files the editor writes, and backups.
tags: [save, open, custom maps, mpr, ini, backup, validation]
holds_for: editor 0.9.0
status: working
unproven: [a single-player mission made here started in the game]
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Saving and playing

## When you need this
You want the map in the game, or the editor won't save it.

## Where to save
Keep the folder the editor suggests:

| System | Folder |
|---|---|
| Windows | `Documents\CnCRemastered\Local_Custom_Maps\Red_Alert` |
| Linux | The same folder inside the game's Proton files, under `steamapps/compatdata/1213210/pfx/drive_c/users/steamuser/` |

Tiberian Dawn's is `Tiberian_Dawn` beside it. In the lobby, your maps are on the **Custom** tab.

## The files
| File | What it is |
|---|---|
| `.mpr` | A Red Alert map for the lobby |
| `.ini` | A Red Alert single-player mission, or a Tiberian Dawn map |
| `.bin` | A Tiberian Dawn map's ground. It belongs with the `.ini` |
| `.json`, `.tga` | The name, size and picture the lobby shows |
| `.bak` | [Your backup](#backups) |

**They belong together.** Give a map to someone with all its files, or the lobby won't list it.

## What a map needs
| Kind of map | It needs |
|---|---|
| For the lobby | Two or more player starts, inside the playable area |
| Single-player | The Home waypoint, inside the playable area |
| Co-op | A start for each player: [Co-op missions](../missions/co-op-missions.md) |

If something is missing, or the map holds more than the game can, the status line says "Save failed" with the reason, and
nothing is written.

The kind is set by **Single-player mission** in [Settings](map-settings.md#scenario).

## Backups
**Save writes over the file you opened.** The first time you save a map in a session, the editor keeps what the file held as
`.bak` beside it. To go back, delete the new file and take `.bak` off the old one's name.
A Tiberian Dawn map is two files, `.ini` and `.bin`, so do it for both.

The editor asks before it drops a map with unsaved changes.

![The question about unsaved changes](../img/unsaved.png)

## Opening
Open… takes `.mpr` and `.ini`. If a note about the map appears in the status line, something in the file was unknown or was
changed on the way in. What the editor doesn't know is kept and saved again.

A map for the other game can't be opened as it is. A Tiberian Dawn one can be
[converted](../missions/converting-tiberian-dawn.md). To edit it as it is, choose that game under Game and mods….

## How it was verified
The editor's tests save and reopen maps of both games, check the refusals and the backup, and compare saved files with the
older editor's.
