---
title: "Podbag Desktop · Kubernetes at mga setting"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, kubernetes, settings]
summary: "Pumili ng cluster, gumawa ng lokal na cluster, at tingnan ang mga pod, service, deployment, volume claim at Route ng OpenShift nito. I-set ang pagsisimula, ang wika, ang tema, ang VM, ang mga update at ang command sa terminal."
image: gui-settings-fil.png
image_alt: "Ang page na Mga setting ng Podbag Desktop"
outline: "Sa gabay na ito"
draft: false
---

Ipinapakita ng Podbag Desktop ang mga Kubernetes cluster sa tabi ng iyong mga container. Nasa **Mga setting** ang mga opsiyon ng app, ng engine at ng VM.

**Oras** 5 minuto.

## Tingnan ang isang Kubernetes cluster

Ginagamit ng app ang `kubectl` at ang mga context nito. I-install muna ang `kubectl`.

1. I-click ang **Kubernetes** sa sidebar. Ipinapakita ng listahan na **Mga cluster** ang lokal na cluster at ang mga context ng iyong kubeconfig. Ipinapakita ng **Estado** ang **Nakakonekta** o **Hindi maabot**. Ang **Kasalukuyang context** ay ang context na ginagamit ngayon ng `kubectl`.
2. I-click ang isang cluster. Ipinapakita ng page ang **Mga Pod**, **Mga Service**, **Mga Deployment** at **Mga volume claim**, bawat isa sa sariling tab. Nakalista rin ang mga ito sa sidebar sa ilalim ng **Kubernetes**, bawat isa ay may bilang.
3. Pumili ng ibang cluster sa **Context ng cluster**. Para bumalik sa listahan, i-click ang **Kubernetes** sa sidebar.
4. I-check ang **Lahat ng namespace** para makita ang lahat ng namespace. Kung hindi, ang namespace lang ng context ang makikita mo.

![Ang listahan ng Mga cluster ng Podbag Desktop na may mga context na dev, staging at ocp](gui-clusters-fil.png)

![Ang listahan ng Mga Pod ng context na dev sa Podbag Desktop](gui-kubernetes-fil.png)

I-click ang item para makita ang buong item bilang JSON. Nagbabasa lang ang page ng Kubernetes. Wala itong binabago sa cluster. Kapag hindi sumasagot ang cluster, ipinapakita ang mensahe ng `kubectl` at isang button na **Mga cluster** pabalik sa listahan.

## Gumawa ng lokal na cluster

Kasama ang Kind sa mga package ng Desktop. I-install din ang `kubectl` at ang Docker CLI.

1. Sa listahan na **Mga cluster**, i-click ang **Magdagdag ng cluster**. Bubukas ang **I-install ang lokal na Kubernetes**. Kapag may lokal na cluster ka na, **Pamahalaan ang lokal na cluster** ang button.
2. Piliin ang engine. Sa macOS, **Virtual machine ng Podbag** ang default.
3. Piliin ang **Bersyon ng Kubernetes** at ang **Bilang ng mga node**.
4. Sa **Runtime ng pod**, panatilihin ang **containerd** o piliin ang **Podbag (eksperimental)**.
5. I-click ang **Gumawa ng cluster**. Puwede mong isara ang window. Magpapatuloy ang paggawa.

Ginagawa ulit ng **I-reset ang cluster** ang cluster gamit ang parehong mga setting. Binubura ito ng **Alisin**. Parehong binubura ng dalawa ang mga workload at data nito. Binubuksan din ng **Mga setting** › **Lokal na cluster** ang parehong window.

## Tingnan ang mga Route ng OpenShift

Sa isang OpenShift cluster, may tab ding **Mga Route** ang page ng Kubernetes, at nakalista rin ang **Mga Route** sa sidebar. Ang Route ay ang pampublikong address ng isang Service. Ipinapakita lang ng app ang mga Route kapag ibinibigay ng API ng cluster ang `route.openshift.io/v1`. Walang tab na Mga Route ang ibang cluster.

![Ang listahan ng Mga Route ng context na ocp sa Podbag Desktop](gui-routes-fil.png)

Ipinapakita ng listahan ang **Host**, **Path**, **Service** at mode ng **TLS** ng bawat Route. I-click ang host para buksan ang address nito sa browser. Nagsisimula sa `https://` ang address kapag may mga setting ng TLS ang Route. Kung wala, nagsisimula ito sa `http://`.

Hindi kinokopya ng **Ilipat** ang mga Route. Pag-aari ng cluster nito ang host ng Route.

## Baguhin ang mga setting

Buksan ang **Mga setting** sa sidebar, o pindutin ang `⌘,` (`Ctrl+,` sa Linux at Windows).

![Ang page na Mga setting ng Podbag Desktop](gui-settings-fil.png)

- **Maghanap sa mga setting:** i-type ang pangalan ng setting o isang kaugnay na salita.
- **Pagsisimula:** **Buksan ang Podbag Desktop kapag nag-sign in ako**.
- **Wika:** **Kapareho ng system** o isa sa walong wika.
- **Tema:** **Kapareho ng system**, **Maliwanag** o **Madilim**.
- **Engine:** tingnan ang [Mga engine, ang docker command at paglilipat](../gui-engines/).
- **Network**, **Mga proxy ng registry** at **Mga builder:** ang mga default sa network ng engine, ang mga proxy papunta sa mga image registry at ang mga Buildx builder.
- **Lokal na cluster:** tingnan sa itaas.
- **Virtual machine:** sa macOS at Windows. Tingnan sa ibaba. Sa macOS, nandito rin ang **Storage ng VM** at **Mga naka-sync na folder**.
- **Mga notification:** piliin kung magpapakita ng mga pop-up ang mga karaniwang gawain. Palaging ipinapakita ang mga error. Inililista ng kampana sa title bar ang mga pinakabagong mensahe.
- **Mga update:** tingnan sa ibaba.
- **Command sa terminal:** ang pinapatakbo ng mga terminal para sa `podbag`. Kapag wala silang mahanap, idinadagdag ng **I-install** ang command. Ginagamit nito ang podbag ng app, kaya naa-update ito kasabay ng app.
- **Tungkol dito:** kung ano ang podbag.

## I-set ang virtual machine

Ipinapakita ng **Virtual machine** ang estado ng VM, ang mga resource na ginagamit, kung gaano na ito katagal tumatakbo at ang disk nito. Nandito rin ang **Simulan ang VM**, **Ihinto ang VM** at **I-restart ang VM**. Kapag namatay ang VM dahil idle ito, **Sleep mode** ang estado. Sisimulan ulit ng susunod na container command ang VM.

![Ang bahaging Virtual machine ng mga setting ng Podbag Desktop](gui-vm-fil.png)

1. Baguhin ang **Mga CPU**, **Memory (GB)** o **Patayin kapag idle (minuto)**. Ang ibig sabihin ng `0` ay hindi kailanman.
2. I-click ang **Ilapat**.
3. Kapag tumatakbo ang VM, itatanong ng app kung kailan gagamitin ang bagong settings: **I-restart ngayon** o **Sa susunod na simula**. Sinasabi rin nito kung ilang container ang hihinto.

Inililista ng **Mga nakabahaging folder** ang mga folder sa Mac na puwedeng i-mount ng mga container. Ang mga folder lang na ito ang puwedeng maging bind mount.

## I-update ang podbag

Ipinapakita ng **Mga update** ang mga bersyon ng app, ng engine at ng podbag ng terminal, ang pinakabagong bersyon at ang huling pagtingin.

![Ang bahaging Mga update ng mga setting ng Podbag Desktop](gui-updates-fil.png)

- Naghahanap ng bagong bersyon ang **Tingnan kung may update**. Naghahanap din ang app isang beses bawat araw.
- Ina-update ng **I-update ang podbag** ang podbag ng terminal at ang app. Pagkatapos, magsisimula ulit ang app.

Kapag may bagong bersyon, ipinapakita rin ito ng status bar. I-click ito, o ang **Mga update** sa title bar, para buksan ang **Mga update**.

## Higit pa

May mga hands-on module ang [Pagsasanay sa GUI](/fil/training/) na sinisimulan mo sa **Training**. Mas marami pang tungkol sa app sa [gabay sa paggamit ng podbag](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md). Bumalik sa [Paano gamitin ang GUI](/fil/training/gui/).
