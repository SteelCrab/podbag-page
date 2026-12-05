---
title: "Podbag Desktop · Kumuha at pamahalaan ang mga image"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, images, registry]
summary: "Maghanap sa Docker Hub, kumuha mula sa ibang mga registry, mag-log in, mag-import ng mga image mula sa Docker, tumingin sa loob ng image at alisin ang mga image na hindi mo kailangan."
image: gui-pull-fil.png
image_alt: "Ang panel na Kunin ang image ng Podbag Desktop na may mga resulta para sa nginx"
outline: "Sa gabay na ito"
draft: false
---

Buksan ang **Mga image** sa sidebar. Isang beses lang ipinapakita ng listahan ang bawat image, ayon sa ID nito. Ipinapakita ng **Pangalan** ang mga pangalan ng repository nito, at ipinapakita ng **Mga tag** ang mga tag ng mga ito. Ipinapakita rin ng listahan ang ID, ang laki at ang oras ng pagkagawa. Ipinapakita ng naka-compress na image ang laki nito sa disk at kung gaano ito lumiit. Tingnan ang [I-compress ang mga hindi ginagamit na image](../idle-image-compression/).

Hinahanap ng **Maghanap** ang mga pangalan, tag, ID at digest.

![Ang listahan ng Mga image ng Podbag Desktop](gui-images-fil.png)

**Oras** 5 minuto.

## Kumuha ng image mula sa Docker Hub

1. I-click ang **Kunin ang image**. Sa kahit anong page, puwede mo ring pindutin ang `⌘⇧P` (`Ctrl+Shift+P` sa Linux at Windows).
2. Mag-type ng pangalan, halimbawa `nginx`. Naghahanap ang panel sa Docker Hub habang nagta-type ka.
3. Pumili ng resulta gamit ang `↑` `↓` at pindutin ang `Enter`, o i-click ito. Saka pumili ng tag.

Kinukuha ng unang row ang mismong tinype mo. Puwede ka ring mag-paste ng buong reference, gaya ng `ghcr.io/owner/app:1.0`. Ipinapakita ng panel ang progreso. Kapag tapos na ang pagkuha, nasa listahan na ang image. Bumabalik nang isang hakbang ang `Esc`, saka nito isinasara ang panel.

![Ang panel na Kunin ang image ng Podbag Desktop na may mga resulta para sa nginx](gui-pull-fil.png)

## Kumuha mula sa ibang registry

I-click ang button ng registry sa kanan ng search box. **Docker Hub** ang nakalagay rito sa simula. Nakalista sa menu na **Kunin mula sa** ang GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry at marami pang iba. Mag-type sa **Maghanap** para makahanap ng isa. Para sa ibang registry, piliin ang **Aking registry…** at i-type ang address nito.

May mga registry na kailangan ng address, halimbawa `contoso.azurecr.io`. Isang beses itong itatanong ng panel, at tatandaan nito.

![Nakalista ang mga registry sa menu na Kunin mula sa](gui-registries-fil.png)

## Mag-log in sa registry

I-click ang **Mag-log in** sa tabi ng registry sa menu na **Kunin mula sa**. Ilagay ang user name mo at ang password o token mo, at i-click ang **Mag-log in**. May mga cloud registry na nagla-log in gamit ang sarili nilang command line. Kung gayon, ipinapakita ng panel ang command na patatakbuhin sa terminal, halimbawa `az acr login --name <registry-name>`.

## Mag-import ng mga image mula sa Docker

Kapag podbag ang engine at naka-install ang Docker, may **Mag-import mula sa Docker** ang **Mga image**. Nakalista rito ang mga image ng Docker. May **Nandito na** ang mga image na nasa podbag na. I-check ang mga image na gusto mo at i-click ang **Kopyahin sa podbag**. Walang nagbabago sa Docker.

![Ang window na Mag-import ng mga image mula sa Docker ng Podbag Desktop](gui-import-fil.png)

## Magpatakbo ng image

Ang **Patakbuhin** sa row ng image ay nagbubukas ng form sa pagpapatakbo na nakalagay na ang image na iyon. Tingnan ang [Magpatakbo ng container](../gui-containers/).

## Tingnan at alisin ang mga image

I-click ang image para buksan ang mga detalye nito. May limang tab ang mga detalye.

- **Impormasyon:** ang mga tag, ang laki at ang mga container na gumagamit ng image.
- **Buong data:** lahat ng alam ng engine tungkol sa image, bilang JSON.
- **Seguridad:** inililista ng **I-scan ang image** ang mga package at ang mga kilalang vulnerability. Kailangan nito ang [Trivy](https://trivy.dev/).
- **Mga file:** ang bawat file at ang laki nito. I-click ang file para makita ang mga image na may parehong file, ang layer na pinagmulan nito at ang build command ng layer na iyon.
- **Mga layer:** pumili ng layer para makita ang mga file na idinagdag o binago nito.

Lumalabas ang **Mga file** at **Mga layer** kapag kaya ng engine ang mga ito. Kaya ito ng podbag.

![Ang tab na Mga file ng image na nginx:alpine sa Podbag Desktop](gui-image-files-fil.png)

Inaalis ng **Alisin** ang image. Inaalis ng **Linisin** ang lahat ng image na hindi ginagamit ng anumang container. Nagtatanong muna ang app.

## Susunod

[Mga volume at network](../gui-volumes-networks/).
