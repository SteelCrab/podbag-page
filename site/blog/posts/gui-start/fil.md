---
title: "Podbag Desktop · I-install ang app at basahin ang window"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui]
summary: "I-install ang Podbag Desktop. Basahin ang sidebar, ang mga listahan at ang status bar. Gumalaw gamit ang mouse o ang keyboard."
image: gui-containers-fil.png
image_alt: "Ang Podbag Desktop na may sidebar, listahan ng Mga container at status bar"
outline: "Sa gabay na ito"
draft: false
---

Ang Podbag Desktop ay ang app para sa podbag. Ipinapakita nito sa isang window ang iyong mga container, image, volume, network at Kubernetes cluster. Ginagamit mo ang mouse o ang keyboard para gumawa sa mga ito. Tumatakbo ito sa Linux at macOS. Pang-eksperimento pa lang ang suporta sa Windows, at kailangan nito ng WSL 2.

**Oras** 5 minuto.

## I-install ang app

Kunin ang package para sa iyong system mula sa [pinakabagong release](https://github.com/SteelCrab/podbag/releases/latest).

- **macOS:** buksan ang `podbag-desktop-aarch64-macos.dmg` (Apple silicon) o ang `podbag-desktop-x86_64-macos.dmg` (Intel). I-drag ang `podbag` sa Applications folder at buksan ito mula roon. Sa unang beses, haharangin ito ng macOS. Buksan ang **System Settings** › **Privacy & Security** at i-click ang **Open Anyway**.
- **Linux:** i-install ang `.deb` sa Debian o Ubuntu, o ang `.rpm` sa Fedora. Kasama sa package ang engine.
- **Windows:** patakbuhin ang `.msi` para sa iyong CPU. I-on ang WSL 2 para magpatakbo ng mga container.

Kasama sa app ang CLI. Kapag hindi mahanap ng mga terminal ang `podbag` command, iaalok ng app na i-install ito. Puwede mo rin itong gawin mamaya sa **Mga setting** › **Command sa terminal**.

## Basahin ang window

![Ang Podbag Desktop na may sidebar, listahan ng Mga container at status bar](gui-containers-fil.png)

- **Title bar:** sa kaliwa, ang button ng sidebar, ang **Bumalik**, ang **Pasulong** at ang **Maghanap**. Sa kanan, ang kampana (**History ng mga notification**), ang **Mga setting** at ang **Mga update**.
- **Sidebar:** ang mga page na **Ilipat**, **Mga container**, **Mga image**, **Mga volume**, **Mga network**, **Mga modelo**, **Mga extension**, **Training**, **Kubernetes** at **Mga setting**. Nasa ilalim ng **Training** ang **Mga practice container** at **Mga practice volume**. Habang tumatakbo ang isang practice session, lumalabas ang **Ginagawa** sa tabi ng **Training**. Ang numero sa tabi ng page ay ang bilang ng mga item nito.
- **Linux VM:** sa macOS at Windows, may card sa ibaba ng sidebar. Ipinapakita nito ang estado ng VM, ang mga tumatakbong container, ang CPU at ang memory. Inihihinto at sinisimulan ng **Ihinto ang VM** at **Simulan ang VM** ang VM. Kapag namatay ang VM dahil idle ito, ipinapakita ng card ang **Sleep mode**. Sisimulan ulit ng susunod na container command ang VM.
- **Listahan:** ang mga item ng bukas na page. Gumagawa sa item na iyon ang mga button sa dulo ng row. Itapat ang pointer sa button para makita ang pangalan nito. I-click ang row para buksan ang mga detalye nito.
- **Itaas ng listahan:** ang pangalan ng page, ang **Maghanap** at ang mga button ng page, gaya ng **Patakbuhin ang container** at **Linisin**. Ang ibig sabihin ng **Live** ay natatanggap ng app ang mga event ng engine. Kapag walang event, binabasa ng app ang mga listahan bawat ilang segundo.
- **Status bar:** ang bersyon ng podbag, ang **Terminal**, ang estado ng VM, ang mga tumatakbong container, ang memory at ang **Docker CLI**. Ipinapakita ng **Docker CLI** kung saan pumupunta ang `docker` command. I-click ang bersyon para buksan ang **Mga update**. I-click ang **Terminal** para magbukas ng terminal.

## Gumalaw sa app

| macOS | Linux at Windows | Ano ang ginagawa nito |
|---|---|---|
| `⌘F` o `⌘K` | `Ctrl+F` o `Ctrl+K` | Maghanap sa listahan |
| `⌘[` `⌘]` | `Alt+←` `Alt+→` | Bumalik o umabante sa mga page na binuksan mo |
| `Esc` | `Esc` | Isara ang mga detalye |
| `⌘⇧P` | `Ctrl+Shift+P` | Kumuha ng image, mula sa kahit anong page |
| `⌘,` | `Ctrl+,` | Buksan ang **Mga setting** |
| `⌃⌘S` | `Ctrl+B` | Itago o ipakita ang sidebar |

Nasa title bar din ang mga arrow na pabalik at pasulong at ang button ng paghahanap. Gumagana rin ang mga button na pabalik at pasulong ng mouse. Tumitingin ang paghahanap sa mga pangalan, image, estado, port at ID.

## Paliitin ang sidebar

I-click ang button ng sidebar sa kaliwang itaas. Mga icon na lang ang ipinapakita ng sidebar. Itapat ang pointer sa icon para makita ang pangalan nito. I-click ulit ang button para ipakita ang mga pangalan.

![Mga icon lang ang ipinapakita ng sidebar ng Podbag Desktop](gui-collapsed-fil.png)

I-drag ang linya sa pagitan ng sidebar at ng listahan para paliitin o palakihin ang sidebar. Tinatandaan ng app ang pinili mo. Sa makitid na window, kusang mga icon na lang ang ipinapakita ng sidebar.

## Susunod

[Pamahalaan ang mga container](../gui-containers/) mula sa listahan ng Mga container.
