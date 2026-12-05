---
title: "Podbag TUI · Start the TUI and read the screen"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, terminal]
summary: "Open podbag tui, read the top line, the lists and the details, and move with the keyboard or the mouse."
image: tui-start-en.png
image_alt: "podbag tui with the resource cards, the Containers list and the details of the web container"
outline: "In this guide"
draft: false
---

`podbag tui` is a dashboard in the terminal. It shows your containers, images, volumes and networks, and you work with them by key. It needs no window, so it also works over SSH.

**Time** 5 minutes.

## Start the TUI

Run this command in a terminal.

```sh
podbag tui
```

The TUI connects to podbag's engine. On macOS, it does not start a VM that is stopped or in **Sleep mode**. Press `V` to start it. To use another engine for one run, add `--engine`. The values are `podbag`, `docker`, `podman`, `kiri`, `context:NAME` and `unix:///path`.

```sh
podbag tui --engine docker
```

The TUI fits a terminal of 80×24. In a wide terminal, it shows more: cards with icons for the four lists, and the details beside the list.

## Read the screen

![podbag tui with the resource cards, the Containers list and the details of the web container](tui-start-en.png)

- **Top line:** the podbag version, the engine (press `E` to switch it) and where the `docker` command goes (`docker → podbag`). At the right, `● live` means that the TUI gets the engine's events. `○ polling` means that it reads the lists every 2 seconds.
- **Cards:** Containers, Images, Volumes and Networks, each with its count. In a narrow terminal, they are tabs.
- **VM line:** on macOS, with podbag: the VM's state, the running containers, the CPU and the memory.
- **Buttons:** the main actions of the open list, for example **Run container**, **Stop VM** and **Refresh**. Press the key or click the button.
- **List:** the rows of the open list. The selected row is highlighted. In Containers, the status is green when the container runs.
- **Details:** the selected row, beside the list. In a narrow terminal, they show under the list.
- **Pages:** buttons for the pages, from **F6** Kubernetes to **F12** Builders.
- **Message line:** the result of the last action, an error, or the engine's address.
- **Key line:** the keys of this screen. You can click them.

## Move around

| Key | What it does |
|---|---|
| `1`–`4`, `Tab`, `←` `→` | Open another list |
| `↑` `↓` or `k` `j` | Move one row |
| `PgUp` `PgDn` | Move ten rows |
| `Home` `End` or `g` `G` | Go to the first or the last row |
| `Alt+←` `Alt+→` | Go back or forward through the lists, details and logs you opened |
| `/`, `Ctrl+F` or `Ctrl+K` | Search the list. `Enter` keeps the search, `Esc` clears it |
| `Enter` or `i` | Show all details. `Esc` goes back |
| `a` or `F2` | Open the actions menu |
| `F5` | Refresh |
| `N` | Show the results of the last 50 tasks |

The search looks at the names, the other columns and the IDs.

## Show the sidebar

Press `b`. The sidebar shows the four lists and the pages: **F6** Kubernetes, **F7** Migrate, **F8** Tutorials, **F9** Settings, **F10** Models, **F11** Extensions and **F12** Builders. The page buttons under the list then go away. `[` and `]` make it narrower or wider. The TUI remembers your choice. The sidebar needs a terminal that is 56 columns wide or more.

## Use the mouse

The mouse is on when the TUI starts. Click a card, a row, a button, a sidebar item or a key in the key line. Double-click a row to show all its details. In a menu, double-click a row to open it. The wheel moves the selection. Press `m` to turn the mouse off or on, or start the TUI with `podbag tui --no-mouse`.

## Show the keys and quit

Press `?` to show the keys. Any key closes this window.

![The Keys window of podbag tui](tui-help-en.png)

Press `q` to quit. `Ctrl+C` also quits.

## Next

[Manage containers](../tui-containers/) with the keys of the Containers list.
