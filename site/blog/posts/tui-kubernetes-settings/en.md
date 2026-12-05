---
title: "Podbag TUI · Kubernetes and settings"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, kubernetes, settings]
summary: "Install a local Kubernetes cluster, look at the Pods, Services, Deployments and volume claims of a cluster, start Training modules, and change the engine, the VM, the language and the theme in Settings."
image: tui-settings-en.png
image_alt: "The Settings menu of podbag tui"
outline: "In this guide"
draft: false
---

The TUI installs a local Kubernetes cluster and shows the resources of a cluster. Its **Settings** page changes how podbag and the TUI work.

**Time** 5 minutes.

## Install a local cluster

1. Press `F6` and choose **Install local Kubernetes**.
2. On macOS, choose where the cluster runs: **Podbag virtual machine** or **Separate local Docker engine**.
3. Choose the **Pod runtime**: **containerd**, or **Podbag (experimental)**.
4. Type the Kubernetes version, or leave it empty for kind's default.
5. Type the node count, from 1 to 255.
6. Check the summary and choose **Create cluster**.

The TUI shows the progress. The task keeps running when you leave this screen. When the cluster is there, `F6` shows **Manage local cluster**: see its details, reset it or remove it.

## Look at a Kubernetes cluster

The TUI uses `kubectl` and its contexts. Install `kubectl` first.

1. Press `F6` and choose **Kubernetes resources**.
2. Choose the cluster context: **Current context** or a context by its name.
3. Choose the namespace: the context's namespace or **All namespaces**.
4. Choose the resource type. Each type shows its count.

![The Kubernetes resources of podbag tui with their counts](tui-kubernetes-en.png)

The list shows each resource as `namespace/name`. Press `Enter` to see it as JSON. **Refresh** reads the list again. The TUI only reads the cluster. It does not change it.

On an OpenShift cluster, **Routes** is also a resource type. The TUI shows it only when the cluster's API serves Routes. A Route shows its host and path, its Service and its TLS mode, for example `default/shop   shop.example.com/cart  frontend  edge`.

## Start a Training module

Press `F8`. **Tutorials** lists the modules of [Training](/training/). Type to search them.

- Choose a module, then **Start lab · TUI** or **Start lab · CLI** to practice it.
- **Open web guide** opens the module's guide in your browser.

You can also install a lesson file and run its exercises in a practice lab.

1. Download a lesson file, for example `volume-api.podbag` from [the volume API lab](../volume-api-lab/).
2. Choose **Choose file** and enter the file's path.
3. Choose **Install module**.
4. Choose **Start lab**.

**Remove module** removes the lesson.

## Models, extensions and builders

- `F10` **Models** runs a local Ollama model: pull a model, then generate text.
- `F11` **Extensions** installs, turns on or off and removes extensions.
- `F12` **Builders** manages the Buildx builders of the engine.

## Change the settings

Press `F9`, or start the TUI with `podbag tui --settings`. Type a word to find a setting.

![The Settings menu of podbag tui](tui-settings-en.png)

- **Engine:** connect to another engine, or see the engine's version.
- **Virtual machine:** with podbag on macOS and Windows. See the VM, start, stop or restart it. On macOS, **Apply** changes the CPUs, the memory and the idle time. It asks if the change starts now or at the next start. `V` also starts or stops the VM.
- **Updates:** see the version, look for an update and update podbag.
- **Language:** the language of the system, or one of eight languages.
- **Theme:** the system's colors, light or dark.
- **Open Podbag Desktop when I sign in:** turn this on or off.
- **Terminal:** open your shell. Type `exit` to go back to the TUI.
- **Notifications:** show or clear the task results, and choose if routine messages show.
- **Terminal command**, **System tray** and **Open a new terminal window:** manage the `podbag` command, start the tray, or open your shell in a new window.
- **About** and **Open GitHub.**
- **Builders**, **Local cluster**, **Engine configuration**, **Network**, **Compress idle images** and **Registry proxies:** podbag's engine and its tools.
- **VM storage**, **Shared folders** and **Synchronized shares:** the disk and the folders of the macOS VM.

On macOS, the VM powers off when it is idle. The TUI then shows **Sleep mode**. The next container command starts the VM again.

The TUI saves the language, the theme and the sidebar in `terminal.json`. The folder is `~/.podbag` on macOS, `~/.config/podbag` on Linux and `%LOCALAPPDATA%\podbag` on Windows.

## Use the menus

These pages are menus. `↑` `↓` choose, typing filters the menu, `Enter` opens and `Esc` goes back. With the mouse, double-click a row, or click it and then click **Enter**.

## More

The [podbag usage guide](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md) has all the TUI's keys and options. Back to [how to use the TUI](/training/tui/).
