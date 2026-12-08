---
title: "Sampung Git branch ang gumagamit ng iisang kopya ng bawat magkaparehong file"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [git, sandboxes, storage]
summary: "Sa sampung branch na tig-300 MiB, bumaba ang dagdag na espasyo sa disk mula 3,001.71 hanggang 442.20 MiB. Nadagdagan ng 13.11 segundo ang unang paghahanda."
image: benchmark.png
image_alt: "Disk, memory ng file at oras ng paghahanda"
draft: false
---

Isang beses lang iniimbak ng PODBAG ang magkaparehong file mula sa iba’t ibang container image. Sinubukan namin kung puwedeng magsabay ang sampung gawain sa magkakaibang branch, panatilihing hiwalay ang mga pagbabago, at basahin ang parehong file sa disk at memory.

## Paano nagbabahagi ng file ang mga branch {#architecture}

Sa Docker, gumawa kami ng isang Git worktree bawat branch at ini-mount ito sa sariling container. Sa PODBAG, gumamit ang bawat sandbox ng read-only na snapshot ng commit nito. Iisa ang kopya ng mga file na pareho ang nilalaman at Git mode. Sa sariling layer ng sandbox napupunta ang mga binago.

![Sampung worktree at sampung snapshot na may magkakaparehong file](architecture.png)

## Mga sukat para sa sampung branch {#results}

Bawat branch ay may 285 MiB na pare-pareho at 15 MiB na natatangi. Umabot sa 3,000 MiB ang data ng mga file sa sampung worktree. Sa mga snapshot, 285 MiB ang pinagsasaluhan at 150 MiB ang natatangi sa kabuuan kaya 435 MiB ang naimbak.

| Sukat | Docker + Git worktree | PODBAG |
| --- | ---: | ---: |
| Dagdag na disk kasama ang metadata (MiB) | {{n:3001.71}} | {{n:442.20}} |
| Memory ng mga binasang file, PSS (MiB) | {{n:3000.0}} | {{n:434.8}} |
| Unang paghahanda (segundo) | {{n:4.83}} | {{n:17.94}} |
| Muling paghahanda ng parehong mga branch (segundo) | {{n:6.79}} | {{n:0.05}} |

Bumaba nang 85.3% ang dagdag na disk at 85.5% ang memory ng mga binasang file. Kinuha namin ang kabuuang PSS ng mga mapping ng file na sinusubaybayan ng Git. Hinahati ng PSS ang bawat pahina ng memory sa mga prosesong gumagamit nito.

Inihanda muna namin ang repository at runtime image sa iisang Linux ARM64 VM na may 4 vCPU, 6 GiB RAM at ext4. Sa Docker 29.5.2 at sa development build na batay sa PODBAG 0.5.2, sinukat namin nang isang beses ang unang paghahanda at ang pag-ulit. Inalis ang mga worktree at sandbox bago ulitin at itinira ang snapshot cache.

![Disk, memory ng file at oras ng paghahanda](benchmark.png)

Sa hiwalay na pagsubok na may 8 MiB, gumamit ang sampung gawain ng modelo ng kabuuang 903 input token at 163 output token sa bawat paraan.

## Pumili ng branch at kunin ang mga pagbabago {#workflow}

Sa Desktop, buksan ang Git sandboxes, piliin ang repository gamit ang Browse, at hanapin ang branch. Sa terminal, patakbuhin ang `podbag tui` sa repository at pindutin ang W. Gumamit ng demo data ang mga larawan ng Desktop. Mula sa tumatakbong Linux engine ang mga larawan ng TUI at CLI.

![Listahan ng sandbox sa Desktop](desktop.png)

![Paghahanap ng branch sa Desktop](desktop-branches.png)

![Pagpili ng branch sa TUI](tui.png)

Sa CLI, puwedeng magsimula sa kasalukuyang commit. Pagkatapos mag-edit, suriin ang na-export na patch sa orihinal na commit. Pumasa ang lahat ng 20 patch mula sa pagsubok.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

![Session sa CLI](cli.png)

[Mga orihinal na sukat (JSON)](measurements.json) · [Pull request para sa tampok](https://github.com/SteelCrab/podbag/pull/320)
