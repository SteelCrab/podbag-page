---
title: "Podbag TUI · Simulan ang TUI at basahin ang screen"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, terminal]
summary: "Buksan ang podbag tui. Basahin ang itaas na linya, ang mga listahan at ang mga detalye. Gumalaw gamit ang keyboard o ang mouse."
image: tui-start-fil.png
image_alt: "Ang podbag tui na may mga card ng resource, ang listahan ng Mga container at ang mga detalye ng container na web"
outline: "Sa gabay na ito"
draft: false
---

Ang `podbag tui` ay dashboard sa terminal. Ipinapakita nito ang iyong mga container, image, volume at network. Gumagamit ka ng mga key para gumawa sa mga ito. Hindi nito kailangan ng window, kaya gumagana rin ito sa SSH.

**Oras** 5 minuto.

## Simulan ang TUI

Patakbuhin ang command na ito sa terminal.

```sh
podbag tui
```

Kumokonekta ang TUI sa engine ng podbag. Sa macOS, hindi nito sinisimulan ang VM na nakahinto o nasa **Sleep mode**. Pindutin ang `V` para simulan ito. Para gumamit ng ibang engine sa isang takbo lang, idagdag ang `--engine`. Ang mga value ay `podbag`, `docker`, `podman`, `kiri`, `context:NAME` at `unix:///path`.

```sh
podbag tui --engine docker
```

Kasya ang TUI sa terminal na 80×24. Sa malapad na terminal, mas marami ang ipinapakita nito: mga card na may icon para sa apat na listahan, at ang mga detalye sa tabi ng listahan.

## Basahin ang screen

![Ang podbag tui na may mga card ng resource, ang listahan ng Mga container at ang mga detalye ng container na web](tui-start-fil.png)

- **Itaas na linya:** ang bersyon ng podbag, ang engine (pindutin ang `E` para palitan ito), at kung saan pumupunta ang command na `docker` (`docker → podbag`). Sa kanan, ang `● live` ay nangangahulugang natatanggap ng TUI ang mga event ng engine. Ang `○ polling` ay nangangahulugang binabasa nito ang mga listahan bawat 2 segundo.
- **Mga card:** Mga container, Mga image, Mga volume at Mga network. May bilang ang bawat isa. Sa makitid na terminal, mga tab ang mga ito.
- **Linya ng VM:** sa macOS, kapag podbag ang engine: ang estado ng VM, ang mga tumatakbong container, ang CPU at ang memory.
- **Mga button:** ang mga pangunahing aksyon ng bukas na listahan, halimbawa **Patakbuhin ang container**, **Ihinto ang VM** at **I-refresh**. Pindutin ang key o i-click ang button.
- **Listahan:** ang mga row ng bukas na listahan. Naka-highlight ang napiling row. Sa Mga container, berde ang status kapag tumatakbo ang container.
- **Mga detalye:** ang napiling row, sa tabi ng listahan. Sa makitid na terminal, lumalabas ang mga ito sa ilalim ng listahan.
- **Mga page:** mga button para sa mga page, mula **F6** Kubernetes hanggang **F12** Mga builder.
- **Linya ng mensahe:** ang resulta ng huling aksyon, isang error, o ang address ng engine.
- **Linya ng mga key:** ang mga key ng screen na ito. Puwede mo itong i-click.

## Gumalaw sa screen

| Key | Ano ang ginagawa nito |
|---|---|
| `1`–`4`, `Tab`, `←` `→` | Magbukas ng ibang listahan |
| `↑` `↓` o `k` `j` | Lumipat nang isang row |
| `PgUp` `PgDn` | Lumipat nang sampung row |
| `Home` `End` o `g` `G` | Pumunta sa una o sa huling row |
| `Alt+←` `Alt+→` | Bumalik o umabante sa mga listahan, detalye at log na binuksan mo |
| `/`, `Ctrl+F` o `Ctrl+K` | Maghanap sa listahan. Pinapanatili ng `Enter` ang paghahanap. Binubura ito ng `Esc` |
| `Enter` o `i` | Ipakita ang lahat ng detalye. Bumabalik ang `Esc` |
| `a` o `F2` | Buksan ang menu ng mga aksyon |
| `F5` | I-refresh |
| `N` | Ipakita ang mga resulta ng huling 50 gawain |

Tumitingin ang paghahanap sa mga pangalan, sa ibang mga column at sa mga ID.

## Ipakita ang sidebar

Pindutin ang `b`. Ipinapakita ng sidebar ang apat na listahan at ang mga page: **F6** Kubernetes, **F7** Ilipat, **F8** Mga tutorial, **F9** Mga setting, **F10** Mga modelo, **F11** Mga extension at **F12** Mga builder. Mawawala na ang mga button ng page sa ilalim ng listahan. Pinapakitid o pinapalapad ito ng `[` at `]`. Tinatandaan ng TUI ang pinili mo. Kailangan ng sidebar ang terminal na may lapad na 56 column o higit pa.

## Gamitin ang mouse

Naka-on ang mouse kapag nagsimula ang TUI. Mag-click ng card, row, button, item sa sidebar o key sa linya ng mga key. Mag-double-click ng row para ipakita ang lahat ng detalye nito. Sa menu, mag-double-click ng row para buksan ito. Inililipat ng wheel ang napili. Pindutin ang `m` para i-off o i-on ang mouse. O simulan ang TUI gamit ang `podbag tui --no-mouse`.

## Ipakita ang mga key at umalis

Pindutin ang `?` para ipakita ang mga key. Isinasara ng kahit anong key ang window na ito.

![Ang window na Mga key ng podbag tui](tui-help-fil.png)

Pindutin ang `q` para umalis. Umaalis din ang `Ctrl+C`.

## Susunod

[Pamahalaan ang mga container](../tui-containers/) gamit ang mga key ng listahan ng Mga container.
