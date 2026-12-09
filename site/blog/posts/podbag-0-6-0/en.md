---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "Give each Git branch its own sandbox, run Terraform with shared AWS provider files, and let idle Windows and Linux engines sleep."
image: card-en.png
image_alt: "Podbag 0.6.0"
draft: false
---

Parallel coding agents can collide when they edit the same working tree. Podbag 0.6.0 is available, with Git snapshot sandboxes, Terraform workflows and idle-engine sleep on Windows and Linux.

## Git snapshots for branch workspaces {#git-sandboxes}

A sandbox can start from a local branch or commit. Identical tracked files with the same Git mode share storage across snapshots, and each workspace keeps its own edits.

In Desktop, open **Git sandboxes** and choose **New sandbox** to select a repository and a ref. In the TUI, press `W`. A selected workspace also provides MCP settings for connecting a coding agent.

![Git sandboxes in Podbag Desktop with a branch selected](/images/git-sandboxes/desktop.png "Development preview with sample workspace data.")

From a Git repository, create a workspace at HEAD, make a change and export it as a patch.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

Check and apply the patch against its original base commit. Keep the repository available for patch export. The snapshot uses the tracked files of the selected commit. For uncommitted work or submodules, a directory sandbox with `--workspace` is available.

In a published feature-build benchmark on Linux ARM64 with ten branches of 300 MiB each, snapshots used {{n:442.20}} MiB of additional disk. [See the ten-branch benchmark](/blog/git-sandbox-worktree-benchmark/) for the storage, memory and preparation-time measurements.

## Terraform with a shared AWS mirror {#terraform}

Podbag runs Terraform 1.10.0 in its engine. Projects that select the same AWS provider version can reuse verified files in a shared local mirror. The Terraform view reports the total project file size and allocated mirror space.

![Terraform commands and mirror disk usage in Podbag Desktop](terraform-mirror.png "Development preview with sample mirror data.")

Run these commands from a Terraform project, or open **Terraform** in Desktop. In the Podbag TUI, press `T`.

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[Read the Terraform provider mirror benchmark](/blog/terraform-aws-provider-mirrors/).

## Sleep mode and Windows TUI {#platforms}

- The Windows WSL-backed engine and the on-demand Linux service go to sleep when idle and wake on the next container command. Running workloads keep the engine awake.
- In Windows Console Host, the TUI uses compatible glyphs for icons, borders and key labels.

## Update and download {#downloads}

Two releases since 0.5.0 also made updates easier.

- From 0.5.1, `podbag upgrade` checks the CLI and any installed Desktop together and installs available updates.
- 0.5.2 added [NixOS flake support](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos) for x86-64 and ARM64, and Desktop shows update controls when a newer release is available.

Run the following commands to update an existing installation and confirm its version.

```sh
podbag upgrade
podbag --version
```

Linux has separately named CLI downloads. The glibc builds are built on Debian 12. The musl builds are statically linked.

| Linux build | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| Static musl | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

Verify either build with [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS). The CLI is also available on [crates.io](https://crates.io/crates/podbag/0.6.0) via `cargo install podbag --version 0.6.0 --locked`.

[Download Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [Full changelog](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)
