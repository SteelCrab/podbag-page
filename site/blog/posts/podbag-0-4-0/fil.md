---
title: "Podbag 0.4.0"
date: 2026-11-29
author: team
categories: [announcements]
tags: [release, desktop, training, images, networking]
summary: "Ang Podbag Desktop na mismo ang gumuguhit ng window nito gamit ang GPU, at nagpapatakbo ito ng container mula sa isang form. Galing sa podbag.dev ang mga module ng Training, at kaya nang i-compress ng podbag ang mga image na hindi mo ginagamit."
image: card-fil.png
image_alt: "Podbag 0.4.0"
draft: false
---

Narito na ang Podbag 0.4.0. May bagong interface ang Podbag Desktop, may 27 module na ang Training, at may image compression, mga opsyon sa network at DNS, at managed BuildKit na ang engine.

## Bagong Podbag Desktop

Ang Podbag Desktop na mismo ang gumuguhit ng interface nito gamit ang GPU: Metal, Direct3D 12, Vulkan o OpenGL. Hindi na ito nagpapakita ng web page sa isang WebView. Para malaman kung bakit, basahin ang [isang screen sa GPUI at Tauri](/blog/gpui-tauri-desktop-ui/) at ang [dalawang port ng Desktop](/blog/rust-ui-layer-vs-gpui/).

- Pareho pa rin ang mga page, dialog, tray item at setting, sa parehong 7 wika.
- Dala mula sa 0.3.x ang mga setting mo, ang pagbukas sa pag-log in, at ang mga sagot mo sa mga tanong ng app.
- **Linux.** Hindi na kailangan ng app ang WebKitGTK o libxdo. Ang Mesa o ang driver ng GPU mo ang gumuguhit ng window.
- **Windows.** Hindi na nagda-download ng WebView2 ang installer. Pinapalitan nito ang 0.3.x sa parehong lugar, na may parehong folder, mga shortcut at pagbukas sa pag-log in.
- **macOS.** May karaniwang title bar ang window. Para ilipat ang window, i-drag ang title bar, hindi ang toolbar.
- Hindi pa nababasa ng mga screen reader ang window.

## Magpatakbo ng container mula sa Desktop

Piliin ang **Patakbuhin ang container** sa page na **Mga container**, o magpatakbo ng image mula sa page na **Mga image**. Tumatanggap ang form ng image, pangalan, mga port, mga environment variable, mga volume, command, restart policy at ang opsyon sa auto-remove. Pinu-pull ng Desktop ang image kung wala pa ito, at binubuksan nito ang mga log ng container pagkatapos itong magsimula. [Pamahalaan ang mga container sa Desktop](/blog/gui-containers/)

![Ang form na Patakbuhin ang container sa Podbag Desktop 0.4.0, may nginx:alpine, port 8080 papunta sa 80 at isang read-only na volume](desktop-run-fil.png "Magpatakbo ng container mula sa isang form.")

Bago rin sa Desktop:

- Hanapin ang **Mga setting** ayon sa pangalan.
- I-configure ang mga opsyon ng engine, mga default ng network at DNS, mga registry proxy, mga notification ng task at mga Buildx builder.
- Sa macOS, i-configure ang mga shared folder, mga synchronized share at ang disk ng VM.
- Gumawa ng pribadong lokal na Kind cluster, at tingnan ang mga OpenShift Route.
- Suriin ang seguridad ng image, magpatakbo ng mga lokal na model at mag-install ng mga declarative extension.

## Training mula sa podbag.dev

Galing na sa [catalog sa podbag.dev](/training/) ang mga module ng Training. Lumalabas ang mga bagong module kahit walang bagong podbag. Nire-refresh ng Desktop ang catalog pagsimula nito, pagbukas mo ng **Training**, at pagpili mo ng **I-refresh**. Nire-refresh din ito ng `podbag lab list`.

- May 27 module: mga container, image, volume, network, build, registry, Compose at iba pa.
- Gawin ang bawat hakbang sa Podbag Desktop o sa TUI. Ipinapakita ng bawat gabay ang dalawang paraan. Para sa TUI, patakbuhin ang `podbag lab start <id> --tui`.
- Isang data file ang module. Sinusuri ito ng podbag gamit ang SHA-256 ng catalog, at hindi kailanman nagpapatakbo ng command mula rito.
- Kahit offline, nananatili ang mga naka-install na module. Tapos pa rin ang natapos na module pagkatapos ng update.

![Isang module ng Training sa Podbag Desktop 0.4.0: ipinapakita ng isang hakbang kung saan ito gagawin sa Desktop at ang command nito](desktop-training-fil.png "Gawin ang hakbang sa Desktop o gamit ang command nito.")

## I-compress ang mga image na hindi mo ginagamit

Kaya ng podbag na i-compress ang mga image na walang container na gumagamit, bawat file, gamit ang zstd. Naka-off ito bilang default. Sa test namin, bumaba ang store mula 725 MB papuntang 337 MB. [Paano ito gumagana at ano ang kapalit](/blog/idle-image-compression/)

- Ino-on ito ng `podbag system compression idle`. Kino-compress na ang mga image na hindi nagamit nang 7 araw.
- Agad na nagko-compress ang `podbag system compress`. Ibinabalik ito ng `podbag system decompress`.
- Dine-decompress muna ng container ang naka-compress na image na ginagamit nito. Ang unang pagsisimula lang ang mas mabagal: 1.4 s para sa python, kumpara sa 30 ms.
- Nagtatanong nang isang beses ang Podbag Desktop pagkatapos ng update, at may switch ito sa **Mga setting**.

## Mga network at DNS

- Ikonekta at idiskonekta ang mga network sa tumatakbong container. Magtakda ng static na address sa mga bridge network. Nahahanap ng mga container ang isa't isa ayon sa pangalan gamit ang naka-embed na DNS service.
- Tumatanggap ang `podbag run` at `podbag create` ng `--add-host NAME:IP`, `--dns`, `--dns-search` at `--dns-option`, gaya ng Docker. Ang `host-gateway` ay ang host. Gumagana na ang `extra_hosts` at `dns` ng Compose.
- Sa macOS, sumasagot sa localhost ang mga na-publish na UDP port gaya ng `-p 5353:53/udp`, tulad ng mga TCP port.

## Mga build at ang runtime

- Pinu-pull ng `podbag build` at `docker build` ang mga pribadong base image gamit ang login mo sa bawat registry.
- Sa native na Linux, i-on ang managed BuildKit gamit ang `podbag build --buildkit`. Sinusuportahan nito ang mga build secret, SSH agent, cache mount, external cache at multi-platform na export.
- Mga bagong command para sa image: `podbag image history` at `podbag image import`.
- Gumamit ng mga Linux device, DRM o NVIDIA GPU, at read-only na root filesystem.
- Gumamit ng NFS at lokal na Unix-socket na volume driver sa isang rootful na Linux engine. Ipadala ang mga log ng container sa syslog o journald.
- Magpatakbo ng mga replica ng Swarm service sa mga nakarehistrong SSH worker.

[I-download ang Podbag 0.4.0](https://github.com/SteelCrab/podbag/releases/tag/v0.4.0)

## CLI lang ang i-install

Magagamit mo ang CLI nang walang Desktop sa Linux o macOS. Pinipili ng installer ang build para sa CPU mo, pati sa Intel Mac. Bineberipika rin nito ang SHA-256 checksum ng na-download na file.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.4.0 sh
podbag --version
```

Para i-update ang CLI na ito sa susunod, patakbuhin ang `podbag upgrade`.

[Buong tala ng mga pagbabago](https://github.com/SteelCrab/podbag/blob/v0.4.0/CHANGELOG.md#v040-2026-11-28)
