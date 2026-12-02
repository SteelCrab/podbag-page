---
title: "Kind nang walang containerd: 30 pod sa 444 MiB gamit ang Podbag"
date: 2026-12-02
author: steelcrab
categories: [engineering, benchmarks]
tags: [kind, kubernetes, k3s, cri, containerd]
summary: "Hinayaan naming patakbuhin ng Podbag ang mga pod ng isang Kind cluster sa halip na ang containerd ng node. Gumamit ng 444 MiB ang node na may 30 pod sa halip na 749 MiB. Pagkatapos, pinatakbo namin ang Kubernetes conformance, 1,000 pod at 8 oras ng mga aberya."
image: card-fil.png
image_alt: "Kind nang walang containerd: 30 pod sa 444 MiB gamit ang Podbag"
draft: false
---

Container ang isang Kind node. Sa loob nito, pinapatakbo ng containerd ang mga pod. May sariling CRI server ang Podbag, ang `podbag cri serve`. Ang CRI ay ang interface na ginagamit ng kubelet para magsimula ng mga pod. Kaya isang tanong ang itinanong namin: ano ang mangyayari kapag ang Podbag ang nagpatakbo ng mga pod ng isang Kind node?

Una naming sinukat ang memory. Pagkatapos, sinuri namin kung mapagkakatiwalaan ang resulta. Isa na ngayong eksperimental na setting ang opsyong ito sa main branch ng podbag, at darating ito sa susunod na release.

## Ang nagbabago sa node

- **Gamit ang containerd**: tinatawag ng kubelet ang containerd. Bawat pod ay may shim process at pause process, at pagkatapos ay ang application nito.
- **Gamit ang Podbag**: tinatawag ng kubelet ang `podbag cri serve`. Application lang nito ang mayroon ang bawat pod. Isang maliit na process ang nagbabantay sa lahat ng container ng node.

Kaya nagdadagdag ang bawat pod ng 3 process sa node na may containerd, at 1 process sa Podbag.

## Memory sa isang Kind cluster

Linux VM sa laptop · Ubuntu 26.04 · ARM64 · 4 na CPU · 3.8 GiB · kind v0.33.0 · `kindest/node` v1.35.8 · podbag 0.4.1 · mga pod: `busybox:1.36` na nagpapatakbo ng `sleep`

Podbag ang nagpatakbo ng mga Kind node sa dalawang column. Ang runtime lang sa loob ng mga node ang nagbago. Gumawa kami ng cluster at nagdagdag ng mga pod nang tig-10. Bawat halaga ay ang memory na ginagamit ng system para sa cluster, bilang median ng 3 run.

| Cluster | containerd sa mga node | Podbag sa mga node |
|---|---:|---:|
| 1 node, walang pod | {{n:492.8}} MiB | {{n:386.8}} MiB |
| 1 node, 30 pod | {{n:748.7}} MiB | {{n:444.2}} MiB |
| 3 node, walang pod | {{n:711.4}} MiB | {{n:526.9}} MiB |
| 3 node, 30 pod | {{n:970.8}} MiB | {{n:584.6}} MiB |
| Bawat dagdag na pod | {{n:8.5}} MiB | {{n:1.9}} MiB |
| Bawat dagdag na worker node | {{n:109}} MiB | {{n:70}} MiB |

Sa 30 pod sa isang node, mas kaunti nang {{n:304.5}} MiB ang ginamit ng cluster. Karamihan nito ay mula sa mga pod: {{n:1.9}} MiB ang kinailangan ng isang pod sa halip na {{n:8.5}} MiB.

## Mapagkakatiwalaan ba ito?

Hindi sapat ang maliit na numero. Dapat tama ang runtime, at dapat manatili itong tama nang ilang oras. Kaya gumawa kami ng dalawang k3s cluster sa AWS, na may tig-apat na node. Pinatakbo ng isa ang mga pod nito gamit ang containerd ng k3s. Pinatakbo ng isa pa ang mga ito gamit ang `podbag cri serve`. Pareho ang mga machine at ang bersyon ng k3s.

8 × m7i-flex.large · x86_64 · 2 vCPU · 8 GiB · Ubuntu 26.04.1 LTS · Linux 7.0.0-1018-aws · k3s v1.37.2+k3s1 · containerd 2.3.7-k3s1 · Podbag: mga build ng main branch noong 2026-12-01, lahat sa [18aeb37](https://github.com/SteelCrab/podbag/commit/18aeb37cfd7baf673e0ffea88fff52e0ffa0dcbf)

### Conformance at mga totoong application

- **Kubernetes conformance**: pumasa ang Podbag sa 461 sa 462 na test. Sinusuri ng nag-iisang test na pumalya ang API server, at pumalya rin ito sa containerd cluster.
- **CRI validation** (critest v1.37.0): pumasa ang 117 test at walang pumalya.
- **Mga totoong application**: pumasa ang 13 sa 13 na check. Saklaw nila ang isang web rollout, Redis, PostgreSQL na may volume na nananatili ang data kahit mag-restart ang pod, ConfigMap, Secret, Service DNS, isang Job na may 20 pod, mga log, isang CronJob at port-forward. Sa isang rolling update habang may load, 0 sa 532 na request ang pumalya.

### 300 pod, pagkatapos ay {{n:1000}} pod

Nagsimula kami ng 300 pod sa apat na node at inalis ang mga ito. Pagkatapos, nagpatakbo ang isang Job ng {{n:1000}} maikling pod, tig-25 bawat pagkakataon. Sa ibaba, ang "Runtime" ay ang mga process ng container runtime sa isang node. Ang PSS ay ang memory na ginagamit ng isang process, at isang beses lang binibilang ang mga shared page.

| Sukatan | containerd | Podbag |
|---|---:|---:|
| Handa ang 300 pod | {{n:21}} s | {{n:15}} s |
| Naalis ang 300 pod | {{n:15}} s | {{n:14}} s |
| Tapos ang {{n:1000}} maikling pod | {{n:138}} s | {{n:105}} s |
| Mga process ng runtime bawat node, 0 → 75 pod | 3–9 → 153–159 | 2 → 2 |
| Memory ng runtime bawat node (PSS), 0 → 75 pod | 135–149 → 575–596 MiB | {{n:6.8}}–{{n:9.7}} → {{n:6.8}}–{{n:9.7}} MiB |
| Mga bukas na file ng runtime bawat node, 0 → 75 pod | 61–181 → {{n:3012}}–{{n:3126}} | 22–37 → 402–407 |

Nagtagumpay ang lahat ng {{n:1000}} pod sa dalawang cluster. Pagkatapos ng test, walang iniwan ang Podbag: pareho pa rin gaya ng dati ang mga cgroup, mount, network namespace at bukas na file.

### Walong oras na may mga aberya

Sa loob ng 8 oras, sumagot ang bawat cluster sa mga HTTP request sa pamamagitan ng Service at nagsulat ng mga row sa PostgreSQL. Bawat 5 minuto, gumawa ang isang script ng aberya sa isang node, 93 lahat: pinatay ang isang process ng web server (23), pinatay ang runtime (16), ni-restart ang kubelet (16), pinatay ang mga process na nagbabantay sa mga container (16), inihiwalay ang node sa server nang 30 segundo (15) at ni-reboot ang node (7).

| Sukatan | containerd | Podbag |
|---|---:|---:|
| Mga request na ipinadala | {{n:133440}} | {{n:132857}} |
| Mga request na pumalya | {{n:0.27}}% | {{n:0.26}}% |
| Mga database write na pumalya | 27 sa {{n:2831}} | 19 sa {{n:2832}} |
| Memory ng runtime bawat node (PSS) | 132–193 MiB | {{n:7}}–{{n:9.5}} MiB |
| Mga bukas na file ng runtime bawat node | 60–181 | 27–32 |

Sa dulo, handa ang lahat ng apat na node at tumatakbo ang bawat pod. Nasa table ang bawat database write na nakatanggap ng sagot. Hindi lumaki ang memory at ang mga bukas na file ng Podbag sa loob ng 8 oras.

## Gamitin ito

Eksperimental ang opsyong ito, at containerd pa rin ang default.

```sh
podbag kube create --runtime podbag
kubectl get nodes -o wide      # ipinapakita ng CONTAINER-RUNTIME ang podbag://
```

- Sa Podbag Desktop at sa TUI, piliin ang **Podbag (eksperimental)** sa **Runtime ng pod** kapag gumagawa ng lokal na cluster.
- Kailangan nito ang Podbag VM sa macOS, o rootful na Podbag engine sa Linux.
- Ginagamit ng mga node ang karaniwang Kind node image. Nagmo-mount ang Podbag ng apat na maliit na file sa bawat node, kaya walang node image na binubuo.
- Nananatili ang opsyong ito pagkatapos ng reset.

[Ang pagbabago sa GitHub](https://github.com/SteelCrab/podbag/pull/252) · [Kind](https://kind.sigs.k8s.io/) · [k3s](https://k3s.io/) · [critest](https://github.com/kubernetes-sigs/cri-tools) · [Kubernetes conformance](https://github.com/cncf/k8s-conformance)
