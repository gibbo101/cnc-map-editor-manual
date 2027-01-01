---
title: Buildings, units and infantry
description: Placing, moving and changing objects, what each property means, and making a base the computer rebuilds.
tags: [buildings, units, infantry, properties, base, house]
holds_for: editor 0.10.2
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Buildings, units and infantry

## When you need this
You want something standing on the map when the game starts.

## Placing
1. Choose the **House** at the top. It owns what you place next.
2. Choose the object on the Buildings, Units or Infantry tab, or [search](the-window.md#finding-things) for it.
3. Click the map. The box shows the cells it will take.

![Placing a Tesla Coil for the USSR](../img/placing-a-building.png)

The lists are grouped by side. A mod's types are among them, in the group of the side that owns them. Five soldiers fit
in one cell, and the place in the cell you click is the one they take. Aircraft aren't offered, as the game doesn't
support them on a map.

**A house isn't a side.** Red Alert's houses are countries, such as Greece and USSR. With Tiberian Factions, the list
shows the mod's name first and the house's own in brackets: `Nod (BadGuy)`.

## Moving and changing
With no brush chosen, click an object to select it. Hold the button and drag to move it. "Can't move there." means
something is in the way or it is the edge of the map. Press **Delete** to remove the selected object.

![A refinery's properties on the right](../img/properties.png)

| Property | For | What it means |
|---|---|---|
| Type | Units, infantry | What it is. Change it and everything else stays as it was. A unit is offered others that move as it does: vehicles, or ships |
| House | All | The owner |
| Strength | All | Health, from 1 to 256. 256 is full |
| Direction | Units, infantry, buildings with a turret | The way it faces |
| Order | Units, infantry | What it does at the start, such as Guard or Hunt |
| Trigger | All | The [trigger](triggers.md) tied to this object. Only those that fit it are offered |
| Base priority | Buildings | Its place in the list of what the computer rebuilds |
| Prebuilt | Buildings with a priority | Off: it isn't there at the start, and the computer builds it when it can |
| Sellable, Rebuild | Buildings, Red Alert only | Whether the computer may sell it, and whether it repairs it and puts it back when it is destroyed. [What that takes](#what-sellable-and-rebuild-take) |

## A base the computer rebuilds
One house in a map can rebuild its base in order. Choose it as **Base player** in [Settings](map-settings.md). Then give its
buildings a base priority: 0 is built first. It needs a construction yard, money, and a trigger with the action
"Production begins…" for that house: [the computer builds nothing until told to](triggers.md#triggers-to-copy).

## What Sellable and Rebuild take
Two more settings decide whether the computer acts on them, both in [Settings](map-settings.md):

- **Repairing and selling:** the house's **IQ** has to be 3 or more. It is 0 in a new map.
- **Putting a destroyed building back:** the house has to be the map's **Base player**.

## Limits
A Red Alert map holds up to 500 buildings, 500 units, 500 soldiers and 100 ships. The editor refuses to save more.

## How it was verified
The editor's tests place, move and change each kind, undo it, save, and read the file back. What each property does in
the game was read in the game's released source (`BUILDING.CPP`), not tried one by one.
