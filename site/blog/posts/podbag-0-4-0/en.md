---
title: "Podbag 0.4.0"
date: 2026-11-29
author: team
categories: [announcements]
tags: [release, desktop, training, images, networking]
summary: "Podbag Desktop now draws its own window with the GPU and runs containers from a form. Training modules come from podbag.dev, and podbag can compress the images you do not use."
image: card-en.png
image_alt: "Podbag 0.4.0"
draft: false
---

Podbag 0.4.0 is available. Podbag Desktop has a new interface, Training has 27 modules, and the engine adds image compression, network and DNS options, and managed BuildKit.

## A new Podbag Desktop

Podbag Desktop now draws its own interface with the GPU: Metal, Direct3D 12, Vulkan or OpenGL. It no longer shows a web page in a WebView. To read why, see [one screen in GPUI and Tauri](/blog/gpui-tauri-desktop-ui/) and [porting Desktop twice](/blog/rust-ui-layer-vs-gpui/).

- The pages, dialogs, tray item and settings are the same, in the same 7 languages.
- Your settings, launch at login and your answers to the app's questions carry over from 0.3.x.
- **Linux.** The app no longer needs WebKitGTK or libxdo. Mesa or your GPU driver draws the window.
- **Windows.** The installer no longer downloads WebView2. It replaces 0.3.x in place, with the same folder, shortcuts and launch at login.
- **macOS.** The window has a standard title bar. Drag the title bar, not the toolbar, to move the window.
- Screen readers cannot read the window yet.

## Run a container from Desktop

Select **Run container** on the **Containers** page, or run an image from the **Images** page. The form takes the image, name, ports, environment variables, volumes, command, restart policy and the auto-remove option. Desktop pulls a missing image and opens the container's logs after it starts. [Manage containers in Desktop](/blog/gui-containers/)

![The Run a container form in Podbag Desktop 0.4.0, with nginx:alpine, port 8080 to 80 and a read-only volume](desktop-run-en.png "Run a container from a form.")

Also in Desktop:

- Search **Settings** by name.
- Configure engine options, network and DNS defaults, registry proxies, task notifications and Buildx builders.
- On macOS, configure shared folders, synchronized shares and the VM disk.
- Create a private local Kind cluster, and see OpenShift Routes.
- Analyze image security, run local models and install declarative extensions.

## Training from podbag.dev

Training modules now come from the [catalog on podbag.dev](/training/). New modules appear without a new podbag. Desktop refreshes the catalog when it starts, when you open **Training**, and when you select **Refresh**. `podbag lab list` refreshes it too.

- There are 27 modules: containers, images, volumes, networks, builds, registries, Compose and more.
- Do each step in Podbag Desktop or in the TUI. Each guide shows both ways. For the TUI, run `podbag lab start <id> --tui`.
- A module is a data file. podbag checks it against the catalog's SHA-256 and never runs a command from it.
- Offline, your installed modules stay. A finished module stays finished after an update.

![A Training module in Podbag Desktop 0.4.0: a step shows where to do it in Desktop and its command](desktop-training-en.png "Do a step in Desktop or with its command.")

## Compress the images you do not use

podbag can compress images that no container uses, file by file with zstd. It is off by default. In our test the store went from 725 MB to 337 MB. [How it works and what it costs](/blog/idle-image-compression/)

- `podbag system compression idle` turns it on. Images unused for 7 days are then compressed.
- `podbag system compress` compresses them at once. `podbag system decompress` undoes it.
- A container that uses a compressed image decompresses it first. Only that first start is slower: 1.4 s for python, against 30 ms.
- Podbag Desktop asks once after the update and has a switch in **Settings**.

## Networks and DNS

- Connect and disconnect networks on running containers. Set static addresses on bridge networks. Containers find each other by name with the embedded DNS service.
- `podbag run` and `podbag create` take `--add-host NAME:IP`, `--dns`, `--dns-search` and `--dns-option`, as Docker does. `host-gateway` stands for the host. Compose `extra_hosts` and `dns` now take effect.
- On macOS, published UDP ports such as `-p 5353:53/udp` answer on localhost, like TCP ports.

## Builds and the runtime

- `podbag build` and `docker build` pull private base images with your login for each registry.
- On native Linux, opt in to managed BuildKit with `podbag build --buildkit`. It supports build secrets, SSH agents, cache mounts, external cache and multi-platform exports.
- New image commands: `podbag image history` and `podbag image import`.
- Use Linux devices, DRM or NVIDIA GPUs and read-only root filesystems.
- Use NFS and local Unix-socket volume drivers with a rootful Linux engine. Send container logs to syslog or journald.
- Run Swarm service replicas on registered SSH workers.

[Download Podbag 0.4.0](https://github.com/SteelCrab/podbag/releases/tag/v0.4.0)

## Install the CLI only

You can use the CLI without Desktop on Linux or macOS. The installer picks the build for your CPU, also on an Intel Mac. It checks the download against its SHA-256 checksum.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.4.0 sh
podbag --version
```

To update this CLI later, run `podbag upgrade`.

[Full changelog](https://github.com/SteelCrab/podbag/blob/v0.4.0/CHANGELOG.md#v040-2026-11-28)
