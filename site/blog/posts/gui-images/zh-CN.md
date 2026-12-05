---
title: "Podbag Desktop · 拉取和管理镜像"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, images, registry]
summary: "搜索 Docker Hub，从其他镜像仓库拉取镜像，登录仓库，从 Docker 导入镜像，查看镜像内部，并删除不需要的镜像。"
image: gui-pull-zh-CN.png
image_alt: "Podbag Desktop 的拉取镜像面板，显示 nginx 的搜索结果"
outline: "本文内容"
draft: false
---

在侧边栏中打开**镜像**。列表按 ID 显示每个镜像，每个镜像只显示一次。**名称**显示它的仓库名称，**标签**显示这些名称的标签。列表还显示 ID、大小和创建时间。压缩过的镜像会显示它在磁盘上的大小，以及缩小了多少。参见[压缩闲置镜像](../idle-image-compression/)。

**搜索**会查找名称、标签、ID 和摘要（digest）。

![Podbag Desktop 的镜像列表](gui-images-zh-CN.png)

**预计用时** 5 分钟。

## 从 Docker Hub 拉取镜像

1. 点击**拉取镜像**。在任意页面，也可以按 `⌘⇧P`（在 Linux 和 Windows 上按 `Ctrl+Shift+P`）。
2. 输入名称，例如 `nginx`。你输入时，面板会搜索 Docker Hub。
3. 用 `↑` `↓` 选择一个结果并按 `Enter`，或者直接点击它。然后选择标签。

第一行会完全按你输入的内容拉取。你也可以粘贴完整的引用，例如 `ghcr.io/owner/app:1.0`。面板会显示进度。拉取完成后，镜像会出现在列表中。`Esc` 先后退一步，然后关闭面板。

![Podbag Desktop 的拉取镜像面板，显示 nginx 的搜索结果](gui-pull-zh-CN.png)

## 从其他镜像仓库拉取

点击搜索框右侧的仓库按钮。它一开始显示 **Docker Hub**。**拉取位置**菜单列出了 GitHub、Amazon ECR、Quay.io、Google Artifact Registry、GitLab、Azure Container Registry 等许多仓库。在**搜索**中输入文字，可以找到某个仓库。要使用其他仓库，请选择**我的仓库…**，然后输入它的地址。

有些仓库需要地址，例如 `contoso.azurecr.io`。面板只询问一次，然后会记住它。

![拉取位置菜单列出了各个镜像仓库](gui-registries-zh-CN.png)

## 登录镜像仓库

在**拉取位置**菜单中，点击某个仓库旁边的**登录**。输入用户名，以及密码或令牌，然后点击**登录**。有些云仓库用它们自己的命令行工具登录。这时面板会显示要在终端中运行的命令，例如 `az acr login --name <registry-name>`。

## 从 Docker 导入镜像

当引擎是 podbag 并且已安装 Docker 时，**镜像**页面有**从 Docker 导入**。它会列出 Docker 的镜像。podbag 中已有的镜像会显示**已存在**。勾选你想要的镜像，然后点击**复制到 podbag**。Docker 中的内容不会改变。

![Podbag Desktop 的从 Docker 导入镜像窗口](gui-import-zh-CN.png)

## 运行镜像

点击镜像所在行的**运行**，会打开运行表单，并已填好这个镜像。参见[运行容器](../gui-containers/)。

## 查看和删除镜像

点击一个镜像，可以打开它的详情。详情有五个标签页。

- **信息：** 标签、大小和使用这个镜像的容器。
- **完整数据：** 引擎知道的关于这个镜像的全部内容，以 JSON 格式显示。
- **安全：** **扫描镜像**会列出软件包和已知漏洞。它需要 [Trivy](https://trivy.dev/)。
- **文件：** 每个文件及其大小。点击一个文件，可以看到共享这个文件的镜像、文件来自哪个镜像层，以及这个镜像层的构建命令。
- **镜像层：** 选择一个镜像层，可以看到它添加或修改的文件。

只有当引擎支持时，才会显示**文件**和**镜像层**。podbag 支持它们。

![Podbag Desktop 中 nginx:alpine 镜像的文件标签页](gui-image-files-zh-CN.png)

**删除**会删除这个镜像。**清理**会删除所有没有容器使用的镜像。应用会先询问你。

## 下一步

[卷和网络](../gui-volumes-networks/)。
