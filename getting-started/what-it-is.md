---
title: What the map editor is
description: What C&C Map Editor makes, which games, mods and systems it works with, and how it compares with the other editors.
tags: [maps, editor, mods, Linux, Windows]
holds_for: editor 0.9.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# What the map editor is

## When you need this
You want to make or change a map or mission for the Command & Conquer Remastered Collection, and want to know whether
this editor suits it.

## What it makes
- **Red Alert** maps and missions, up to 126 x 126 playable cells. With a mod that supports larger maps, up to
  254 x 254.
- **Tiberian Dawn** maps and missions, up to 126 x 126.
- **Co-op missions** for a mod that plays them, such as Tiberian Factions: [Co-op missions](../missions/co-op-missions.md).
- **Red Alert maps out of Tiberian Dawn ones**: [Converting a Tiberian Dawn map](../missions/converting-tiberian-dawn.md).

## What sets it apart
- **It learns a mod's units and buildings from the mod.** A mod that ships a `mapeditor.json` has its own types in the
  editor's lists, with their own art. Nothing about any one mod is built into the editor:
  [Teaching the editor your mod](../for-mod-authors/mapeditor-json.md).
- **It keeps what it doesn't know.** A map made for a mod you haven't loaded opens, and what the editor can't show is
  written back when you save.
- **It runs on Linux and Windows**, and has a [command line](../command-line/cncmap.md) for scripts.

## What it comes from
The part that reads, writes and draws maps comes from Nyerguds' Mobius Map Editor, which in turn comes from the editor
source EA released. The window is new. It is free software under the GPL v3, and its source is
[on GitHub](https://github.com/gibbo101/cnc-map-editor).

If you make maps for the game without mods on Windows, Mobius is the older and better tried choice.

## How it was verified
- **Saving:** the editor's tests save all 230 of Red Alert's official maps and compare them with what Mobius writes, byte
  for byte. The same is done for 31 maps of Tiberian Factions.
- **Windows:** the editor made, converted, joined and saved maps on a Windows 11 PC, and the command line wrote the same files
  as on Linux.
- **Drawing:** tests compare its picture of a map with Mobius's, pixel by pixel.
- **Unknown types:** a test opens a mod's map without the mod, saves it and looks for what was lost.
