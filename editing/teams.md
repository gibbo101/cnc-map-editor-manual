---
title: Teams
description: Groups of units that a trigger sends or that the computer builds, where they come from and the orders they follow.
tags: [teams, team types, reinforcements, attack waves, orders, AI]
holds_for: editor 0.9.0
status: working
unproven: []
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Teams

## When you need this
Reinforcements should arrive, or the computer should attack.

A team is a list of units with a list of orders. A [trigger](triggers.md) sets it going.

![A team of three tanks that arrives and moves to waypoint 2](../img/teams.png)

## Making one
1. Press **Teams…**, then **Add**, and give it a name of up to 8 characters.
2. Choose the **House** it belongs to.
3. Under **Units**, choose a type and a number and press Add. A team holds up to 5 types.
4. Under **Orders**, add what it does, in order. The box beside an order takes what it needs, such as a waypoint. A
   team holds up to 20.
5. Press OK. Then make a trigger that uses it.

## How it gets on the map
| Action of the trigger | What happens |
|---|---|
| Reinforce team… | It arrives from outside the map |
| Create Team… | The house gathers it from units it has, or builds them once its [production has begun](triggers.md#triggers-to-copy) |

**Origin (waypoint)** decides where a team that arrives comes in: at the edge of the map nearest to that waypoint. Without one,
it comes from its house's [Edge](map-settings.md#houses). A team of infantry only can come out of a building or transport that
stands at the waypoint.

## The other fields
| Field | What it means |
|---|---|
| Priority | A team with a higher number can take units from one with a lower |
| Init num | Nothing: the game reads it and never uses it |
| Max allowed | The most the computer makes by itself at once. **A new team has 0, so it makes none:** set at least 1. "Create Team…" doesn't look at it |
| Autocreate | The computer may make it by itself, once a trigger has given its house "Autocreate begins…" |
| Reinforcable | It can take on new members after it has formed |
| Prebuilt | The computer builds its units ahead of time |
| Suicide | It doesn't stop until it has done its job or is dead |
| Avoid threats | It goes round dangerous areas |

## Two that work
**Reinforcements:** three tanks, origin at a waypoint near the map's edge, one order: Move to Waypoint. A trigger with
"Elapsed Time (1/10th min)…" and "Reinforce team…".

**An attack wave:** a few infantry and tanks, one order: "Attack a Type...", with **Anything** chosen beside it. A trigger with "Elapsed Time (1/10th min)…",
persistence **On each triggering**, and "Create Team…". The house needs the money and factories to make the units, and
a trigger with "Production begins…".

## Limits
60 teams in a map.

## How it was verified
The editor's tests make teams in this window, save them and compare the file with what the older editor writes. What each
field does was read in the game's released source (`TEAMTYPE.H`, `HOUSE.CPP`, `BUILDING.CPP`), not tried one by one.
