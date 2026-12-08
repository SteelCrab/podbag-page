---
title: "Ten Git branches, one copy of each shared file"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [git, sandboxes, storage]
summary: "Across ten 300 MiB branches, additional disk fell from 3,001.71 to 442.20 MiB. Preparing the first batch took 13.11 seconds longer."
image: benchmark.png
image_alt: "Disk allocation, file memory and batch preparation time on both engines"
draft: false
---

PODBAG already stores identical files once across container images. Could two agents work on different branches, keep their edits private, and still read the same bytes from disk and memory? We tested that question with ten branches of one repository.

## How two branches share a file {#architecture}

With Docker, we created a Git worktree per branch and mounted each in its own container. With PODBAG, each sandbox pinned a read-only snapshot of its branch commit. Files with identical content and Git mode shared one backing file. Each sandbox kept its edits in a private writable layer.

![Ten mounted Git worktrees and ten Git snapshots sharing files](architecture.png)

## What ten branches occupied {#results}

Each branch held 285 MiB of common files and 15 MiB unique to that branch. Ten worktrees therefore stored 3,000 MiB of file data. The snapshots stored 285 MiB once plus 150 MiB of branch-specific files, or 435 MiB.

| Measurement | Docker + Git worktree | PODBAG |
| --- | ---: | ---: |
| Additional disk incl. metadata (MiB) | {{n:3001.71}} | {{n:442.20}} |
| Memory for mapped files, PSS (MiB) | {{n:3000.0}} | {{n:434.8}} |
| First batch (s) | {{n:4.83}} | {{n:17.94}} |
| Recreate the same branches (s) | {{n:6.79}} | {{n:0.05}} |

Additional disk fell 85.3%. Memory for the tracked files that ten workers read fell 85.5%. We summed proportional set size (PSS) for those file mappings. It divides shared pages among the processes mapping them.

We preloaded the repository and runtime image on one Linux ARM64 VM with 4 vCPUs, 6 GiB RAM and ext4. Using Docker 29.5.2 and a PODBAG 0.5.2 feature build, we timed one first batch and one repeat per engine. Before the repeat we removed the worktrees and sandboxes and retained PODBAG’s snapshot cache.

![Disk allocation, file memory and batch preparation time on both engines](benchmark.png)

In a separate 8 MiB model workload, ten jobs used 903 input and 163 output tokens in total with either setup. Sharing source files affected storage and file memory in these tests.

## Choose a branch and recover its changes {#workflow}

In Desktop, open Git sandboxes, browse to the repository, and search for a branch. In a terminal, run `podbag tui` from the repository and press W. The Desktop captures use demo data. The TUI and CLI captures come from a running Linux engine.

![Desktop sandbox list](desktop.png)

![Desktop branch search](desktop-branches.png)

![TUI branch picker](tui.png)

The CLI can start a sandbox at the current commit. After editing, check the exported patch against the original commit. All 20 patches exported in the benchmark passed this check.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

![CLI sandbox session](cli.png)

[Raw measurements (JSON)](measurements.json) · [Feature pull request](https://github.com/SteelCrab/podbag/pull/320)
