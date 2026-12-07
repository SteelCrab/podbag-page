---
title: "Dalawang release, iisang JAR. Ilang kopya ang nasa disk?"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [Spring PetClinic, Docker, Podman, Podbag]
summary: "Dalawang beses naming idineploy ang walong serbisyo ng Spring PetClinic. Sa loob ng 1 minuto at 42 segundo, makikita kung paano iniimbak ng Docker, Podman at Podbag ang iisang Java library."
image: /images/petclinic-intro-fil.jpg
image_alt: "I-play ang paghahambing ng Spring PetClinic na may boses sa Ingles at subtitle sa Filipino"
---

Parehong binabasa ng serbisyo para sa mga kliyente at ng serbisyo para sa mga pagbisita ang `spring-core-6.2.1.jar`. Nang buuin muli ang mga image para sa ikalawang release, nagbago ang mga layer. Pareho pa rin ang laman ng library. Ilang kopya ang naiwan sa disk?

[![I-play ang paghahambing ng Spring PetClinic na may boses sa Ingles at subtitle sa Filipino](/images/petclinic-intro-fil.jpg)](/media/petclinic-intro-fil.mp4)

## Bakit magkaiba ang nagamit na espasyo?

Sa pagsubok na ito sa Linux, gumamit ang Docker ng 2,970 MiB para sa dalawang release. Gumamit ang Podman ng 1,783 MiB at ang Podbag na may composefs ng 903 MiB. Isang kopya lang ang iniimbak ng Podbag kapag pareho ang laman ng mga file sa magkaibang layer. Kapag binasa ng dalawang serbisyo ang parehong bahagi ng JAR, magagamit din ng Linux ang iisang page na nasa memory na.

Sa 0:43, ihambing ang gamit ng disk. Sa 0:58, tingnan ang memory na ginamit ng mga proseso ng engine habang tumatakbo ang 100 container. Sa 1:10, sundan kung paano binabasa ng dalawang serbisyo ang JAR.

[Tingnan ang paraan ng pagsubok at ang mga resulta](https://github.com/SteelCrab/podbag/blob/931804aa3e911cce12b0328d7c26d29c7f854f84/docs/benchmarks-msa.md#results)
