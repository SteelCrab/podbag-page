---
title: "Podbag Training · 通过名称连接两个容器"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, desktop, networks, training]
summary: "把两个容器放在同一个网络中，通过名称访问服务器，只为需要端口的容器发布端口。"
image: call-step-en.png
image_alt: "Training 显示通过名称调用 api 服务器的命令"
outline: "实验流程"
draft: false
---

同一个网络中的容器可以通过名称互相访问。在本模块中，你将运行一个不发布端口的服务器。另一个容器通过名称调用它，Web 服务器则在浏览器中显示它的页面。

**预计用时** 10–15 分钟。请在完成[用日志恢复 Web 服务器](../web-service-recovery/)后学习本模块。

![在网络 lab-net 中，一次性容器和 Web 服务器通过名称访问 api；只有 web 发布端口 127.0.0.1:18083](architecture-zh-CN-light.svg)

## 开始模块

需要 Podbag Desktop 和 CLI 0.4.0 或更高版本。

在 Podbag Desktop 中打开 **Training**，选择**通过名称连接两个容器**。点击**刷新**后会出现新模块。在终端中运行显示的启动命令。

```sh
podbag lab start container-network
```

终端显示 `training $` 提示符后继续。实验环境有自己的镜像存储，开始时是空的。

![Training 列出网络实验步骤并显示启动命令](start-en.png)

要在 TUI 而不是 Podbag Desktop 中完成这些步骤，请加上 `--tui`。

```sh
podbag lab start container-network --tui
```

在 TUI 中，按 `:` 打开 Training 终端来执行命令步骤，输入 `exit` 返回 TUI，按 `q` 结束实验。

## 拉取镜像

实验环境开始时镜像存储是空的。本模块的容器都从 `docker.io/library/busybox:1.37.0` 运行，所以先拉取这个镜像。

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **在 Podbag Desktop 中：** 选择**实验容器 → 拉取 docker.io/library/busybox:1.37.0**。
- **在 TUI 中：** 打开**镜像**，按 `p`，输入 `docker.io/library/busybox:1.37.0` 并按 `Enter`。

Podbag 会检查镜像是否已保存。

![实验容器页面上的“拉取 docker.io/library/busybox:1.37.0”按钮](gui-pull-en.png)

## 创建网络并运行 api 服务器

从 Training 复制每条命令。首先，创建名为 `lab-net` 的网络。

```sh
podbag network create lab-net
```

然后在这个网络中运行一个名为 `api` 的小型服务器。它在 `8080` 端口上提供文字 `Hello from api`。与后面的 `web` 不同，这条命令没有用 `-p 127.0.0.1:…` 发布端口。你的电脑不能直接打开这个服务器。

```sh
podbag run -d --name api --network lab-net docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Hello from api" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## 通过名称调用服务器

在同一个网络中运行一个一次性容器。它请求 `http://api:8080/`。Podbag 会把 `lab-net` 中每个容器的名称告诉其他容器，所以 `api` 会指向该服务器。`--rm` 选项会在命令结束时删除这个容器。

```sh
podbag run --rm --network lab-net docker.io/library/busybox:1.37.0 wget -qO- http://api:8080/
```

![Training 突出显示通过名称调用 api 的命令](call-step-en.png)

终端打印出 `api` 的页面。Podbag 会检查这个输出。

![终端打印 Hello from api](terminal-call-en.png)

## 发布使用 api 的 Web 服务器

在 `lab-net` 中运行第二个服务器，名为 `web`。它启动时会从 `api` 获取页面，并提供一份副本。只有 `web` 发布端口。如果默认端口 `18083` 已被占用，请使用 Training 中显示的端口。

```sh
podbag run -d --name web --network lab-net -p 127.0.0.1:18083:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && wget -qO /www/index.html http://api:8080/ && exec httpd -f -p 8080 -h /www'
```

前往**实验容器 → web → 查看端口**。点击**在浏览器中打开**。页面显示 **Hello from api**。Podbag 会检查 HTTP 200 响应和这段文字。

- **在 Podbag Desktop 中：** 选择**实验容器 → web → 查看端口**。
- **在 TUI 中：** 在**容器**中选择 `web`，然后按 `Enter`。
- **在 Podbag Desktop 中：** 选择**在浏览器中打开**。
- **在 TUI 中：** 在浏览器中打开 `http://127.0.0.1:18083/`。页面显示后按 `o`。

在终端中，`podbag ps` 的 PORTS 列会显示同样的映射：`127.0.0.1:18083->8080/tcp`。这一步需要在 Desktop 或 TUI 中完成。

![Web 服务器详情显示 localhost 地址和浏览器按钮](ports-en.png)

![网页显示 Hello from api](page-en.png)

## 清理并结束

用 `podbag stop web`，或在 Desktop 或 TUI 中停止 `web`。然后在同一个终端中删除两个容器和网络。`api` 仍在运行，所以 `-f` 会先停止它再删除。没有容器使用网络时，才能删除网络。

- **在 Podbag Desktop 中：** 选择**实验容器 → web → 停止**。停止按钮是 `web` 这一行最右侧的 □ 图标。
- **在 TUI 中：** 在**容器**中选择 `web`，然后按 `x`。
- **在 Podbag Desktop 中：** 选择**实验容器 → web → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `web`，按 `d`，再按 `y`。
- **在 Podbag Desktop 中：** 选择**实验容器 → api → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `api`，按 `d`，再按 `y`。
- **在 Podbag Desktop 中：** 选择**实验容器 → 删除网络 lab-net**并确认。
- **在 TUI 中：** 在**网络**中选择 `lab-net`，按 `d`，再按 `y`。

```sh
podbag stop web
podbag rm web
podbag rm -f api
podbag network rm lab-net
exit
```

临时实验资源会被删除。Training 会显示该模块已完成。

![Training 记录网络实验已完成](complete-en.png)
