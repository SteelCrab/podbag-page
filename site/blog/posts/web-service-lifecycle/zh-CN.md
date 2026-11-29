---
title: "Podbag Training · 替换并清理 Web 服务"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "替换正在运行的 Web 服务，同时保留其内容。"
image: gui-ports-en.png
image_alt: "替换并清理 Web 服务"
outline: "实验流程"
draft: false
---

替换正在运行的 Web 服务，同时保留其内容。替换前后使用同一个卷和同一个本地地址。

**预计用时** 15 分钟

![site-v1 将页面写入卷 site-data，随后被 site-v2 替换；site-v2 在 127.0.0.1:18081 上提供同一个页面](architecture-zh-CN-light.svg)

## 入门课程

[运行第一个容器](../container-basics/) → [在浏览器中打开 Web 服务器](../web-basics/) → [在不同容器之间保留文件](../volume-persistence/) → **替换并清理 Web 服务**

## 开始实验

需要 Podbag Desktop 和 CLI 0.4.0 或更高版本。

在 Podbag Desktop 中打开 **Training**，选择**替换并清理 Web 服务**。点击**刷新**后会出现新模块。在终端中运行显示的启动命令。

```sh
podbag lab start web-service-lifecycle
```

终端显示 `training $` 提示符后继续。实验环境有自己的镜像存储，开始时是空的。

![开始实验](start-en.png)

要在 TUI 而不是 Podbag Desktop 中完成这些步骤，请加上 `--tui`。

```sh
podbag lab start web-service-lifecycle --tui
```

在 TUI 中，按 `:` 打开 Training 终端来执行命令步骤，输入 `exit` 返回 TUI，按 `q` 结束实验。

如果默认端口已被占用，请使用 Training 中显示的端口。命令和浏览器地址会显示同一个端口。

## 拉取镜像

实验环境开始时镜像存储是空的。本模块的容器都从 `docker.io/library/busybox:1.37.0` 运行，所以先拉取这个镜像。

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **在 Podbag Desktop 中：** 选择**实验容器 → 拉取 docker.io/library/busybox:1.37.0**。
- **在 TUI 中：** 打开**镜像**，按 `p`，输入 `docker.io/library/busybox:1.37.0` 并按 `Enter`。

Podbag 会检查镜像是否已保存。

![实验容器页面上的“拉取 docker.io/library/busybox:1.37.0”按钮](gui-pull-en.png)

## 创建网站卷

创建 `site-data`，用来保存网页。

```sh
podbag volume create site-data
```

- **在 Podbag Desktop 中：** 选择**实验卷 → 创建卷 site-data**。
- **在 TUI 中：** 打开**卷**，按 `v`，输入 `site-data` 并按 `Enter`。

![创建网站卷](create-en.png)

## 启动第一个服务器

启动 `site-v1`。它将 `index.html` 写入卷，并在发布的端口上提供该页面。你电脑上的默认端口是 `18081`。

```sh
podbag run -d --name site-v1 -p 127.0.0.1:18081:8080 -v site-data:/site docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "My Podbag site" > /site/index.html && exec httpd -f -p 8080 -h /site'
```

![启动第一个服务器](runFirst-en.png)

## 查看第一个服务器的端口

选择**实验容器 → site-v1 → 查看端口**。在详情面板中查看地址。

- **在 Podbag Desktop 中：** 选择**实验容器 → site-v1 → 查看端口**。
- **在 TUI 中：** 在**容器**中选择 `site-v1`，然后按 `Enter`。

在终端中，`podbag ps` 的 PORTS 列会显示同样的映射：`127.0.0.1:18081->8080/tcp`。这一步需要在 Desktop 或 TUI 中完成。

![查看第一个服务器的端口](ports-en.png)

![查看第一个服务器的端口](gui-ports-en.png)

## 打开第一个服务器的页面

点击**在浏览器中打开**。确认页面显示 **My Podbag site**。

- **在 Podbag Desktop 中：** 选择**在浏览器中打开**。
- **在 TUI 中：** 在浏览器中打开 `http://127.0.0.1:18081/`。页面显示后按 `o`。

![打开第一个服务器的页面](browser-en.png)

![打开第一个服务器的页面](web-browser-en.png)

## 停止第一个服务器

`stop` 会停止正在运行的容器。容器不会被删除，会以 `exited` 状态保留。可以运行命令，也可以在 Desktop 或 TUI 中停止。

```sh
podbag stop site-v1
```

- **在 Podbag Desktop 中：** 选择**实验容器 → site-v1 → 停止**。停止按钮是 `site-v1` 这一行最右侧的 □ 图标。
- **在 TUI 中：** 在**容器**中选择 `site-v1`，然后按 `x`。

Podbag 会检查 `site-v1` 是否已停止。

![停止第一个服务器](stop-en.png)

![停止第一个服务器](gui-stop-en.png)

## 删除第一个服务器

运行删除命令。容器被删除，`site-data` 仍保留在练习环境中。

```sh
podbag rm site-v1
```

- **在 Podbag Desktop 中：** 选择**实验容器 → site-v1 → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `site-v1`，按 `d`，再按 `y`。

![删除第一个服务器](remove-en.png)

## 启动替换服务器

在同一个端口上启动 `site-v2`。以只读方式挂载 `site-data`。服务器使用卷中已有的页面。

```sh
podbag run -d --name site-v2 -p 127.0.0.1:18081:8080 -v site-data:/site:ro docker.io/library/busybox:1.37.0 httpd -f -p 8080 -h /site
```

![启动替换服务器](runReplacement-en.png)

## 查看替换服务器的端口

选择**实验容器 → site-v2 → 查看端口**。确认地址与第一个服务器相同。

- **在 Podbag Desktop 中：** 选择**实验容器 → site-v2 → 查看端口**。
- **在 TUI 中：** 在**容器**中选择 `site-v2`，然后按 `Enter`。

在终端中，`podbag ps` 的 PORTS 列会显示同样的映射：`127.0.0.1:18081->8080/tcp`。这一步需要在 Desktop 或 TUI 中完成。

![查看替换服务器的端口](portsReplacement-en.png)

![查看替换服务器的端口](gui-ports-replacement-en.png)

## 打开替换服务器的页面

再次点击**在浏览器中打开**。页面仍然显示 **My Podbag site**。Desktop 会用新的请求检查响应。

- **在 Podbag Desktop 中：** 选择**在浏览器中打开**。
- **在 TUI 中：** 在浏览器中打开 `http://127.0.0.1:18081/`。页面显示后按 `o`。

![打开替换服务器的页面](browserReplacement-en.png)

![打开替换服务器的页面](web-browserReplacement-en.png)

## 停止替换服务器

`stop` 会停止正在运行的容器。容器不会被删除，会以 `exited` 状态保留。可以运行命令，也可以在 Desktop 或 TUI 中停止。

```sh
podbag stop site-v2
```

- **在 Podbag Desktop 中：** 选择**实验容器 → site-v2 → 停止**。停止按钮是 `site-v2` 这一行最右侧的 □ 图标。
- **在 TUI 中：** 在**容器**中选择 `site-v2`，然后按 `x`。

Podbag 会检查 `site-v2` 是否已停止。

![停止替换服务器](stopReplacement-en.png)

![停止替换服务器](gui-stop-replacement-en.png)

## 删除替换服务器

在同一个终端中删除已停止的容器。

```sh
podbag rm site-v2
```

- **在 Podbag Desktop 中：** 选择**实验容器 → site-v2 → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `site-v2`，按 `d`，再按 `y`。

![删除替换服务器](removeReplacement-en.png)

## 打开网站卷详情

`volume inspect` 会显示卷的详细信息，例如名称和挂载点。可以运行命令，也可以在 Desktop 或 TUI 中打开这个卷。

```sh
podbag volume inspect site-data
```

- **在 Podbag Desktop 中：** 选择**实验卷 → site-data**。
- **在 TUI 中：** 在**卷**中选择 `site-data`，然后按 `Enter`。

Podbag 会检查详细信息中是否有 `site-data`。

![打开网站卷详情](inspect-en.png)

![打开网站卷详情](gui-inspect-en.png)

## 删除网站卷

`volume rm` 会删除卷及其中的文件。可以运行命令，也可以在 Desktop 或 TUI 中删除。在 Desktop 中，请确认对话框中显示的是 `site-data`。

```sh
podbag volume rm site-data
```

- **在 Podbag Desktop 中：** 选择**实验卷 → site-data → 删除**并确认。
- **在 TUI 中：** 在**卷**中选择 `site-data`，按 `d`，再按 `y`。

Podbag 会检查 `site-data` 是否已删除。

![删除网站卷](delete-en.png)

![删除网站卷](gui-delete-en.png)

## 检查容器列表

列出练习环境中的所有容器。列表为空。

```sh
podbag ps -a
```

![检查容器列表](checkContainers-en.png)

## 检查卷列表

列出实验卷。列表为空。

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

[下一个 Training 模块 · 用日志恢复 Web 服务器](../web-service-recovery/)
