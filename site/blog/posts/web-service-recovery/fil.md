---
title: "Podbag Training · Ayusin ang web server gamit ang mga log"
date: 2026-11-25
author: team
categories: [how-to]
tags: [cli, containers, desktop, logs, training]
summary: "Gamitin ang mga startup log para mahanap ang nawawalang setting, at tiyaking sumasagot ang naayos na service."
image: logs-step-en.png
image_alt: "Ipinapakita ng Training ang command sa pagbasa ng startup log"
outline: "Daloy ng pagsasanay"
draft: false
---

Maaaring lumabas agad ang web server kapag sinuri ng startup script nito ang kinakailangang setting. Sa module na ito, hahanapin mo ang nawawalang setting sa mga log ng container. Pagkatapos, titiyakin mo sa browser na naayos na ito.

**Oras** 10–15 minuto. Sumusunod ang module na ito sa [Palitan at linisin ang web service](../web-service-lifecycle/).

![Lumalabas ang unang lab-web dahil walang SITE_TITLE, at sinasabi iyon ng log nito; nakukuha ng pangalawang lab-web ang setting at naghahain ito sa 127.0.0.1:18082](architecture-fil-light.svg)

## Simulan ang module

Kailangan mo ang Podbag Desktop at ang CLI, bersyon 0.4.0 o mas bago.

Buksan ang **Training** sa Podbag Desktop at piliin ang **Ayusin ang web server gamit ang mga log**. Lalabas ang mga bagong module pagkatapos ng **I-refresh**. Patakbuhin sa terminal mo ang command sa pagsisimula na ipinapakita nito.

```sh
podbag lab start web-service-recovery
```

Magpatuloy kapag lumabas ang prompt na `training $`. May sariling image store ang practice session, at wala itong laman sa simula.

![Inililista ng Training ang mga hakbang sa pag-aayos at ipinapakita ang command sa pagsisimula](start-en.png)

Para gawin ang mga hakbang sa TUI sa halip na sa Podbag Desktop, idagdag ang `--tui`.

```sh
podbag lab start web-service-recovery --tui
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

## Patakbuhin ang server at siyasatin ang pagkabigo

Kopyahin ang command mula sa Training. Nagsisimula ang server sa background at hinahanap nito ang environment variable na `SITE_TITLE`. Hindi itinatakda ng command na ito ang setting. Kaya lumalabas ang startup script na may code na `1`.

```sh
podbag run -d --name lab-web --network none docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

Buksan ang **Mga practice container → lab-web**. Hanapin ang `Exited (1)` sa detalye ng container. Lilipat ang Training sa hakbang ng log kapag binuksan mo ang container na ito.

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web**.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container** at pindutin ang `Enter`.

Sa terminal, ipinapakita ng `podbag ps -a` ang `Exited (1)` sa column na STATUS. Sa Desktop o sa TUI tinatapos ang hakbang na ito.

![Ipinapakita ng detalye sa Mga practice container na lumabas ang lab-web na may code na 1](failed-en.png)

## Basahin ang startup log

Bumalik sa parehong terminal. Sinasabi ng log kung aling setting ang kailangan ng proseso.

```sh
podbag logs lab-web
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Mga log**.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container** at pindutin ang `l`.

![Naka-highlight sa Training ang command ng log pagkatapos siyasatin ang lumabas na container](logs-step-en.png)

![Iniuulat ng terminal na SITE_TITLE is required](terminal-logs-en.png)

## Ibigay ang nawawalang setting

Alisin ang nabigong container para magamit ulit ang pangalan nito. Pagkatapos, patakbuhin ang command na nasa Training. Itinatakda ng option na `-e` ang `SITE_TITLE` sa loob ng bagong container. Gamitin ang port na nasa Training kung gamit na ang default na `18082`.

```sh
podbag rm lab-web
```

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container**, pindutin ang `d`, saka ang `y`.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18082:8080 -e 'SITE_TITLE=Recovered Podbag site' docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## Tiyakin ang naayos na server

Pumunta sa **Mga practice container → lab-web → Tingnan ang mga port**. Piliin ang **Buksan sa browser**. Ipinapakita ng page ang **Recovered Podbag site**. Sinusuri ng Podbag kung may tugon na HTTP 200 at ang inaasahang title.

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Tingnan ang mga port**.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container** at pindutin ang `Enter`.
- **Sa Podbag Desktop:** Piliin ang **Buksan sa browser**.
- **Sa TUI:** Buksan ang `http://127.0.0.1:18082/` sa browser. Kapag lumabas ang page, pindutin ang `o`.

Sa terminal, ipinapakita ng `podbag ps` ang parehong mapping sa column na PORTS: `127.0.0.1:18082->8080/tcp`. Sa Desktop o sa TUI tinatapos ang hakbang na ito.

![Ipinapakita ng detalye ng tumatakbong server ang localhost address at ang button ng browser](ports-en.png)

![Ipinapakita ng naayos na page ang Recovered Podbag site](page-en.png)

## Maglinis at tapusin

Ihinto ang `lab-web` gamit ang `podbag stop lab-web`, o sa Desktop o sa TUI. Alisin ang container sa parehong terminal at tapusin ang session.

- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Ihinto**. Ang button na Ihinto ay ang icon na □ sa dulong kanan ng hanay ng `lab-web`.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container** at pindutin ang `x`.
- **Sa Podbag Desktop:** Piliin ang **Mga practice container → lab-web → Alisin** at kumpirmahin.
- **Sa TUI:** Piliin ang `lab-web` sa **Mga container**, pindutin ang `d`, saka ang `y`.

```sh
podbag stop lab-web
podbag rm lab-web
exit
```

Naaalis ang mga pansamantalang resource ng practice. Ipinapakita ng Training na tapos na ang module.

![Itinatala ng Training ang natapos na recovery lab](complete-en.png)

[Susunod na Training module · Ikonekta ang dalawang container gamit ang pangalan](../container-network/)
