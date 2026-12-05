---
title: "Podbag 0.5.0"
date: 2026-12-05
author: team
categories: [announcements]
tags: [release, kubernetes, compose, tui, desktop]
summary: "Run Compose and Swarm with the podbag command, make a local Kubernetes cluster from Desktop, the CLI or the TUI, and give each coding task its own sandbox."
image: card-en.png
image_alt: "Podbag 0.5.0"
draft: false
---

Podbag 0.5.0 is available. The `podbag` command now runs Compose and Swarm, Desktop makes local Kubernetes clusters, and the terminal dashboard can do what Desktop does. Desktop shows what each image layer changed, and the Kubernetes runtime gets many new features.

## Compose and Swarm with the podbag command

- `podbag compose` runs Docker Compose against Podbag on Linux and macOS. Your `docker` context does not change. Install the Docker CLI and its Compose plugin first.
- `podbag swarm init` makes a Swarm manager. `podbag service create` and `podbag service scale` run the replicas as containers. `node`, `stack`, `secret` and `config` work too.
- Podbag and Docker Engine nodes can be managers or workers in the same Swarm. When a worker stops, its tasks start on other nodes.

```sh
podbag compose up -d
podbag swarm init
podbag service create --name web --replicas 3 nginx:alpine
```

[Compose and Swarm commands](/docs/cli/#swarm)

## Local Kubernetes from Desktop, the CLI or the TUI

The **Kubernetes** page now opens a list of clusters: the local cluster and the contexts in your kubeconfig. Each one shows **Connected** or **Not reachable**. Select **Add cluster** to make a local Kind cluster. Desktop packages include Kind, and on macOS the cluster runs in the Podbag VM.

![The Kubernetes page of Podbag Desktop 0.5.0: the cluster list with each cluster's state and the Add cluster button](desktop-clusters-en.png "Every cluster and its state, on one page.")

- In the CLI, use `podbag kube status`, `create`, `reset` and `delete`. In the TUI, press `F6`. All three manage the same cluster.
- Creation continues when you close the dialog. Open it again to see the result.
- Experimental: choose **Podbag** as the pod runtime, or run `podbag kube create --runtime podbag`. Then `podbag cri serve` runs the pods in the stock Kind nodes, in place of containerd.

## A sandbox for each coding task

`podbag sandbox` copies a folder into a new container. A coding agent can run its tests there without access to your files. The sandbox has no network by default and gets one CPU, 1 GiB of memory and 256 processes.

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

[How sandboxes work](/docs/reference/#coding-task-sandboxes)

## See the files of each layer

**Images** in Desktop shows each image once, with its names and tags side by side. Open an image to see two new tabs:

- **Files**: select a file to see its size, the images that share it and the layer that added it.
- **Layers**: select a layer to see which files it added or modified.

![The Layers tab of an image in Podbag Desktop 0.5.0: the selected layer and the files it added or modified](desktop-layers-en.png "Which files each layer added or modified.")

## The terminal dashboard does what Desktop does

`podbag tui` has a new look. A wide terminal shows the resource counts and the selected item's details beside the list.

- Press `R` to run a container. In Images, `I` shows an image's tags, files and layers, and `S` scans it with Trivy.
- `F10`, `F11` and `F12` open models, extensions and builders. `V` starts or stops the Podbag VM.
- Browse and search the Training catalog with `F8`. Mouse clicks work on the dashboard buttons and in menus.

![The Images list of podbag tui 0.5.0 with the selected image's actions, tags and size](tui-images-en.png "Actions beside the selected image.")

## Kubernetes runtime

`podbag cri serve` gets most of what was missing:

- `kubectl attach -it` and `kubectl run -it`, and exec and attach over WebSocket.
- Pods with `hostUsers: false` in their own user namespace, on Linux 6.15 or later.
- seccomp `Localhost` profiles, AppArmor and SELinux.
- `Bidirectional` mounts and image volumes.
- RuntimeClass handlers such as runc or crun.
- Checkpoints with CRIU, and restores from them.

## Runtime and macOS

- `--device-cgroup-rule` allows devices by type and number. NVIDIA CDI files work too.
- `podbag info` shows the engine, its containers and images. `podbag completions` makes Tab completion for your shell, and the installer sets it up for Bash, Zsh and Fish.
- On macOS, an app that only watches events, such as Docker Desktop, no longer keeps the VM on. The idle VM shows **Sleep mode**, and the next container command starts it.
- On macOS, the VM picks a network that the Mac does not use, and its defaults fit the Mac's CPUs and memory.
- Desktop and the TUI speak Russian, as does this site.

## Also in 0.4.1

0.4.1 came out on 30 November without a post.

- Search **Training** by a module's title, a step's name or a command.
- While a practice session runs, the sidebar shows **In progress** beside **Training**, and the module's card shows its step.
- **Practice containers** and **Practice volumes** moved under **Training** in the sidebar.

[Download Podbag 0.5.0](https://github.com/SteelCrab/podbag/releases/tag/v0.5.0)

## Install the CLI only

You can use the CLI without Desktop on Linux or macOS. The installer picks the build for your CPU and checks the download against its SHA-256 checksum.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.5.0 sh
podbag --version
```

To update this CLI later, run `podbag upgrade`.

[Full changelog](https://github.com/SteelCrab/podbag/blob/v0.5.0/CHANGELOG.md#v050-2026-12-04)
