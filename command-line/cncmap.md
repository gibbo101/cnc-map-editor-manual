---
title: The command line
description: "What cncmap does: describe, check, draw, make, convert and join maps without the window."
tags: [command line, cncmap, scripts, render, validate, Windows, PowerShell]
holds_for: editor 0.9.0
status: working
unproven: [the PowerShell commands on a real Windows PC]
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# The command line

## When you need this
You want to check or draw many maps at once, or make maps from a script.

`cncmap` comes in the same folder as the editor. From source, write `dotnet run --project MobiusCli --` instead of `cncmap`.

## The commands
| Command | What it does |
|---|---|
| `cncmap info <map>` | Describes a map: game, theatre, size, counts, and what it doesn't know |
| `cncmap validate <map>` | Says what would be lost or is wrong. Its exit code is 0 when nothing is |
| `cncmap render <map> <picture.png>` | Draws it. `--scale 0.25` sets the size, `--bounds-only` leaves out the edge |
| `cncmap save <map> <new map>` | Reads and writes it |
| `cncmap new <map>` | Makes an empty one. `--theater Snow`, `--grid 256` with a mod for larger maps |
| `cncmap edit <map> --out <new map> …` | Places and removes things: [Placing by command](placing-by-command.md) |
| `cncmap expand-mission <map> <file.json> --out <new map>` | Writes triggers and teams: [Missions from patterns](mission-patterns.md) |
| `cncmap convert-td <map> --out <new map>` | [Converts a Tiberian Dawn map](../missions/converting-tiberian-dawn.md). `--side GDI` or `Nod`, `--at x,y` for the corner |
| `cncmap stitch <map> <other map> --out <new map>` | [Puts a map into another](../missions/several-maps-in-one.md). Experimental. Without `--at x,y` it looks for where they meet |
| `cncmap mods` | Lists the mods it finds |

**It never writes over the map it reads.** The result always goes to a file you name.

## Options for all of them
| Option | What it means |
|---|---|
| `--mod <folder>` | Load a mod. Repeat it for more; the last wins, as in the game |
| `--game-type TD` | The map is a Tiberian Dawn one. Red Alert is assumed |
| `--game <folder>` | Where the game is, if it isn't found by itself |

## An example
Draw every map in a folder:

```bash
for map in *.mpr; do cncmap render "$map" "${map%.mpr}.png" --scale 0.125 --bounds-only; done
```

The examples in this manual are for a Linux shell.

## On Windows
Open PowerShell in the editor's folder and write `.\cncmap.exe` instead of `cncmap`.

- **Put quotes round anything with a comma in it.** PowerShell takes `1,1` for two things, so the command fails. Write `"1,1"`.
- **Write a command on one line.** The `\` at a line's end in the examples is for Linux.

```powershell
.\cncmap.exe convert-td SCG01EA.INI --out gdi1.mpr --side GDI --at "1,1" --mod "C:\path\to\your-mod"
.\cncmap.exe edit in.ini --out out.ini --place-unit "2TNK@40,52:house=USSR,facing=64" --set-waypoint "20@45,45"
```

Draw every map in a folder:

```powershell
Get-ChildItem *.mpr | ForEach-Object { .\cncmap.exe render $_.FullName "$($_.BaseName).png" --scale 0.125 --bounds-only }
```

## How it was verified
The editor's tests run each command and check what it writes. The Linux commands on this page were run as written.
The PowerShell ones follow PowerShell's rules for arguments and haven't been run on a Windows PC yet.
