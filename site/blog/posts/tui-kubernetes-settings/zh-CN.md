---
title: "Podbag TUI · Kubernetes 和设置"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, kubernetes, settings]
summary: "安装本地 Kubernetes 集群，查看集群中的 Pod、Service、部署和持久卷申领，开始实训模块，并在设置中更改引擎、虚拟机、语言和主题。"
image: tui-settings-zh-CN.png
image_alt: "podbag tui 的设置菜单"
outline: "本文内容"
draft: false
---

TUI 可以安装本地 Kubernetes 集群，并显示集群中的资源。它的**设置**页面可以更改 podbag 和 TUI 的工作方式。

**预计用时** 5 分钟。

## 安装本地集群

1. 按 `F6`，选择**安装本地 Kubernetes**。
2. 在 macOS 上，选择集群在哪里运行：**Podbag 虚拟机**或**独立的本地 Docker 引擎**。
3. 选择 **Pod 运行时**：**containerd** 或 **Podbag（实验性）**。
4. 输入 Kubernetes 版本，或留空以使用 kind 的默认版本。
5. 输入节点数，范围是 1 到 255。
6. 检查摘要，然后选择**创建集群**。

TUI 会显示进度。离开这个屏幕后，任务仍会继续运行。集群创建好后，`F6` 会显示**管理本地集群**：可以查看它的详情、重置它或删除它。

## 查看 Kubernetes 集群

TUI 使用 `kubectl` 及其上下文。请先安装 `kubectl`。

1. 按 `F6`，选择 **Kubernetes 资源**。
2. 选择集群上下文：**当前上下文**或某个上下文的名称。
3. 选择命名空间：上下文的命名空间或**所有命名空间**。
4. 选择资源类型。每种类型都会显示数量。

![podbag tui 中的 Kubernetes 资源及其数量](tui-kubernetes-zh-CN.png)

列表以 `namespace/name` 的形式显示每个资源。按 `Enter` 以 JSON 格式查看它。**刷新**会重新读取列表。TUI 只读取集群，不会更改集群。

在 OpenShift 集群上，**Route** 也是一种资源类型。只有当集群的 API 提供 Route 时，TUI 才会显示它。Route 依次显示主机和路径、Service 以及 TLS 模式，例如 `default/shop   shop.example.com/cart  frontend  edge`。

## 开始实训模块

按 `F8`。**教程**列出[实训](/zh-CN/training/)中的模块。输入文字可以搜索模块。

- 选择一个模块，然后选择**开始实验 · TUI**或**开始实验 · CLI**来练习。
- **打开网页实验指南**会在浏览器中打开模块的指南。

你也可以安装课程文件，并在练习环境中运行其中的练习。

1. 下载课程文件，例如[实验 · 通过 HTTP 读取 Podbag 卷中的 JSON](../volume-api-lab/)中的 `volume-api.podbag`。
2. 选择**选择文件**，然后输入文件的路径。
3. 选择**安装模块**。
4. 选择**开始实验**。

**移除模块**会移除课程。

## 模型、扩展和构建器

- `F10` **模型**运行本地 Ollama 模型：先拉取模型，再生成文本。
- `F11` **扩展**可以安装、开启或关闭以及删除扩展。
- `F12` **构建器**管理引擎的 Buildx 构建器。

## 更改设置

按 `F9`，或用 `podbag tui --settings` 启动 TUI。输入一个词可以查找设置。

![podbag tui 的设置菜单](tui-settings-zh-CN.png)

- **引擎：** 连接其他引擎，或查看引擎的版本。
- **虚拟机：** 在 macOS 和 Windows 上使用 podbag 时显示。查看 VM，启动、停止或重启它。在 macOS 上，**应用**会更改 CPU 数、内存和空闲时间。它会询问是现在生效还是下次启动时生效。`V` 也可以启动或停止 VM。
- **更新：** 查看版本，检查更新，并更新 podbag。
- **语言：** 跟随系统语言，或选择八种语言之一。
- **主题：** 跟随系统颜色，或选择浅色或深色。
- **登录时打开 Podbag Desktop：** 开启或关闭此项。
- **终端：** 打开你的 shell。输入 `exit` 返回 TUI。
- **通知：** 显示或清除任务结果，并选择是否显示日常消息。
- **终端命令**、**系统托盘**和**打开新终端窗口：** 管理 `podbag` 命令、启动托盘，或在新窗口中打开 shell。
- **关于**和**打开 GitHub**。
- **构建器**、**本地集群**、**引擎配置**、**网络**、**压缩闲置镜像**和**镜像仓库代理：** podbag 的引擎及其工具。
- **虚拟机存储**、**共享文件夹**和**同步共享文件夹：** macOS VM 的磁盘和文件夹。

在 macOS 上，VM 空闲时会关机。这时 TUI 显示**睡眠模式**。下一个容器命令会再次启动 VM。

TUI 把语言、主题和侧边栏的设置保存在 `terminal.json` 中。该文件夹在 macOS 上是 `~/.podbag`，在 Linux 上是 `~/.config/podbag`，在 Windows 上是 `%LOCALAPPDATA%\podbag`。

## 使用菜单

这些页面都是菜单。`↑` `↓` 选择，输入文字可以筛选菜单，`Enter` 打开，`Esc` 返回。使用鼠标时，双击一行，或先点击它，再点击 **Enter**。

## 更多

[podbag 使用指南](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md)列出了 TUI 的所有按键和选项。返回 [TUI 使用方法](/zh-CN/training/tui/)。
