---
title: "Two releases, one JAR: where do the extra bytes go?"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [Spring PetClinic, Docker, Podman, Podbag]
summary: "Eight Spring PetClinic services, two releases and one unchanged Java library. Follow that file through Docker, Podman and Podbag in 1 minute 42 seconds."
image: /images/petclinic-intro-en.jpg
image_alt: "Play the Spring PetClinic comparison with English narration and captions"
---

The customers and visits services both read `spring-core-6.2.1.jar`. We rebuilt the images for the second release. The image layers changed, but the library still contained the same bytes. Where does the second copy go?

[![Play the Spring PetClinic comparison with English narration and captions](/images/petclinic-intro-en.jpg)](/media/petclinic-intro-en.mp4)

## What the disk numbers show

In this Linux test, storing both releases took 2,970 MiB with Docker, 1,783 MiB with Podman and 903 MiB with Podbag using composefs. Podbag stored identical files once across different layers. When both services read the same part of the JAR, Linux could also reuse the same cached page.

At 0:43, compare disk use. At 0:58, see how much memory the engine processes used with 100 containers. At 1:10, follow both services as they read the JAR.

[Read the benchmark setup and results](https://github.com/SteelCrab/podbag/blob/931804aa3e911cce12b0328d7c26d29c7f854f84/docs/benchmarks-msa.md#results)
