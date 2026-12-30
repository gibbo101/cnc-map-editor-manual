---
title: Installing and starting
description: Getting the editor, starting it on Windows and Linux, and telling it where the game and your mods are.
tags: [install, Windows, Linux, Steam, mods]
holds_for: editor 0.10.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Installing and starting

## When you need this
You want the editor running on your computer.

## What you need
| You need | Notes |
|---|---|
| Command & Conquer Remastered Collection on Steam | The editor reads the game's art from your copy and holds none of its own |
| 64-bit Windows 10 or later, or 64-bit Linux | Nothing else to install: the download brings what it needs |
| The mod you make maps for, if any | From the Workshop, or as a folder |

## Get it
| System | Download |
|---|---|
| Windows 10 or later, 64-bit | [cnc-map-editor-windows-x64.zip](https://github.com/gibbo101/cnc-map-editor/releases/latest/download/cnc-map-editor-windows-x64.zip) |
| Linux, 64-bit | [cnc-map-editor-linux-x64.tar.gz](https://github.com/gibbo101/cnc-map-editor/releases/latest/download/cnc-map-editor-linux-x64.tar.gz) |

- **Windows:** unpack the zip anywhere and run `cncmap-editor.exe`. Windows may warn that it doesn't know the program.
  Choose More info, then Run anyway.
- **Linux:** unpack the `.tar.gz` anywhere and run `./cncmap-editor`.

## Updating
The editor asks GitHub for a newer version as it starts, and says so in a line under the buttons when there is one. **Check for
updates** asks at any time, and has the tick box that switches off the asking at the start. The check sends nothing about you or
your maps, and nothing installs by itself.

1. Press **Download** in the Updates window. Your browser gets the file.
2. Close the editor. Move out any maps you saved inside its folder, then delete the folder.
3. Unpack the new version and use that. Your choice of game and mods is kept.

What changed in each version is on the [releases page](https://github.com/gibbo101/cnc-map-editor/releases).

## From source
Install the .NET 8 SDK, get the source from [GitHub](https://github.com/gibbo101/cnc-map-editor), and run
this in its folder.

```bash
dotnet run --project MobiusEditor.App
```

## The first start
The editor asks for the game and your mods.

![The Game and mods window, with a mod ticked](../img/game-and-mods.png)

1. **Game folder:** the editor finds a Steam install by itself. If it doesn't, press Browse… and choose the folder
   named `CnCRemastered`.
2. **Maps for:** Red Alert or Tiberian Dawn.
3. **Mods:** tick the mods your map is for. A mod with a ★ brings its own buildings and units into the editor. The rest
   only change how things look, if they change art at all.
4. Press OK. Loading takes some seconds.

The answer is kept for next time. **Game and mods…** changes it. A mod you have as a folder somewhere else goes in with
**Add a mod folder…**.

Two mods that define the same building or unit can't be used together, for example two versions of one mod. The editor
says which, and you untick one.

## Where the choice is kept
| System | File |
|---|---|
| Windows | `%APPDATA%\cncmap-editor\settings.json` |
| Linux | `~/.config/cncmap-editor/settings.json` |

Delete it to be asked again.

## How it was verified
- **The first start:** done in the editor on Linux, with a new user's empty settings, a Steam library holding the game
  and three Workshop mods. It found all of them, and the picture above is from that run.
- **The download packages:** both built and started on Linux, the Windows one in Wine.
- **Windows:** used on a Windows 11 PC, with Steam and the game on different drives. The editor found the game and the mods
  by itself. Windows' warning came up once, at the first start.
- **The kept file and the mods that clash:** the editor's tests.
