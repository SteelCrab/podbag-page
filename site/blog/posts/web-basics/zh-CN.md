---
title: "Podbag Training · 在浏览器中打开 Web 服务器"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Web 服务器在容器内的端口上监听。"
image: gui-ports-en.png
image_alt: "在浏览器中打开 Web 服务器"
outline: "实验流程"
draft: false
---

Web 服务器在容器内的端口上监听。发布端口后，浏览器可以通过你电脑上的地址访问它。在本模块中，这个地址只能在本机访问。

**预计用时** 10 分钟

![浏览器打开 127.0.0.1:18080，请求会转到练习环境中 Web 服务器 lab-web 的 8080 端口](architecture-zh-CN-light.svg)

## 入门课程

[运行第一个容器](../container-basics/) → **在浏览器中打开 Web 服务器** → [在不同容器之间保留文件](../volume-persistence/) → [替换并清理 Web 服务](../web-service-lifecycle/)

## 开始实验

需要 Podbag Desktop 和 CLI 0.4.0 或更高版本。

在 Podbag Desktop 中打开 **Training**，选择**在浏览器中打开 Web 服务器**。点击**刷新**后会出现新模块。在终端中运行显示的启动命令。

```sh
podbag lab start web-basics
```

终端显示 `training $` 提示符后继续。实验环境有自己的镜像存储，开始时是空的。

![开始实验](start-en.png)

要在 TUI 而不是 Podbag Desktop 中完成这些步骤，请加上 `--tui`。

```sh
podbag lab start web-basics --tui
```

在 TUI 中，按 `:` 打开 Training 终端来执行命令步骤，输入 `exit` 返回 TUI，按 `q` 结束实验。

如果默认端口已被占用，请使用 Training 中显示的端口。命令和浏览器地址会显示同一个端口。

## 拉取镜像

容器从镜像运行。镜像包含程序和文件。实验环境的镜像存储是空的，所以运行 Web 服务器之前先拉取镜像。

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **在 Podbag Desktop 中：** 选择**实验容器 → 拉取 docker.io/library/busybox:1.37.0**。
- **在 TUI 中：** 打开**镜像**，按 `p`，输入 `docker.io/library/busybox:1.37.0` 并按 `Enter`。

`docker.io` 是 Docker Hub。Podbag 会检查 `docker.io/library/busybox:1.37.0` 是否已保存。

![实验容器页面上的“拉取 docker.io/library/busybox:1.37.0”按钮](gui-pull-en.png)

## 运行 Web 服务器

复制当前步骤中的命令。它运行 BusyBox，并提供文件 `/www/index.html`。它使用上一步拉取的镜像，不会再次下载。

```sh
podbag run -d --name lab-web -p 127.0.0.1:18080:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Podbag Training" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

![运行 Web 服务器](runWeb-en.png)

## 在 Desktop 中查看端口映射

打开**实验容器 → lab-web → 查看端口**。默认映射是 `127.0.0.1:18080 → 8080/tcp`。第一个端口属于你的电脑。第二个端口属于容器。

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 查看端口**。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，然后按 `Enter`。

在终端中，`podbag ps` 的 PORTS 列会显示同样的映射：`127.0.0.1:18080->8080/tcp`。这一步需要在 Desktop 或 TUI 中完成。

![在 Desktop 中查看端口映射](ports-en.png)

![在 Desktop 中查看端口映射](gui-ports-en.png)

## 在浏览器中打开页面

点击**在浏览器中打开**。页面显示 **Podbag Training**。Desktop 会检查本地地址是否返回 HTTP 200 和预期的文字。

- **在 Podbag Desktop 中：** 选择**在浏览器中打开**。
- **在 TUI 中：** 在浏览器中打开 `http://127.0.0.1:18080/`。页面显示后按 `o`。

![在浏览器中打开页面](browser-en.png)

![在浏览器中打开页面](web-browser-en.png)

## 停止 Web 服务器

`stop` 会停止正在运行的容器。容器不会被删除，会以 `exited` 状态保留。可以运行命令，也可以在 Desktop 或 TUI 中停止。

```sh
podbag stop lab-web
```

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 停止**。停止按钮是 `lab-web` 这一行最右侧的 □ 图标。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，然后按 `x`。

Podbag 会检查 `lab-web` 是否已停止。

![“停止 Web 服务器”步骤显示 Desktop 中的操作和 podbag stop lab-web 命令](stop-en.png)

![实验容器中 lab-web 这一行最右侧的停止按钮](gui-stop-en.png)

## 删除已停止的容器

在同一个终端中运行删除命令。`lab-web` 删除后，会出现下一步。

```sh
podbag rm lab-web
```

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，按 `d`，再按 `y`。

![删除已停止的容器](remove-en.png)

## 结束实验

运行最后一步中显示的命令。练习环境删除后，Training 会记录完成。

```sh
exit
```

![结束实验](finish-en.png)

![Training 显示所有步骤已完成](complete-en.png)

[下一个模块 · 在不同容器之间保留文件](../volume-persistence/)
