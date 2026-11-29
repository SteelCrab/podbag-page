---
title: "Podbag Training · 在不同容器之间保留文件"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "卷中保存的文件在删除容器后仍可保留。"
image: read-en.png
image_alt: "在不同容器之间保留文件"
outline: "实验流程"
draft: false
---

卷中保存的文件在删除容器后仍可保留。先观看动画，再用 `app-a` 和 `app-b` 按相同顺序操作一遍。

**预计用时** 15 分钟

![app-a 将 note.txt 写入卷 training-data，app-b 读取该文件；删除两个容器后，卷仍然保留](architecture-zh-CN-light.svg)

## 入门课程

[运行第一个容器](../container-basics/) → [在浏览器中打开 Web 服务器](../web-basics/) → **在不同容器之间保留文件** → [替换并清理 Web 服务](../web-service-lifecycle/)

[![替换容器后卷仍然保留](volume-life.webp)](volume-life.mp4)

## 开始实验

需要 Podbag Desktop 和 CLI 0.4.0 或更高版本。

在 Podbag Desktop 中打开 **Training**，选择**在不同容器之间保留文件**。点击**刷新**后会出现新模块。在终端中运行显示的启动命令。

```sh
podbag lab start volume-persistence
```

终端显示 `training $` 提示符后继续。实验环境有自己的镜像存储，开始时是空的。

![开始实验](start-en.png)

要在 TUI 而不是 Podbag Desktop 中完成这些步骤，请加上 `--tui`。

```sh
podbag lab start volume-persistence --tui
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

## 创建卷

在练习环境中创建名为 `training-data` 的卷。

```sh
podbag volume create training-data
```

- **在 Podbag Desktop 中：** 选择**实验卷 → 创建卷 training-data**。
- **在 TUI 中：** 打开**卷**，按 `v`，输入 `training-data` 并按 `Enter`。

![创建卷](create-en.png)

## 从 app-a 写入文件

`-v training-data:/data` 将卷连接到容器。这条命令写入 `note.txt`，然后 `app-a` 退出。

```sh
podbag run --name app-a --network none -v training-data:/data docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "hello from app-a" > /data/note.txt'
```

![从 app-a 写入文件](write-en.png)

## 删除 app-a

删除已停止的容器。卷仍保留在练习环境中。

```sh
podbag rm app-a
```

- **在 Podbag Desktop 中：** 选择**实验容器 → app-a → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `app-a`，按 `d`，再按 `y`。

![删除 app-a](removeWriter-en.png)

## 从 app-b 读取文件

`app-b` 挂载同一个卷。`:ro` 后缀让卷变为只读。终端显示 `hello from app-a`。

```sh
podbag run --name app-b --network none -v training-data:/data:ro docker.io/library/busybox:1.37.0 cat /data/note.txt
```

![从 app-b 读取文件](read-en.png)

![从 app-b 读取文件](terminal-read-en.png)

## 删除 app-b

删除第二个容器，释放卷，然后才能删除卷。

```sh
podbag rm app-b
```

- **在 Podbag Desktop 中：** 选择**实验容器 → app-b → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `app-b`，按 `d`，再按 `y`。

![删除 app-b](removeReader-en.png)

## 打开卷详情

`volume inspect` 会显示卷的详细信息，例如名称和挂载点。可以运行命令，也可以在 Desktop 或 TUI 中打开这个卷。

```sh
podbag volume inspect training-data
```

- **在 Podbag Desktop 中：** 选择**实验卷 → training-data**。
- **在 TUI 中：** 在**卷**中选择 `training-data`，然后按 `Enter`。

Podbag 会检查详细信息中是否有 `training-data`。

![打开卷详情](inspect-en.png)

![打开卷详情](gui-inspect-en.png)

## 删除卷

`volume rm` 会删除卷及其中的文件。可以运行命令，也可以在 Desktop 或 TUI 中删除。在 Desktop 中，请确认对话框中显示的是 `training-data`。

```sh
podbag volume rm training-data
```

- **在 Podbag Desktop 中：** 选择**实验卷 → training-data → 删除**并确认。
- **在 TUI 中：** 在**卷**中选择 `training-data`，按 `d`，再按 `y`。

Podbag 会检查 `training-data` 是否已删除。

![删除卷](delete-en.png)

![删除卷](gui-delete-en.png)

## 检查卷列表

回到同一个终端。卷列表中不再有 `training-data`。

```sh
podbag volume ls
```

![检查卷列表](checkVolumes-en.png)

## 结束实验

运行最后一步中显示的命令。练习环境删除后，Training 会记录完成。

```sh
exit
```

![结束实验](finish-en.png)

![Training 显示所有步骤已完成](complete-en.png)

[下一个模块 · 替换并清理 Web 服务](../web-service-lifecycle/)
