---
title: "Podbag Training · 用日志恢复 Web 服务器"
date: 2026-11-25
author: team
categories: [how-to]
tags: [cli, containers, desktop, logs, training]
summary: "通过启动日志找到缺少的设置，然后确认恢复后的服务能够响应。"
image: logs-step-en.png
image_alt: "Training 显示读取启动日志的命令"
outline: "实验流程"
draft: false
---

Web 服务器的启动脚本会检查必需的设置，缺少设置时会立即退出。在本模块中，你将在容器日志中找到缺少的设置，并在浏览器中确认修复结果。

**预计用时** 10–15 分钟。请在完成[替换并清理 Web 服务](../web-service-lifecycle/)后学习本模块。

![第一个 lab-web 因缺少 SITE_TITLE 而退出，日志中写明了原因；第二个 lab-web 获得该设置，并在 127.0.0.1:18082 上提供服务](architecture-zh-CN-light.svg)

## 开始模块

需要 Podbag Desktop 和 CLI 0.4.0 或更高版本。

在 Podbag Desktop 中打开 **Training**，选择**用日志恢复 Web 服务器**。点击**刷新**后会出现新模块。在终端中运行显示的启动命令。

```sh
podbag lab start web-service-recovery
```

终端显示 `training $` 提示符后继续。实验环境有自己的镜像存储，开始时是空的。

![Training 列出恢复步骤并显示启动命令](start-en.png)

要在 TUI 而不是 Podbag Desktop 中完成这些步骤，请加上 `--tui`。

```sh
podbag lab start web-service-recovery --tui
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

## 运行服务器并查看故障

从 Training 复制命令。服务器在后台启动，并检查环境变量 `SITE_TITLE`。这条命令没有设置该变量，所以启动脚本以退出码 `1` 退出。

```sh
podbag run -d --name lab-web --network none docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

打开**实验容器 → lab-web**。在容器详情中找到 `Exited (1)`。打开这个容器后，Training 会进入查看日志的步骤。

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web**。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，然后按 `Enter`。

在终端中，`podbag ps -a` 的 STATUS 列会显示 `Exited (1)`。这一步需要在 Desktop 或 TUI 中完成。

![实验容器详情显示 lab-web 以退出码 1 退出](failed-en.png)

## 读取启动日志

回到同一个终端。日志会告诉你进程需要哪个设置。

```sh
podbag logs lab-web
```

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 日志**。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，然后按 `l`。

![查看已退出的容器后，Training 突出显示日志命令](logs-step-en.png)

![终端显示 SITE_TITLE is required](terminal-logs-en.png)

## 补上缺少的设置

删除失败的容器，以便重新使用它的名称。然后运行 Training 中显示的命令。`-e` 选项在新容器中设置 `SITE_TITLE`。如果默认端口 `18082` 已被占用，请使用 Training 中显示的端口。

```sh
podbag rm lab-web
```

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，按 `d`，再按 `y`。

```sh
podbag run -d --name lab-web -p 127.0.0.1:18082:8080 -e 'SITE_TITLE=Recovered Podbag site' docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## 验证修复后的服务器

前往**实验容器 → lab-web → 查看端口**。点击**在浏览器中打开**。页面显示 **Recovered Podbag site**。Podbag 会检查 HTTP 200 响应和预期的标题。

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 查看端口**。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，然后按 `Enter`。
- **在 Podbag Desktop 中：** 选择**在浏览器中打开**。
- **在 TUI 中：** 在浏览器中打开 `http://127.0.0.1:18082/`。页面显示后按 `o`。

在终端中，`podbag ps` 的 PORTS 列会显示同样的映射：`127.0.0.1:18082->8080/tcp`。这一步需要在 Desktop 或 TUI 中完成。

![运行中服务器的详情显示 localhost 地址和浏览器按钮](ports-en.png)

![恢复后的页面显示 Recovered Podbag site](page-en.png)

## 清理并结束

用 `podbag stop lab-web`，或在 Desktop 或 TUI 中停止 `lab-web`。在同一个终端中删除容器，然后结束实验。

- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 停止**。停止按钮是 `lab-web` 这一行最右侧的 □ 图标。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，然后按 `x`。
- **在 Podbag Desktop 中：** 选择**实验容器 → lab-web → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `lab-web`，按 `d`，再按 `y`。

```sh
podbag stop lab-web
podbag rm lab-web
exit
```

临时实验资源会被删除。Training 会显示该模块已完成。

![Training 记录恢复实验已完成](complete-en.png)

[下一个 Training 模块 · 通过名称连接两个容器](../container-network/)
