---
title: "Podbag Training · Buksan ang web server sa browser"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Nakikinig ang web server sa isang port sa loob ng container nito."
image: gui-ports-en.png
image_alt: "Buksan ang web server sa browser"
outline: "Daloy ng pagsasanay"
draft: false
---

Nakikinig ang web server sa isang port sa loob ng container nito. Kapag ini-publish mo ang port, makakakuha ang browser mo ng address sa computer mo. Sa module na ito, magagamit lang ang address sa computer na ito.

**Oras** 10 minuto

![Binubuksan ng browser ang 127.0.0.1:18080, na papunta sa port 8080 ng web server na lab-web sa practice session](architecture-fil-light.svg)

## Kurso para sa baguhan

[Patakbuhin ang iyong unang container](../container-basics/) → **Buksan ang web server sa browser** → [Panatilihin ang mga file sa pagitan ng mga container](../volume-persistence/) → [Palitan at linisin ang web service](../web-service-lifecycle/)

## Simulan ang practice session

Kailangan mo ang Podbag Desktop at ang CLI, bersyon 0.4.0 o mas bago.

Buksan ang **Training** sa Podbag Desktop at piliin ang **Buksan ang web server sa browser**. Lalabas ang mga bagong module pagkatapos ng **I-refresh**. Patakbuhin sa terminal mo ang command sa pagsisimula na ipinapakita nito.

```sh
podbag lab start web-basics
```

Magpatuloy kapag lumabas ang prompt na `training $`. May sariling image store ang practice session, at wala itong laman sa simula.

![Simulan ang practice session](start-en.png)

Para gawin ang mga hakbang sa TUI sa halip na sa Podbag Desktop, idagdag ang `--tui`.

```sh
podbag lab start web-basics --tui
```

Sa TUI, pindutin ang `:` para buksan ang training shell sa isang hakbang na command. I-type ang `exit` para bumalik sa TUI. Pindutin ang `q` para tapusin ang practice session.

Kung gamit na ang default na port, gamitin ang port na nasa Training. Pareho ang port sa command at sa address ng browser.

## I-pull ang image

Tumatakbo ang container mula sa isang image. Nasa image ang program at ang mga file nito. Walang laman ang image store ng practice session, kaya i-pull muna ang image bago patakbuhin ang web server.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → I-pull ang docker.io/library/busybox:1.37.0**.
- **Sa TUI:** Buksan ang **Mga image**, pindutin ang `p`, i-type ang `docker.io/library/busybox:1.37.0` at pindutin ang `Enter`.

Ang `docker.io` ay ang Docker Hub. Sinusuri ng Podbag na naka-store ang image na `docker.io/library/busybox:1.37.0`.

![Ang button na I-pull ang docker.io/library/busybox:1.37.0 sa Mga practice container](gui-pull-en.png)

## Patakbuhin ang web server

Kopyahin ang command ng kasalukuyang hakbang. Pinapatakbo nito ang BusyBox at inihahain ang file na `/www/index.html`. Ginagamit nito ang image mula sa naunang hakbang, kaya walang dina-download ulit.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18080:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Podbag Training" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

![Patakbuhin ang web server](runWeb-en.png)

## Tingnan ang port mapping sa Desktop

Buksan ang **Mga practice container → lab-web → Tingnan ang mga port**. Ang default na mapping ay `127.0.0.1:18080 → 8080/tcp`. Sa computer mo ang unang port. Sa container ang pangalawa.

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Tingnan ang mga port**.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container** at pindutin ang `Enter`.

Sa terminal, ipinapakita ng `podbag ps` ang parehong mapping sa column na PORTS: `127.0.0.1:18080->8080/tcp`. Sa Desktop o sa TUI tinatapos ang hakbang na ito.

![Tingnan ang port mapping sa Desktop](ports-en.png)

![Tingnan ang port mapping sa Desktop](gui-ports-en.png)

## Buksan ang page sa browser

Piliin ang **Buksan sa browser**. Ipinapakita ng page ang **Podbag Training**. Sinusuri ng Desktop na nagbabalik ang lokal na address ng HTTP 200 at ng inaasahang text.

- **Sa Podbag Desktop:** Piliin ang **Buksan sa browser**.
- **Sa TUI:** Buksan ang `http://127.0.0.1:18080/` sa browser. Kapag lumabas ang page, pindutin ang `o`.

![Buksan ang page sa browser](browser-en.png)

![Buksan ang page sa browser](web-browser-en.png)

## Ihinto ang web server

Pinapahinto ng `stop` ang tumatakbong container. Hindi nabubura ang container. Nananatili ito sa state na `exited`. Patakbuhin ang command, o ihinto ito sa Desktop o sa TUI.

```sh
podbag stop lab-web
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Ihinto**. Ang button na Ihinto ay ang icon na □ sa dulong kanan ng hanay ng `lab-web`.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container** at pindutin ang `x`.

Sinusuri ng Podbag na huminto na ang `lab-web`.

![Ipinapakita ng hakbang na Ihinto ang web server ang daan sa Desktop at ang command na podbag stop lab-web](stop-en.png)

![Ang button na Ihinto sa dulong kanan ng hanay ng lab-web sa Mga practice container](gui-stop-en.png)

## Alisin ang nakahintong container

Patakbuhin ang command sa pag-alis sa parehong terminal. Lalabas ang susunod na hakbang kapag wala na ang `lab-web`.

```sh
podbag rm lab-web
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container**, pindutin ang `d`, saka ang `y`.

![Alisin ang nakahintong container](remove-en.png)

## Tapusin ang practice session

Patakbuhin ang command sa huling hakbang. Itatala ng Training ang pagkumpleto pagkatapos maalis ang practice environment.

```sh
exit
```

![Tapusin ang practice session](finish-en.png)

![Ipinapakita ng Training na tapos ang lahat ng hakbang](complete-en.png)

[Susunod na module · Panatilihin ang mga file sa pagitan ng mga container](../volume-persistence/)
