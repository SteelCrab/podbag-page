---
title: "Podbag Training · Palitan at linisin ang web service"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Palitan ang tumatakbong web service nang hindi nawawala ang laman nito."
image: gui-ports-en.png
image_alt: "Palitan at linisin ang web service"
outline: "Daloy ng pagsasanay"
draft: false
---

Palitan ang tumatakbong web service nang hindi nawawala ang laman nito. Gamitin ang parehong volume at lokal na address bago at pagkatapos ng pagpapalit.

**Oras** 15 minuto

![Isinusulat ng site-v1 ang page sa volume na site-data at pinapalitan ito ng site-v2, na naghahain ng parehong page sa 127.0.0.1:18081](architecture-fil-light.svg)

## Kurso para sa baguhan

[Patakbuhin ang iyong unang container](../container-basics/) → [Buksan ang web server sa browser](../web-basics/) → [Panatilihin ang mga file sa pagitan ng mga container](../volume-persistence/) → **Palitan at linisin ang web service**

## Simulan ang practice session

Kailangan mo ang Podbag Desktop at ang CLI, bersyon 0.4.0 o mas bago.

Buksan ang **Training** sa Podbag Desktop at piliin ang **Palitan at linisin ang web service**. Lalabas ang mga bagong module pagkatapos ng **I-refresh**. Patakbuhin sa terminal mo ang command sa pagsisimula na ipinapakita nito.

```sh
podbag lab start web-service-lifecycle
```

Magpatuloy kapag lumabas ang prompt na `training $`. May sariling image store ang practice session, at wala itong laman sa simula.

![Simulan ang practice session](start-en.png)

Para gawin ang mga hakbang sa TUI sa halip na sa Podbag Desktop, idagdag ang `--tui`.

```sh
podbag lab start web-service-lifecycle --tui
```

Sa TUI, pindutin ang `:` para buksan ang training shell sa isang hakbang na command. I-type ang `exit` para bumalik sa TUI. Pindutin ang `q` para tapusin ang practice session.

Kung gamit na ang default na port, gamitin ang port na nasa Training. Pareho ang port sa command at sa address ng browser.

## I-pull ang image

Walang laman ang image store sa simula ng practice session. Tumatakbo ang mga container sa module na ito mula sa `docker.io/library/busybox:1.37.0`, kaya i-pull muna ito.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → I-pull ang docker.io/library/busybox:1.37.0**.
- **Sa TUI:** Buksan ang **Mga image**, pindutin ang `p`, i-type ang `docker.io/library/busybox:1.37.0` at pindutin ang `Enter`.

Sinusuri ng Podbag na naka-store ang image.

![Ang button na I-pull ang docker.io/library/busybox:1.37.0 sa Mga practice container](gui-pull-en.png)

## Gumawa ng volume ng site

Gumawa ng `site-data` para paglagyan ng web page.

```sh
podbag volume create site-data
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice volume → Gumawa ng volume na site-data**.
- **Sa TUI:** Buksan ang **Mga volume**, pindutin ang `v`, i-type ang `site-data` at pindutin ang `Enter`.

![Gumawa ng volume ng site](create-en.png)

## Simulan ang unang server

Simulan ang `site-v1`. Isinusulat nito ang `index.html` sa volume at inihahain ito sa na-publish na port. Ang default ay `18081` sa computer mo.

```sh
podbag run -d --name site-v1 -p 127.0.0.1:18081:8080 -v site-data:/site docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "My Podbag site" > /site/index.html && exec httpd -f -p 8080 -h /site'
```

![Simulan ang unang server](runFirst-en.png)

## Tingnan ang mga port ng unang server

Piliin ang **Mga practice container → site-v1 → Tingnan ang mga port**. Tingnan ang address sa panel ng detalye.

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → site-v1 → Tingnan ang mga port**.
- **Sa TUI:** Piliin ang `site-v1` sa **Mga container** at pindutin ang `Enter`.

Sa terminal, ipinapakita ng `podbag ps` ang parehong mapping sa column na PORTS: `127.0.0.1:18081->8080/tcp`. Sa Desktop o sa TUI tinatapos ang hakbang na ito.

![Tingnan ang mga port ng unang server](ports-en.png)

![Tingnan ang mga port ng unang server](gui-ports-en.png)

## Buksan ang page ng unang server

Piliin ang **Buksan sa browser**. Tiyaking ipinapakita ng page ang **My Podbag site**.

- **Sa Podbag Desktop:** Piliin ang **Buksan sa browser**.
- **Sa TUI:** Buksan ang `http://127.0.0.1:18081/` sa browser. Kapag lumabas ang page, pindutin ang `o`.

![Buksan ang page ng unang server](browser-en.png)

![Buksan ang page ng unang server](web-browser-en.png)

## Ihinto ang unang server

Pinapahinto ng `stop` ang tumatakbong container. Hindi nabubura ang container. Nananatili ito sa state na `exited`. Patakbuhin ang command, o ihinto ito sa Desktop o sa TUI.

```sh
podbag stop site-v1
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → site-v1 → Ihinto**. Ang button na Ihinto ay ang icon na □ sa dulong kanan ng hanay ng `site-v1`.
- **Sa TUI:** Piliin ang `site-v1` sa **Mga container** at pindutin ang `x`.

Sinusuri ng Podbag na huminto na ang `site-v1`.

![Ihinto ang unang server](stop-en.png)

![Ihinto ang unang server](gui-stop-en.png)

## Alisin ang unang server

Patakbuhin ang command sa pag-alis. Mawawala ang container at mananatili ang `site-data` sa practice session.

```sh
podbag rm site-v1
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → site-v1 → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `site-v1` sa **Mga container**, pindutin ang `d`, saka ang `y`.

![Alisin ang unang server](remove-en.png)

## Simulan ang pamalit na server

Simulan ang `site-v2` sa parehong port. I-mount ang `site-data` bilang read-only. Ginagamit ng server ang page na nasa volume na.

```sh
podbag run -d --name site-v2 -p 127.0.0.1:18081:8080 -v site-data:/site:ro docker.io/library/busybox:1.37.0 httpd -f -p 8080 -h /site
```

![Simulan ang pamalit na server](runReplacement-en.png)

## Tingnan ang mga port ng pamalit na server

Piliin ang **Mga practice container → site-v2 → Tingnan ang mga port**. Tiyaking pareho ang address sa unang server.

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → site-v2 → Tingnan ang mga port**.
- **Sa TUI:** Piliin ang `site-v2` sa **Mga container** at pindutin ang `Enter`.

Sa terminal, ipinapakita ng `podbag ps` ang parehong mapping sa column na PORTS: `127.0.0.1:18081->8080/tcp`. Sa Desktop o sa TUI tinatapos ang hakbang na ito.

![Tingnan ang mga port ng pamalit na server](portsReplacement-en.png)

![Tingnan ang mga port ng pamalit na server](gui-ports-replacement-en.png)

## Buksan ang page ng pamalit na server

Piliin ulit ang **Buksan sa browser**. Ipinapakita pa rin ng page ang **My Podbag site**. Sinusuri ng Desktop ang tugon gamit ang bagong request.

- **Sa Podbag Desktop:** Piliin ang **Buksan sa browser**.
- **Sa TUI:** Buksan ang `http://127.0.0.1:18081/` sa browser. Kapag lumabas ang page, pindutin ang `o`.

![Buksan ang page ng pamalit na server](browserReplacement-en.png)

![Buksan ang page ng pamalit na server](web-browserReplacement-en.png)

## Ihinto ang pamalit na server

Pinapahinto ng `stop` ang tumatakbong container. Hindi nabubura ang container. Nananatili ito sa state na `exited`. Patakbuhin ang command, o ihinto ito sa Desktop o sa TUI.

```sh
podbag stop site-v2
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → site-v2 → Ihinto**. Ang button na Ihinto ay ang icon na □ sa dulong kanan ng hanay ng `site-v2`.
- **Sa TUI:** Piliin ang `site-v2` sa **Mga container** at pindutin ang `x`.

Sinusuri ng Podbag na huminto na ang `site-v2`.

![Ihinto ang pamalit na server](stopReplacement-en.png)

![Ihinto ang pamalit na server](gui-stop-replacement-en.png)

## Alisin ang pamalit na server

Alisin ang nakahintong container sa parehong terminal.

```sh
podbag rm site-v2
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → site-v2 → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `site-v2` sa **Mga container**, pindutin ang `d`, saka ang `y`.

![Alisin ang pamalit na server](removeReplacement-en.png)

## Buksan ang detalye ng volume ng site

Ipinapakita ng `volume inspect` ang mga detalye ng volume, gaya ng pangalan at mount point nito. Patakbuhin ang command, o buksan ang volume sa Desktop o sa TUI.

```sh
podbag volume inspect site-data
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice volume → site-data**.
- **Sa TUI:** Piliin ang `site-data` sa **Mga volume** at pindutin ang `Enter`.

Sinusuri ng Podbag na nasa mga detalye ang `site-data`.

![Buksan ang detalye ng volume ng site](inspect-en.png)

![Buksan ang detalye ng volume ng site](gui-inspect-en.png)

## Burahin ang volume ng site

Binubura ng `volume rm` ang volume at ang mga file sa loob nito. Patakbuhin ang command, o burahin ito sa Desktop o sa TUI. Sa Desktop, tiyaking `site-data` ang nakasulat sa dialog.

```sh
podbag volume rm site-data
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice volume → site-data → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `site-data` sa **Mga volume**, pindutin ang `d`, saka ang `y`.

Sinusuri ng Podbag na wala na ang `site-data`.

![Burahin ang volume ng site](delete-en.png)

![Burahin ang volume ng site](gui-delete-en.png)

## Tingnan ang listahan ng container

Ilista ang lahat ng container sa practice session. Walang laman ang listahan.

```sh
podbag ps -a
```

![Tingnan ang listahan ng container](checkContainers-en.png)

## Tingnan ang listahan ng volume

Ilista ang mga practice volume. Walang laman ang listahan.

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

[Susunod na Training module · Ayusin ang web server gamit ang mga log](../web-service-recovery/)
