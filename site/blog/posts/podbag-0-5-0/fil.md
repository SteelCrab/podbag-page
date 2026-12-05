---
title: "Podbag 0.5.0"
date: 2026-12-05
author: team
categories: [announcements]
tags: [release, kubernetes, compose, tui, desktop]
summary: "Patakbuhin ang Compose at Swarm gamit ang podbag command, gumawa ng lokal na Kubernetes cluster mula sa Desktop, CLI o TUI, at bigyan ang bawat coding task ng sariling sandbox."
image: card-fil.png
image_alt: "Podbag 0.5.0"
draft: false
---

Narito na ang Podbag 0.5.0. Pinapatakbo na ng `podbag` command ang Compose at Swarm, gumagawa ang Desktop ng mga lokal na Kubernetes cluster, at kaya na ng terminal dashboard ang mga kaya ng Desktop. Ipinapakita ng Desktop kung ano ang binago ng bawat layer ng image, at maraming bagong feature ang Kubernetes runtime.

## Compose at Swarm gamit ang podbag command

- Pinapatakbo ng `podbag compose` ang Docker Compose sa Podbag sa Linux at macOS. Hindi nagbabago ang `docker` context mo. I-install muna ang Docker CLI at ang Compose plugin nito.
- Gumagawa ng Swarm manager ang `podbag swarm init`. Pinapatakbo ng `podbag service create` at `podbag service scale` ang mga replica bilang container. Gumagana rin ang `node`, `stack`, `secret` at `config`.
- Puwedeng maging manager o worker ang mga node ng Podbag at Docker Engine sa iisang Swarm. Kapag huminto ang isang worker, magsisimula ang mga task nito sa ibang node.

```sh
podbag compose up -d
podbag swarm init
podbag service create --name web --replicas 3 nginx:alpine
```

[Mga command ng Compose at Swarm](/docs/cli/#swarm)

## Lokal na Kubernetes mula sa Desktop, CLI o TUI

Nagbubukas na ang page na **Kubernetes** ng listahan ng mga cluster: ang lokal na cluster at ang mga context sa iyong kubeconfig. Ipinapakita ng bawat isa ang **Nakakonekta** o **Hindi maabot**. Piliin ang **Magdagdag ng cluster** para gumawa ng lokal na Kind cluster. Kasama na ang Kind sa mga Desktop package, at sa macOS tumatakbo ang cluster sa Podbag VM.

![Ang page na Kubernetes sa Podbag Desktop 0.5.0: ang listahan ng mga cluster kasama ang estado ng bawat isa at ang button na Magdagdag ng cluster](desktop-clusters-fil.png "Lahat ng cluster at ang estado nila, sa iisang page.")

- Sa CLI, gamitin ang `podbag kube status`, `create`, `reset` at `delete`. Sa TUI, pindutin ang `F6`. Iisang cluster ang pinamamahalaan ng tatlo.
- Tuloy ang paggawa kahit isara mo ang dialog. Buksan itong muli para makita ang resulta.
- Eksperimental: piliin ang **Podbag** bilang runtime ng pod, o patakbuhin ang `podbag kube create --runtime podbag`. Pagkatapos, pinapatakbo ng `podbag cri serve` ang mga pod sa karaniwang Kind node, kapalit ng containerd.

## Isang sandbox para sa bawat coding task

Kinokopya ng `podbag sandbox` ang isang folder sa bagong container. Puwedeng patakbuhin doon ng isang coding agent ang mga test nito nang hindi naa-access ang mga file mo. Walang network ang sandbox bilang default, at nakakakuha ito ng isang CPU, 1 GiB na memory at 256 na proseso.

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

[Paano gumagana ang mga sandbox](/docs/reference/#coding-task-sandboxes)

## Tingnan ang mga file ng bawat layer

Sa Desktop, isang beses lang ipinapakita ng **Mga image** ang bawat image, at magkatabi ang mga pangalan at tag nito. Buksan ang image para makita ang dalawang bagong tab:

- **Mga file**: pumili ng file para makita ang laki nito, ang mga image na may kapareho nito, at ang layer na nagdagdag nito.
- **Mga layer**: pumili ng layer para makita kung aling mga file ang idinagdag o binago nito.

![Ang tab na Mga layer ng isang image sa Podbag Desktop 0.5.0: ang napiling layer at ang mga file na idinagdag o binago nito](desktop-layers-fil.png "Aling mga file ang idinagdag o binago ng bawat layer.")

## Kaya ng terminal dashboard ang kaya ng Desktop

May bagong itsura ang `podbag tui`. Sa malapad na terminal, makikita sa tabi ng listahan ang bilang ng mga resource at ang detalye ng napiling item.

- Pindutin ang `R` para magpatakbo ng container. Sa mga image, ipinapakita ng `I` ang mga tag, file at layer ng image, at ini-scan ito ng `S` gamit ang Trivy.
- Binubuksan ng `F10`, `F11` at `F12` ang mga modelo, extension at builder. Sinisimulan o inihihinto ng `V` ang Podbag VM.
- Tingnan at hanapin ang catalog ng Training gamit ang `F8`. Gumagana ang pag-click ng mouse sa mga button ng dashboard at sa mga menu.

![Ang listahan ng mga image sa podbag tui 0.5.0 kasama ang mga aksyon, tag at laki ng napiling image](tui-images-fil.png "Mga aksyon sa tabi ng napiling image.")

## Kubernetes runtime

Nakuha ng `podbag cri serve` ang karamihan sa mga dating kulang:

- `kubectl attach -it` at `kubectl run -it`, at exec at attach sa WebSocket.
- Mga Pod na may `hostUsers: false` sa sarili nilang user namespace, sa Linux 6.15 o mas bago.
- Mga seccomp `Localhost` profile, AppArmor at SELinux.
- Mga `Bidirectional` mount at image volume.
- Mga RuntimeClass handler gaya ng runc o crun.
- Mga checkpoint gamit ang CRIU, at pag-restore mula sa mga ito.

## Runtime at macOS

- Pinapayagan ng `--device-cgroup-rule` ang mga device ayon sa uri at numero. Gumagana rin ang mga NVIDIA CDI file.
- Ipinapakita ng `podbag info` ang engine, ang mga container at image nito. Gumagawa ang `podbag completions` ng Tab completion para sa shell mo, at inihahanda ito ng installer para sa Bash, Zsh at Fish.
- Sa macOS, hindi na pinapanatiling bukas ang VM ng app na nagbabantay lang ng mga event, gaya ng Docker Desktop. Ipinapakita ng idle na VM ang **Sleep mode**, at sisimulan ito ng susunod na container command.
- Sa macOS, pumipili ang VM ng network na hindi ginagamit ng Mac, at tugma ang mga default nito sa CPU at memory ng Mac.
- Marunong nang mag-Russian ang Desktop at ang TUI, gaya ng site na ito.

## Kasama rin sa 0.4.1

Lumabas ang 0.4.1 noong Nobyembre 30 nang walang post.

- Maghanap sa **Training** gamit ang pamagat ng module, pangalan ng hakbang o isang command.
- Habang may tumatakbong practice session, ipinapakita ng sidebar ang **Ginagawa** sa tabi ng **Training**, at ipinapakita ng card ng module ang hakbang nito.
- Inilipat sa ilalim ng **Training** sa sidebar ang **Mga practice container** at **Mga practice volume**.

[I-download ang Podbag 0.5.0](https://github.com/SteelCrab/podbag/releases/tag/v0.5.0)

## CLI lang ang i-install

Magagamit mo ang CLI nang walang Desktop sa Linux o macOS. Pinipili ng installer ang build para sa CPU mo, at bineberipika nito ang download gamit ang SHA-256 checksum.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.5.0 sh
podbag --version
```

Para i-update ang CLI na ito sa susunod, patakbuhin ang `podbag upgrade`.

[Buong tala ng mga pagbabago](https://github.com/SteelCrab/podbag/blob/v0.5.0/CHANGELOG.md#v050-2026-12-04)
