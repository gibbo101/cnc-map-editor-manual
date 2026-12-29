---
title: Placing by command
description: The operations of cncmap edit, for placing and removing ground, objects and waypoints from a script.
tags: [command line, edit, place, script]
holds_for: editor 0.9.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Placing by command

## When you need this
A script should put things on a map, or you want the same change on many.

```bash
cncmap edit in.ini --out out.ini \
  --place-building TSLA@40,48:house=USSR,base=0,sellable=yes \
  --place-unit 2TNK@40,52:house=USSR,facing=64,order=Hunt \
  --place-infantry E1@42,52:house=USSR,pos=TopLeft \
  --set-waypoint 20@45,45
```

This is for a Linux shell. In Windows PowerShell, write it on one line, with quotes round each value that has a comma:
[On Windows](cncmap.md#on-windows).

The operations run in the order given. **If one can't be done, nothing is written**, and it says why: an unknown name, a cell that
is taken, or a map that breaks the game's rules.

## The operations
| Operation | What it does |
|---|---|
| `--place <tile>@<x>,<y>`, `--erase <x>,<y>` | Ground; erasing clears one cell |
| `--place-overlay <name>@<x>,<y>`, `--erase-overlay <x>,<y>` | Walls, ore and other overlay |
| `--place-building <type>@<x>,<y>`, `--erase-building <x>,<y>` | Buildings |
| `--place-unit <type>@<x>,<y>`, `--erase-unit <x>,<y>` | Vehicles and ships |
| `--place-infantry <type>@<x>,<y>`, `--erase-infantry <x>,<y>` | One soldier; erasing takes all in the cell, or one with `:pos=` |
| `--place-terrain <type>@<x>,<y>`, `--erase-terrain <x>,<y>` | Trees and rocks |
| `--set-waypoint <n>@<x>,<y>`, `--clear-waypoint <n>` | `<n>` is a number, or `Home`, `Reinf`, `Special`, and in Tiberian Dawn `Flare` |

## Properties
Put them after the place: a colon, then `name=value`, with commas between.

| Property | For | Value | Without it |
|---|---|---|---|
| `house` | Buildings, units, infantry | A house, such as `USSR` | The map's first: Spain, or GoodGuy in Tiberian Dawn |
| `strength` | Buildings, units, infantry | 1 to 256 | 256, full |
| `facing` | Units, infantry, buildings with a turret | 0 is north, 64 east, 128 south, 192 west; or a name, such as `SouthWest` | North |
| `order` | Units, infantry | Such as `Hunt` or `"Area Guard"` | What the type does by itself |
| `trigger` | Buildings, units, infantry; trees in Tiberian Dawn | A trigger in the map that fits | None |
| `pos` | Infantry | `Center`, `TopLeft`, `TopRight`, `BottomLeft`, `BottomRight` | The first free one |
| `base` | Buildings | Place in the rebuild list, from 0 | Not in it |
| `prebuilt` | Buildings with a `base` | `no` if it isn't there at the start | `yes` |
| `sellable`, `rebuild` | Buildings, Red Alert | `yes` or `no` | `no` |

What they mean in the game: [Buildings, units and infantry](../editing/buildings-and-units.md#moving-and-changing).

## How it was verified
The editor's tests run every operation and property, wrong ones too. The example was run as written on an empty map.
