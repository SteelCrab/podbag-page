---
title: "Podbag Training · 用 Dockerfile 构建镜像"
date: 2026-11-26
author: team
categories: [how-to]
tags: [builds, cli, desktop, images, training]
summary: "用 Dockerfile 构建镜像，再利用缓存重新构建一次，然后在浏览器中打开容器的页面。"
outline: "实验流程"
draft: false
---

Dockerfile 是一个文本文件，写着制作镜像的步骤。`podbag build` 读取它并自己制作镜像，不需要守护进程，也不需要 BuildKit。在本模块中，你将构建一个小型 Web 服务器镜像，运行它并打开它的页面。

**预计用时** 10–15 分钟。

![podbag build 用文件夹 my-site 制作镜像 my-site:1；容器 web 运行该镜像并发布 127.0.0.1:18095](architecture-zh-CN-light.svg)

## 开始模块

需要 Podbag Desktop 和 CLI 0.4.0 或更高版本。

在 Podbag Desktop 中打开 **Training**，选择**用 Dockerfile 构建镜像**。点击**刷新**后会出现新模块。也可以在终端中运行以下命令：

```sh
podbag lab start image-build
```

出现 `training $` 提示符后继续。

要在 TUI 而不是 Podbag Desktop 中完成这些步骤，请加上 `--tui`。

```sh
podbag lab start image-build --tui
```

在 TUI 中，按 `:` 打开 Training 终端来执行命令步骤，输入 `exit` 返回 TUI，按 `q` 结束实验。

实验会在练习目录中放入一个名为 `my-site` 的文件夹。其中有两个文件。`index.html` 是页面：

```text
Hello from my-site
```

`Dockerfile` 有四个步骤：

```dockerfile
FROM docker.io/library/busybox:1.37.0
COPY index.html /www/index.html
EXPOSE 8080
CMD ["httpd", "-f", "-p", "8080", "-h", "/www"]
```

`FROM` 选择基础镜像。`COPY` 把页面放入镜像。`EXPOSE` 标明端口。`CMD` 是容器要运行的命令。

## 拉取镜像

实验环境开始时镜像存储是空的。本模块的 Dockerfile 以 `FROM docker.io/library/busybox:1.37.0` 开头，所以先拉取这个基础镜像。

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **在 Podbag Desktop 中：** 选择**实验容器 → 拉取 docker.io/library/busybox:1.37.0**。
- **在 TUI 中：** 打开**镜像**，按 `p`，输入 `docker.io/library/busybox:1.37.0` 并按 `Enter`。

Podbag 会检查镜像是否已保存。

## 构建镜像

```sh
podbag build -t my-site:1 my-site
```

最后一个词 `my-site` 是构建上下文，也就是 `COPY` 读取文件的文件夹。`-t` 为镜像命名。podbag 会使用已拉取的基础镜像，并打印每个步骤。Podbag 会检查镜像 `my-site:1` 是否存在。

## 利用缓存再次构建

再次运行同一条命令。

```sh
podbag build -t my-site:1 my-site
```

podbag 会保存每个步骤的结果。由于没有任何变化，`COPY` 步骤会打印 `Using cache`。Podbag 会检查输出中是否有这些词。如果修改了 `index.html`，这个步骤会重新运行。

## 运行新镜像

用这个镜像运行一个名为 `web` 的容器。如果默认端口 `18095` 已被占用，请使用 Training 中显示的端口。

```sh
podbag run -d --name web -p 127.0.0.1:18095:8080 my-site:1
```

这里没有指定命令。容器会运行 Dockerfile 中的 `CMD`。Podbag 会检查 `web` 是否正在运行、是否发布了端口，以及是否显示 **Hello from my-site**。

## 在 Desktop 中打开页面

前往**实验容器 → web → 查看端口**。点击**在浏览器中打开**。页面显示 **Hello from my-site**。Podbag 会检查 HTTP 200 响应和这段文字。

- **在 Podbag Desktop 中：** 选择**实验容器 → web → 查看端口**。
- **在 TUI 中：** 在**容器**中选择 `web`，然后按 `Enter`。
- **在 Podbag Desktop 中：** 选择**在浏览器中打开**。
- **在 TUI 中：** 在浏览器中打开 `http://127.0.0.1:18095/`。页面显示后按 `o`。

在终端中，`podbag ps` 的 PORTS 列会显示同样的映射：`127.0.0.1:18095->8080/tcp`。这一步需要在 Desktop 或 TUI 中完成。

## 清理并结束

停止 `web`，然后删除容器和镜像。可以在同一个终端中运行命令，也可以使用 Desktop 或 TUI。

- **在 Podbag Desktop 中：** 选择**实验容器 → web → 停止**。停止按钮是 `web` 这一行最右侧的 □ 图标。
- **在 TUI 中：** 在**容器**中选择 `web`，然后按 `x`。
- **在 Podbag Desktop 中：** 选择**实验容器 → web → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `web`，按 `d`，再按 `y`。
- **在 Podbag Desktop 中：** 选择**实验容器 → 删除镜像 my-site:1**并确认。
- **在 TUI 中：** 在**镜像**中选择 `my-site:1`，按 `d`，再按 `y`。

```sh
podbag stop web
podbag rm web
podbag rmi my-site:1
exit
```

临时练习环境会被删除。Training 会显示该模块已完成。
