---
title: "Podbag TUI · 拉取和清理镜像"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, images, registry]
summary: "在 Docker Hub 上查找镜像，从镜像仓库拉取镜像，运行镜像，查看镜像内部，并删除不需要的镜像。"
image: tui-pull-zh-CN.png
image_alt: "podbag tui 的拉取镜像窗口，显示 nginx 在 Docker Hub 上的搜索结果"
outline: "本文内容"
draft: false
---

按 `2` 打开镜像列表。列表显示每个镜像的名称及其标签、大小和创建时间。详情中显示镜像的 ID、标签、使用它的容器和大小。

**预计用时** 5 分钟。

![podbag tui 的镜像列表，选中了 nginx:alpine 镜像，显示它的按钮、标签和大小](tui-images-zh-CN.png)

列表上方的按钮是镜像操作：**拉取镜像**、**运行容器**、**镜像详情**、**扫描镜像** 和 **从 Docker 导入**。按对应的键或点击按钮。

podbag 可以压缩没有任何容器使用的镜像。这时，大小会显示镜像缩小了多少，例如 `3MB (−63%)`。

## 拉取镜像

1. 按 `p`。**拉取镜像**窗口会打开。在任意列表中按 `Ctrl+Shift+P` 也能打开它。
2. 输入名称，例如 `nginx`。在 Docker Hub 上，输入两个字符后就会显示结果。
3. 用 `↑` `↓` 选择一个结果，然后按 `Enter`。TUI 会询问标签。留空表示使用 `latest`。

![podbag tui 的拉取镜像窗口，显示 nginx 在 Docker Hub 上的搜索结果](tui-pull-zh-CN.png)

你也可以输入带标签的完整名称，例如 `nginx:alpine`，然后按 `Enter`。消息行会显示进度，完成后显示 `Pulled nginx:alpine`。

## 从其他镜像仓库拉取

- `Tab` 和 `Shift+Tab` 切换拉取位置：Docker Hub、GitHub、Amazon ECR、Quay.io、Google Artifact Registry、GitLab、Azure Container Registry 或其他镜像仓库。
- `F2` 打开镜像仓库列表。输入文字可以筛选列表。
- 有些镜像仓库需要主机地址，例如你的 Amazon ECR 地址。这时窗口中会显示一行主机地址。
- `F3` 登录镜像仓库。操作菜单（`a`）中也有**登录**：拉取之前，先选择镜像仓库并登录。

搜索只适用于 Docker Hub。对于其他镜像仓库，请直接输入镜像名称。

## 运行、查看内部和扫描

- `R` 用选中的镜像打开 **运行容器**。表单见[管理容器](../tui-containers/)。
- `I` 打开 **镜像详情**。它显示镜像的标签和摘要。使用 podbag 时，还会显示文件和镜像层：文件会显示写入它的层，层会显示它添加或修改的文件。
- `S` 用 Trivy 扫描镜像。请先安装 Trivy。TUI 会显示软件包，以及按严重程度分类的发现结果。

## 删除镜像

- `d` 删除选中的镜像。TUI 会先询问你。
- `c` 用于清理：它删除没有任何容器使用的镜像。TUI 会先询问你。

## 从 Docker 复制镜像

当引擎是 podbag 时，按 `M`。操作菜单（`a`）中也有**从 Docker 导入**。它会列出 Docker 中的镜像。用 `Space` 选择镜像，然后按 `Enter`。确认列表后，TUI 会把它们复制到 podbag。

## 下一篇

[管理卷和网络](../tui-volumes-networks/)。
