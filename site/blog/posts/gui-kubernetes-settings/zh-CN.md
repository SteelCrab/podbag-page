---
title: "Podbag Desktop · Kubernetes 和设置"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, kubernetes, settings]
summary: "选择集群，创建本地集群，查看集群中的 Pod、Service、部署、持久卷申领和 OpenShift Route，并设置启动、语言、主题、虚拟机、更新和终端命令。"
image: gui-settings-zh-CN.png
image_alt: "Podbag Desktop 的设置页面"
outline: "本文内容"
draft: false
---

Podbag Desktop 在你的容器旁边显示 Kubernetes 集群。**设置**中有应用、引擎和 VM 的选项。

**预计用时** 5 分钟。

## 查看 Kubernetes 集群

应用使用 `kubectl` 及其上下文。请先安装 `kubectl`。

1. 在侧边栏中点击 **Kubernetes**。**集群**列表显示本地集群和 kubeconfig 中的上下文。**状态**显示**已连接**或**无法连接**。**当前上下文**是 `kubectl` 现在使用的上下文。
2. 点击一个集群。页面会显示 **Pod**、**Service**、**部署**和**持久卷申领**，每一项都有一个标签页。侧边栏会在 **Kubernetes** 下面列出它们，每一项都显示数量。
3. 在**集群上下文**中选择其他集群。要回到列表，请在侧边栏中点击 **Kubernetes**。
4. 勾选**所有命名空间**，可以查看所有命名空间。否则只显示该上下文的命名空间。

![Podbag Desktop 的集群列表，显示 dev、staging 和 ocp 上下文](gui-clusters-zh-CN.png)

![Podbag Desktop 中 dev 上下文的 Pod 列表](gui-kubernetes-zh-CN.png)

点击一个项目，可以用 JSON 格式查看它的全部内容。Kubernetes 页面只读取集群。它不会更改集群中的任何内容。如果集群没有响应，页面会显示 `kubectl` 的消息，以及返回列表的**集群**按钮。

## 创建本地集群

Desktop 安装包中包含 Kind。还需要安装 `kubectl` 和 Docker CLI。

1. 在**集群**列表中，点击**添加集群**。会打开**安装本地 Kubernetes**。如果你已经有本地集群，按钮是**管理本地集群**。
2. 选择引擎。在 macOS 上，默认是 **Podbag 虚拟机**。
3. 选择 **Kubernetes 版本**和**节点数**。
4. 在 **Pod 运行时**下，保留 **containerd**，或者选择 **Podbag（实验性）**。
5. 点击**创建集群**。你可以关闭窗口。创建会继续进行。

**重置集群**会用相同的设置重新创建集群。**删除**会删除集群。两者都会删除集群中的工作负载和数据。**设置** › **本地集群**会打开同一个窗口。

## 查看 OpenShift Route

在 OpenShift 集群上，Kubernetes 页面还有一个 **Route** 标签页，侧边栏中也会列出 **Route**。Route 是 Service 的公开地址。只有当集群的 API 提供 `route.openshift.io/v1` 时，应用才会显示 Route。其他集群没有 Route 标签页。

![Podbag Desktop 中 ocp 上下文的 Route 列表](gui-routes-zh-CN.png)

列表显示每个 Route 的**主机**、**路径**、**Service** 和 TLS 模式。点击主机，会在浏览器中打开它的地址。Route 有 TLS 设置时，地址以 `https://` 开头。否则以 `http://` 开头。

**迁移**不会复制 Route。Route 的主机属于它所在的集群。

## 更改设置

在侧边栏中打开**设置**，或按 `⌘,`（在 Linux 和 Windows 上按 `Ctrl+,`）。

![Podbag Desktop 的设置页面](gui-settings-zh-CN.png)

- **搜索设置：** 输入设置的名称或相关的词。
- **启动：** **登录时打开 Podbag Desktop**。
- **语言：** **跟随系统**或八种语言之一。
- **主题：** **跟随系统**、**浅色**或**深色**。
- **引擎：** 参见[引擎、docker 命令和迁移](../gui-engines/)。
- **网络**、**镜像仓库代理**和**构建器：** 引擎的网络默认设置、访问镜像仓库的代理，以及 Buildx 构建器。
- **本地集群：** 见上文。
- **虚拟机：** 在 macOS 和 Windows 上显示。见下文。在 macOS 上，**虚拟机存储**和**同步共享文件夹**也在这里。
- **通知：** 选择日常任务是否显示弹出通知。错误总是会显示。标题栏中的铃铛会列出最近的消息。
- **更新：** 见下文。
- **终端命令：** 终端运行 `podbag` 时实际使用的程序。如果终端找不到它，**安装**会添加这个命令。它使用应用自带的 podbag，所以会随应用一起更新。
- **关于：** podbag 的简介。

## 设置虚拟机

**虚拟机**显示 VM 的状态、当前使用的资源、已运行的时间和磁盘。**启动虚拟机**、**停止虚拟机**和**重启虚拟机**也在这里。如果 VM 因为空闲而关机，状态会显示**睡眠模式**。下一个容器命令会重新启动 VM。

![Podbag Desktop 设置中的虚拟机部分](gui-vm-zh-CN.png)

1. 更改 **CPU 数**、**内存 (GB)** 或**空闲时关机（分钟）**。`0` 表示从不关机。
2. 点击**应用**。
3. 如果 VM 正在运行，应用会询问何时使用新设置：**现在重启**或**下次启动时**。它还会告诉你将停止多少个容器。

**共享文件夹**列出容器可以挂载的 Mac 文件夹。只有这些文件夹可以用作绑定挂载。

## 更新 podbag

**更新**显示应用、引擎和终端中 podbag 的版本，以及最新版本和上次检查的时间。

![Podbag Desktop 设置中的更新部分](gui-updates-zh-CN.png)

- **检查更新**会查找新版本。应用也会每天检查一次。
- **更新 podbag** 会更新终端中的 podbag 和应用。然后应用会重新启动。

有新版本时，状态栏也会显示。点击它，或点击标题栏中的**更新**，可以打开**更新**。

## 更多内容

[GUI 实训](/zh-CN/training/)中有实操模块，你可以在 **Training** 中启动它们。[podbag 使用指南](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md)中有关于应用的更多内容。返回 [GUI 使用方法](/zh-CN/training/gui/)。
