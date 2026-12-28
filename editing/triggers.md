---
title: Triggers
description: How a trigger works, what is in the Triggers window, linking triggers to objects, cells and teams, and common ones to copy.
tags: [triggers, events, actions, missions, win, lose]
holds_for: editor 0.9.0
status: working
unproven: [the triggers to copy played in the game]
---

> [!NOTE]
> EA has not endorsed and does not support this product.

# Triggers

## When you need this
Something should happen in your mission: help arrives, an alarm sounds, the players win.

## How a trigger works
A trigger is a sentence: **when this happens, do that.** The first half is the *event*, the second the *action*.

![A trigger that brings a team when Greece's units enter a cell](../img/triggers.png)

| Field | What it means |
|---|---|
| House | Whose trigger it is. Some events look at this house |
| Persistence | **On first triggering:** once. **On each triggering:** every time. **When all linked objects are triggered:** once every object tied to it has set it off |
| Event control | One event, two that must both happen, either of two, or two events that each have their own action |
| Event 1, Event 2 | What to wait for. The box beside it takes what the event needs, such as a house, a time or a number |
| Action 1, Action 2 | What to do then |

The grey line underneath puts the trigger in words. Read it back: it is the quickest way to see a mistake.

**Names** can be up to 4 characters. That is the game's limit.

## The buttons
- **Add, Clone, Remove, Rename:** a rename reaches everything that uses the trigger.
- **Filter…:** shows the triggers whose name, house, event or action matches what you type.
- **Check:** looks for triggers that can't work, such as an action with no team chosen. "No issues found." means those
  checks passed. It can't tell whether the mission is any good.
- **OK** keeps everything you did, as one step to undo. **Cancel** drops it.

## What sets it off
| Event about | Tie it to |
|---|---|
| A cell being entered | Cells, on the [Cell trig. tab](waypoints-and-cell-triggers.md#cell-triggers) |
| An object being attacked, destroyed, captured | The object, with [Trigger in its properties](buildings-and-units.md#moving-and-changing) |
| Time, money, a house losing everything | Nothing: it works by itself |

## Triggers to copy
| You want | House | Event 1 | Action 1 |
|---|---|---|---|
| Win when the enemy is gone | The player's | All Destroyed… (the enemy) | Winner is… (the player's) |
| Lose when you are gone | The player's | All Destroyed… (the player's) | Loser is… (the player's) |
| Help after five minutes | The player's | Elapsed Time (1/10th min)… (50) | Reinforce team… |
| An ambush at a bridge | The enemy | Entered by… (the player's) | Reinforce team… |
| The computer starts building | The enemy | Elapsed Time (1/10th min)… (0) | Production begins… (the enemy) |

**Times are in tenths of a minute:** 10 is one minute.

**A single-player mission needs a way to win and a way to lose.** The game doesn't add either.

**The computer builds nothing until it is told to.** In a mission, a house's factories stand idle until a trigger gives
it "Production begins…". Without it no base is rebuilt and no team is made from new units. A house whose IQ is 5 or more
needs no such trigger. It starts by itself, and builds a base of its own choosing too.

## Starting from a pattern
The command line can write these for you, teams included: [Missions from patterns](../command-line/mission-patterns.md).

## Limits
80 triggers in a map.

## How it was verified
The editor's tests make triggers in this window, save them, and compare the file with what the older editor writes. The
trigger in the picture is from a mission made with the pattern command. That the computer waits for "Production begins…"
was read in the game's released source (`HOUSE.CPP`, `BUILDING.CPP`).
