---
title: "发布两次，同一个 JAR 要存几份？"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [Spring PetClinic, Docker, Podman, Podbag]
summary: "我们将 Spring PetClinic 的 8 个微服务部署了两次。这段 1 分 42 秒的视频展示了 Docker、Podman 和 Podbag 分别如何存储同一个 Java 库。"
image: /images/petclinic-intro-zh-CN.jpg
image_alt: "播放 Spring PetClinic 对比视频（英语配音，简体中文字幕）"
---

客户服务和就诊服务都要读取 `spring-core-6.2.1.jar`。为第二次发布重新构建镜像后，镜像层变了，库的内容却完全相同。磁盘上会留下几份文件？

[![播放 Spring PetClinic 对比视频（英语配音，简体中文字幕）](/images/petclinic-intro-zh-CN.jpg)](/media/petclinic-intro-zh-CN.mp4)

## 磁盘用量为何不同

在这次 Linux 测试中，存储两个版本时，Docker 占用 2,970 MiB，Podman 占用 1,783 MiB，使用 composefs 的 Podbag 占用 903 MiB。对于分布在不同镜像层但内容相同的文件，Podbag 只保存一份。当两个服务读取 JAR 的同一部分时，Linux 也可以复用内存中的同一个缓存页。

从 0:43 开始比较磁盘用量。0:58 展示运行 100 个容器时引擎进程的内存用量。1:10 展示两个服务读取同一个 JAR 的路径。

[查看基准测试环境与结果](https://github.com/SteelCrab/podbag/blob/931804aa3e911cce12b0328d7c26d29c7f854f84/docs/benchmarks-msa.md#results)
