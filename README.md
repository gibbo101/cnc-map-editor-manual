---
title: C&C Map Editor manual
description: How to make maps, missions and co-op missions for C&C Remastered with C&C Map Editor, on Windows and Linux.
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# C&C Map Editor manual

C&C Map Editor makes maps and missions for the Command & Conquer Remastered Collection: Red Alert and Tiberian Dawn, on Windows
and Linux, with the buildings and units of the mods you use.

![The editor with a map open](img/window.png)

- **New here?** [Installing and starting](getting-started/installing.md), then [Your first map](getting-started/your-first-map.md)
- **Making a co-op mission?** [Co-op missions](missions/co-op-missions.md)
- **Have a mod?** [Teaching the editor your mod](for-mod-authors/mapeditor-json.md)
- **Stuck?** [When something goes wrong](troubleshooting.md)

## Download
| System | Download |
|---|---|
| Windows 10 or later, 64-bit | [cnc-map-editor-windows-x64.zip](https://github.com/gibbo101/cnc-map-editor/releases/latest/download/cnc-map-editor-windows-x64.zip) |
| Linux, 64-bit | [cnc-map-editor-linux-x64.tar.gz](https://github.com/gibbo101/cnc-map-editor/releases/latest/download/cnc-map-editor-linux-x64.tar.gz) |

[Installing and starting](getting-started/installing.md) has the rest.

For making a mod, and for how the game itself works, see the
[Red Alert Remastered Modding Field Manual](https://gibbo101.github.io/remastered-modding-field-manual/).

> [!IMPORTANT]
> **AI tooling, and using what's here**
>
> This manual is written and kept up to date with an AI assistant (Anthropic's Claude), from the editor's source, its tests and
> the editor itself. Mistakes can get through. If something is wrong, please
> [say so](CONTRIBUTING.md).
>
> Everything here is provided as-is, with no warranty. Keep copies of your maps.

## How to read a page
- **"holds_for"**, at the top, names the editor's version the page was checked against.
- **"unproven"** lists what hasn't been seen to work yet. [Still open](still-open.md) has them all.
- **"How it was verified"**, at the end, says what the page rests on.

## Pages

### Getting started
- [What the map editor is](getting-started/what-it-is.md)
- [Installing and starting](getting-started/installing.md)
- [Your first map](getting-started/your-first-map.md)

### Editing
- [The window and its controls](editing/the-window.md)
- [Ground, trees, walls and ore](editing/ground-and-trees.md)
- [Buildings, units and infantry](editing/buildings-and-units.md)
- [Waypoints and cell triggers](editing/waypoints-and-cell-triggers.md)
- [Map settings](editing/map-settings.md)
- [Triggers](editing/triggers.md)
- [Teams](editing/teams.md)
- [Saving and playing](editing/saving-and-playing.md)

### Missions
- [Co-op missions](missions/co-op-missions.md)
- [Converting a Tiberian Dawn map](missions/converting-tiberian-dawn.md)
- [Several maps in one](missions/several-maps-in-one.md)

### For mod authors
- [Teaching the editor your mod](for-mod-authors/mapeditor-json.md)

### Command line
- [The command line](command-line/cncmap.md)
- [Placing by command](command-line/placing-by-command.md)
- [Missions from patterns](command-line/mission-patterns.md)

### Help
- [When something goes wrong](troubleshooting.md)
- [Still open](still-open.md)
- [Contributing](CONTRIBUTING.md)

## Licence
The text and pictures are licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use them as you like, as long as
you credit the C&C Map Editor manual. The editor itself is under the GPL v3. The game's art in the pictures, and Command &
Conquer, belong to Electronic Arts.
