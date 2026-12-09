---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "Gumawa ng sandbox para sa bawat Git branch, patakbuhin ang Terraform gamit ang magkakasalong AWS provider file, at hayaang matulog ang idle na Windows at Linux engine."
image: card-fil.png
image_alt: "Podbag 0.6.0"
draft: false
---

Maaaring magbanggaan ang mga pagbabago kapag sabay-sabay na nag-e-edit ang mga coding agent sa iisang Git working tree. Available na ang Podbag 0.6.0, kasama ang mga Git snapshot sandbox, mga operasyon ng Terraform at sleep mode ng engine sa Windows at Linux.

## Mga Git snapshot para sa workspace ng bawat branch {#git-sandboxes}

Maaaring magsimula ang isang sandbox mula sa lokal na branch o commit. Pinaghahatian ng mga snapshot ang storage ng mga tracked file na magkapareho ang laman at Git mode, at ang bawat workspace ang nagtatago ng sarili nitong mga pagbabago.

Sa Desktop, buksan ang **Mga Git sandbox**, piliin ang **Bagong sandbox** at pumili ng repository at branch o commit. Sa TUI, pindutin ang `W`. Maaari ring kopyahin ang MCP settings ng napiling workspace para ikonekta ang isang coding agent.

![Mga Git sandbox sa Podbag Desktop na may napiling branch](/images/git-sandboxes/desktop.png "Development preview na gumagamit ng halimbawang workspace data.")

Sa isang Git repository, gumawa ng workspace mula sa HEAD, magbago ng file at i-export ang pagbabago bilang Git patch.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

Suriin at ilapat ang patch sa orihinal nitong base commit. Panatilihing available ang repository para sa pag-export. Kasama sa snapshot ang mga tracked file ng napiling commit. Para sa mga hindi pa na-commit na pagbabago o submodule, maaaring gumamit ng directory sandbox sa pamamagitan ng `--workspace`.

Sa inilathalang pagsubok ng development build sa Linux ARM64 na may sampung branch na tig-300 MiB, gumamit ang mga snapshot ng {{n:442.20}} MiB na karagdagang disk. Tingnan ang mga sukat ng storage, memory at oras ng paghahanda sa [benchmark ng sampung branch](/blog/git-sandbox-worktree-benchmark/).

## Terraform na may shared AWS mirror {#terraform}

Pinapatakbo ng Podbag ang Terraform 1.10.0 sa engine nito. Maaaring muling gamitin ng mga project na may iisang bersyon ng AWS provider ang mga na-verify na file sa shared local mirror. Ipinapakita ng Terraform view ang kabuuang laki ng mga project file at ang disk space na ginagamit ng mirror.

![Mga Terraform command at disk usage ng mirror sa Podbag Desktop](terraform-mirror.png "Development preview na gumagamit ng halimbawang mirror data.")

Sa folder ng isang Terraform project, patakbuhin ang mga sumusunod na command, o buksan ang **Terraform** sa Desktop. Sa Podbag TUI, pindutin ang `T`.

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[Basahin ang benchmark ng Terraform provider mirror](/blog/terraform-aws-provider-mirrors/).

## Sleep mode at Windows TUI {#platforms}

- Natutulog ang WSL-based na Windows engine at ang on-demand na Linux service kapag idle, at awtomatikong gumigising sa susunod na container command. Patuloy na tumatakbo ang engine habang may aktibong workload.
- Gumagamit ang TUI ng mga character na compatible sa Windows Console Host para sa mga icon, border at key label.

## Pag-update at pag-download {#downloads}

Pinadali rin ng dalawang release pagkatapos ng 0.5.0 ang pag-update.

- Mula 0.5.1, sabay na sinusuri ng `podbag upgrade` ang bersyon ng CLI at anumang naka-install na Desktop at ini-install ang mga available na update.
- Idinagdag sa 0.5.2 ang [suporta sa NixOS flake](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos) para sa x86-64 at ARM64. Ipinapakita ng Desktop ang mga update control kapag may mas bagong bersyon.

Gamitin ang mga sumusunod na command para i-update ang kasalukuyang installation at tingnan ang bersyon.

```sh
podbag upgrade
podbag --version
```

Magkakaiba ang filename ng mga Linux CLI build. Binuo sa Debian 12 ang mga glibc binary. Statically linked ang mga musl binary.

| Linux build | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| Static musl | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

Gamitin ang [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS) para i-verify ang alinmang build. Available din ang CLI sa [crates.io](https://crates.io/crates/podbag/0.6.0) gamit ang `cargo install podbag --version 0.6.0 --locked`.

[I-download ang Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [Buong changelog](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)
