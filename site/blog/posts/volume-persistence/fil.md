---
title: "Podbag Training · Panatilihin ang mga file sa pagitan ng mga container"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Nag-iimbak ang volume ng mga file na nananatili kahit maalis ang container."
image: read-en.png
image_alt: "Panatilihin ang mga file sa pagitan ng mga container"
outline: "Daloy ng pagsasanay"
draft: false
---

Nag-iimbak ang volume ng mga file na nananatili kahit maalis ang container. Panoorin ang animation. Pagkatapos, subukan ang parehong pagkakasunod gamit ang `app-a` at `app-b`.

**Oras** 15 minuto

![Isinusulat ng app-a ang note.txt sa volume na training-data at binabasa ito ng app-b; nananatili ang volume pagkatapos maalis ang dalawang container](architecture-fil-light.svg)

## Kurso para sa baguhan

[Patakbuhin ang iyong unang container](../container-basics/) → [Buksan ang web server sa browser](../web-basics/) → **Panatilihin ang mga file sa pagitan ng mga container** → [Palitan at linisin ang web service](../web-service-lifecycle/)

[![Nananatili ang volume kahit palitan ang container](volume-life.webp)](volume-life.mp4)

## Simulan ang practice session

Kailangan mo ang Podbag Desktop at ang CLI, bersyon 0.4.0 o mas bago.

Buksan ang **Training** sa Podbag Desktop at piliin ang **Panatilihin ang mga file sa pagitan ng mga container**. Lalabas ang mga bagong module pagkatapos ng **I-refresh**. Patakbuhin sa terminal mo ang command sa pagsisimula na ipinapakita nito.

```sh
podbag lab start volume-persistence
```

Magpatuloy kapag lumabas ang prompt na `training $`. May sariling image store ang practice session, at wala itong laman sa simula.

![Simulan ang practice session](start-en.png)

Para gawin ang mga hakbang sa TUI sa halip na sa Podbag Desktop, idagdag ang `--tui`.

```sh
podbag lab start volume-persistence --tui
```

Sa TUI, pindutin ang `:` para buksan ang training shell sa isang hakbang na command. I-type ang `exit` para bumalik sa TUI. Pindutin ang `q` para tapusin ang practice session.

## I-pull ang image

Walang laman ang image store sa simula ng practice session. Tumatakbo ang mga container sa module na ito mula sa `docker.io/library/busybox:1.37.0`, kaya i-pull muna ito.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → I-pull ang docker.io/library/busybox:1.37.0**.
- **Sa TUI:** Buksan ang **Mga image**, pindutin ang `p`, i-type ang `docker.io/library/busybox:1.37.0` at pindutin ang `Enter`.

Sinusuri ng Podbag na naka-store ang image.

![Ang button na I-pull ang docker.io/library/busybox:1.37.0 sa Mga practice container](gui-pull-en.png)

## Gumawa ng volume

Gumawa ng named volume na `training-data` sa practice session.

```sh
podbag volume create training-data
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice volume → Gumawa ng volume na training-data**.
- **Sa TUI:** Buksan ang **Mga volume**, pindutin ang `v`, i-type ang `training-data` at pindutin ang `Enter`.

![Gumawa ng volume](create-en.png)

## Magsulat ng file mula sa app-a

Ikinokonekta ng `-v training-data:/data` ang volume sa container. Isinusulat ng command ang `note.txt` at saka lalabas ang `app-a`.

```sh
podbag run --name app-a --network none -v training-data:/data docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "hello from app-a" > /data/note.txt'
```

![Magsulat ng file mula sa app-a](write-en.png)

## Alisin ang app-a

Alisin ang nakahintong container. Mananatili ang volume sa practice session.

```sh
podbag rm app-a
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → app-a → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `app-a` sa **Mga container**, pindutin ang `d`, saka ang `y`.

![Alisin ang app-a](removeWriter-en.png)

## Basahin ang file mula sa app-b

Ini-mount ng `app-b` ang parehong volume. Ginagawang read-only ng suffix na `:ro` ang volume. Ipinapakita ng terminal ang `hello from app-a`.

```sh
podbag run --name app-b --network none -v training-data:/data:ro docker.io/library/busybox:1.37.0 cat /data/note.txt
```

![Basahin ang file mula sa app-b](read-en.png)

![Basahin ang file mula sa app-b](terminal-read-en.png)

## Alisin ang app-b

Alisin ang pangalawang container para mapalaya ang volume bago mo ito burahin.

```sh
podbag rm app-b
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → app-b → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `app-b` sa **Mga container**, pindutin ang `d`, saka ang `y`.

![Alisin ang app-b](removeReader-en.png)

## Buksan ang detalye ng volume

Ipinapakita ng `volume inspect` ang mga detalye ng volume, gaya ng pangalan at mount point nito. Patakbuhin ang command, o buksan ang volume sa Desktop o sa TUI.

```sh
podbag volume inspect training-data
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice volume → training-data**.
- **Sa TUI:** Piliin ang `training-data` sa **Mga volume** at pindutin ang `Enter`.

Sinusuri ng Podbag na nasa mga detalye ang `training-data`.

![Buksan ang detalye ng volume](inspect-en.png)

![Buksan ang detalye ng volume](gui-inspect-en.png)

## Burahin ang volume

Binubura ng `volume rm` ang volume at ang mga file sa loob nito. Patakbuhin ang command, o burahin ito sa Desktop o sa TUI. Sa Desktop, tiyaking `training-data` ang nakasulat sa dialog.

```sh
podbag volume rm training-data
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice volume → training-data → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `training-data` sa **Mga volume**, pindutin ang `d`, saka ang `y`.

Sinusuri ng Podbag na wala na ang `training-data`.

![Burahin ang volume](delete-en.png)

![Burahin ang volume](gui-delete-en.png)

## Tingnan ang listahan ng volume

Bumalik sa parehong terminal. Wala na ang `training-data` sa listahan ng volume.

```sh
podbag volume ls
```

![Tingnan ang listahan ng volume](checkVolumes-en.png)

## Tapusin ang practice session

Patakbuhin ang command sa huling hakbang. Itatala ng Training ang pagkumpleto pagkatapos maalis ang practice environment.

```sh
exit
```

![Tapusin ang practice session](finish-en.png)

![Ipinapakita ng Training na tapos ang lahat ng hakbang](complete-en.png)

[Susunod na module · Palitan at linisin ang web service](../web-service-lifecycle/)
