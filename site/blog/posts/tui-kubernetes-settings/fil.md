---
title: "Podbag TUI · Kubernetes at mga setting"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, kubernetes, settings]
summary: "Mag-install ng lokal na Kubernetes cluster. Tingnan ang mga Pod, Service, Deployment at volume claim ng isang cluster. Magsimula ng mga training module. Palitan ang engine, ang VM, ang wika at ang tema sa Mga setting."
image: tui-settings-fil.png
image_alt: "Ang menu na Mga setting ng podbag tui"
outline: "Sa gabay na ito"
draft: false
---

Nag-i-install ang TUI ng lokal na Kubernetes cluster at ipinapakita nito ang mga resource ng isang cluster. Binabago ng page nitong **Mga setting** kung paano gumagana ang podbag at ang TUI.

**Oras** 5 minuto.

## Mag-install ng lokal na cluster

1. Pindutin ang `F6` at piliin ang **I-install ang lokal na Kubernetes**.
2. Sa macOS, piliin kung saan tatakbo ang cluster: **Virtual machine ng Podbag** o **Hiwalay na lokal na Docker engine**.
3. Piliin ang **Runtime ng pod**: **containerd**, o **Podbag (eksperimental)**.
4. I-type ang bersyon ng Kubernetes, o iwanan itong walang laman para sa default ng kind.
5. I-type ang bilang ng mga node, mula 1 hanggang 255.
6. Suriin ang buod at piliin ang **Gumawa ng cluster**.

Ipinapakita ng TUI ang progreso. Patuloy na tumatakbo ang gawain kapag umalis ka sa screen na ito. Kapag handa na ang cluster, ipinapakita ng `F6` ang **Pamahalaan ang lokal na cluster**: tingnan ang mga detalye nito, i-reset ito o alisin ito.

## Tingnan ang isang Kubernetes cluster

Ginagamit ng TUI ang `kubectl` at ang mga context nito. I-install muna ang `kubectl`.

1. Pindutin ang `F6` at piliin ang **Mga resource ng Kubernetes**.
2. Piliin ang context ng cluster: **Kasalukuyang context** o isang context ayon sa pangalan nito.
3. Piliin ang namespace: ang namespace ng context o **Lahat ng namespace**.
4. Piliin ang uri ng resource. May bilang ang bawat uri.

![Ang mga resource ng Kubernetes sa podbag tui kasama ang bilang ng mga ito](tui-kubernetes-fil.png)

Ipinapakita ng listahan ang bawat resource bilang `namespace/name`. Pindutin ang `Enter` para makita ito bilang JSON. Binabasa ulit ng **I-refresh** ang listahan. Binabasa lang ng TUI ang cluster. Hindi nito binabago ang cluster.

Sa isang OpenShift cluster, ang **Mga Route** ay isa ring uri ng resource. Ipinapakita lang ito ng TUI kapag ibinibigay ng API ng cluster ang mga Route. Ipinapakita ng Route ang host at path nito, ang Service nito at ang mode ng TLS nito, halimbawa `default/shop   shop.example.com/cart  frontend  edge`.

## Magsimula ng training module

Pindutin ang `F8`. Inililista ng **Mga tutorial** ang mga module ng [Pagsasanay](/fil/training/). Mag-type para hanapin ang mga ito.

- Pumili ng module, saka ang **Simulan ang lab · TUI** o **Simulan ang lab · CLI** para sanayin ito.
- Binubuksan ng **Buksan ang gabay sa web** ang gabay ng module sa iyong browser.

Puwede ka ring mag-install ng lesson file at patakbuhin ang mga exercise nito sa isang practice lab.

1. Mag-download ng lesson file, halimbawa ang `volume-api.podbag` mula sa [Basahin ang JSON mula sa volume gamit ang HTTP](../volume-api-lab/).
2. Piliin ang **Pumili ng file** at ilagay ang path ng file.
3. Piliin ang **I-install ang module**.
4. Piliin ang **Simulan ang lab**.

Inaalis ng **Alisin ang module** ang lesson.

## Mga modelo, extension at builder

- Nagpapatakbo ang `F10` **Mga modelo** ng lokal na Ollama model: kumuha ng model, saka gumawa ng text.
- Nag-i-install, nag-o-on o nag-o-off, at nag-aalis ng mga extension ang `F11` **Mga extension**.
- Pinapamahalaan ng `F12` **Mga builder** ang mga Buildx builder ng engine.

## Baguhin ang mga setting

Pindutin ang `F9`, o simulan ang TUI gamit ang `podbag tui --settings`. Mag-type ng salita para maghanap ng setting.

![Ang menu na Mga setting ng podbag tui](tui-settings-fil.png)

- **Engine:** kumonekta sa ibang engine, o tingnan ang bersyon ng engine.
- **Virtual machine:** para sa podbag sa macOS at Windows. Tingnan ang VM. Simulan, ihinto o i-restart ito. Sa macOS, binabago ng **Ilapat** ang mga CPU, ang memory at ang idle time. Itinatanong nito kung ngayon na o sa susunod na simula ilalapat ang pagbabago. Sinisimulan o inihihinto rin ng `V` ang VM.
- **Mga update:** tingnan ang bersyon, maghanap ng update at i-update ang podbag.
- **Wika:** ang wika ng system, o isa sa walong wika.
- **Tema:** ang mga kulay ng system, maliwanag o madilim.
- **Buksan ang Podbag Desktop kapag nag-sign in ako:** i-on o i-off ito.
- **Terminal:** buksan ang iyong shell. I-type ang `exit` para bumalik sa TUI.
- **Mga notification:** ipakita o burahin ang mga resulta ng gawain, at piliin kung lalabas ang mga karaniwang mensahe.
- **Command sa terminal**, **System tray** at **Magbukas ng bagong terminal window:** pamahalaan ang command na `podbag`, simulan ang tray, o buksan ang iyong shell sa bagong window.
- **Tungkol dito** at **Buksan ang GitHub.**
- **Mga builder**, **Lokal na cluster**, **Configuration ng engine**, **Network**, **I-compress ang mga hindi ginagamit na image** at **Mga proxy ng registry:** ang engine ng podbag at ang mga tool nito.
- **Storage ng VM**, **Mga nakabahaging folder** at **Mga naka-sync na folder:** ang disk at ang mga folder ng VM sa macOS.

Sa macOS, pinapatay ang VM kapag idle ito. Kung gayon, ipinapakita ng TUI ang **Sleep mode**. Sisimulan ulit ng susunod na command ng container ang VM.

Sine-save ng TUI ang wika, ang tema at ang sidebar sa `terminal.json`. Ang folder ay `~/.podbag` sa macOS, `~/.config/podbag` sa Linux at `%LOCALAPPDATA%\podbag` sa Windows.

## Gamitin ang mga menu

Mga menu ang mga page na ito. Pumipili ang `↑` `↓`. Sinasala ng pag-type ang menu. Nagbubukas ang `Enter` at bumabalik ang `Esc`. Gamit ang mouse, mag-double-click ng row, o i-click ito at saka i-click ang **Enter**.

## Iba pa

Nasa [gabay sa paggamit ng podbag](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md) ang lahat ng key at option ng TUI. Bumalik sa [paano gamitin ang TUI](/fil/training/tui/).
