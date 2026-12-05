---
title: "Podbag TUI · Kumuha at maglinis ng mga image"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, images, registry]
summary: "Maghanap ng image sa Docker Hub at kunin ito mula sa registry. Patakbuhin ito at tingnan ang loob nito. Alisin ang mga image na hindi mo kailangan."
image: tui-pull-fil.png
image_alt: "Ang window na Kunin ang image ng podbag tui na may mga resulta mula sa Docker Hub para sa nginx"
outline: "Sa gabay na ito"
draft: false
---

Pindutin ang `2` para buksan ang listahan ng Mga image. Ipinapakita nito ang pangalan ng bawat image kasama ang mga tag nito, ang laki nito at ang edad nito. Ipinapakita ng mga detalye ang ID nito, ang mga tag nito, ang mga container na gumagamit nito at ang laki nito.

**Oras** 5 minuto.

![Ang listahan ng Mga image ng podbag tui na napili ang image na nginx:alpine, kasama ang mga button, mga tag at laki nito](tui-images-fil.png)

Ang mga button sa itaas ng listahan ay ang mga aksyon ng image: **Kunin ang image**, **Patakbuhin ang container**, **Mga detalye ng image**, **I-scan ang image** at **Mag-import mula sa Docker**. Pindutin ang key o i-click ang button.

Kayang i-compress ng podbag ang mga image na hindi ginagamit ng anumang container. Kung gayon, ipinapakita ng laki kung gaano lumiit ang image, halimbawa `3MB (−63%)`.

## Kumuha ng image

1. Pindutin ang `p`. Bubukas ang window na **Kunin ang image**. Sa kahit anong listahan, binubuksan din ito ng `Ctrl+Shift+P`.
2. Mag-type ng pangalan, halimbawa `nginx`. Sa Docker Hub, lumalabas ang mga resulta pagkatapos ng dalawang letra.
3. Pumili ng resulta gamit ang `↑` `↓` at pindutin ang `Enter`. Itatanong ng TUI ang tag. Iwanan itong walang laman para sa `latest`.

![Ang window na Kunin ang image ng podbag tui na may mga resulta mula sa Docker Hub para sa nginx](tui-pull-fil.png)

Puwede mo ring i-type ang buong pangalan kasama ang tag, halimbawa `nginx:alpine`, at pindutin ang `Enter`. Ipinapakita ng linya ng mensahe ang progreso, saka ang `Pulled nginx:alpine`.

## Kumuha mula sa ibang registry

- Pinapalitan ng `Tab` at `Shift+Tab` kung saan ka kukuha: Docker Hub, GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry o ibang registry.
- Binubuksan ng `F2` ang listahan ng mga registry. Mag-type para salain ito.
- May mga registry na kailangan ng host, halimbawa ang address ng iyong Amazon ECR. Kung gayon, may linya ng host sa window.
- Nagla-log in ang `F3` sa registry. May **Mag-log in** din ang menu ng mga aksyon (`a`): pumili ng registry at mag-log in bago ka kumuha.

Sa Docker Hub lang gumagana ang paghahanap. Sa ibang mga registry, i-type ang pangalan ng image.

## Patakbuhin, tingnan ang loob at i-scan

- Binubuksan ng `R` ang **Patakbuhin ang container** gamit ang napiling image. Ipinapakita ng [Pamahalaan ang mga container](../tui-containers/) ang form.
- Binubuksan ng `I` ang **Mga detalye ng image**. Ipinapakita nito ang mga tag at digest ng image. Sa podbag, ipinapakita rin nito ang mga file at ang mga layer: ipinapakita ng file ang layer na sumulat nito, at ipinapakita ng layer ang mga file na idinagdag o binago nito.
- Ini-scan ng `S` ang image gamit ang Trivy. I-install muna ang Trivy. Ipinapakita ng TUI ang mga package at ang mga natuklasan ayon sa severity.

## Alisin ang mga image

- Inaalis ng `d` ang napiling image. Nagtatanong muna ang TUI.
- Naglilinis ang `c`: inaalis nito ang mga image na hindi ginagamit ng anumang container. Nagtatanong muna ang TUI.

## Kopyahin ang mga image mula sa Docker

Kapag podbag ang engine, pindutin ang `M`. May **Mag-import mula sa Docker** din ang menu ng mga aksyon (`a`). Inililista nito ang mga image ng Docker. Piliin ang mga ito gamit ang `Space` at pindutin ang `Enter`. Suriin ang listahan, saka kokopyahin ng TUI ang mga ito sa podbag.

## Susunod

[Pamahalaan ang mga volume at network](../tui-volumes-networks/).
