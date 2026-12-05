---
title: "Podbag 0.5.0"
date: 2026-12-05
author: team
categories: [announcements]
tags: [release, kubernetes, compose, tui, desktop]
summary: "用 podbag 命令运行 Compose 和 Swarm。从 Desktop、CLI 或 TUI 创建本地 Kubernetes 集群。为每个编码任务提供独立的沙箱。"
image: card-zh-CN.png
image_alt: "Podbag 0.5.0"
draft: false
---

Podbag 0.5.0 已发布。`podbag` 命令现在可以运行 Compose 和 Swarm。Desktop 可以创建本地 Kubernetes 集群。终端仪表板也能完成 Desktop 能做的事。Desktop 会显示每个镜像层改动了什么。Kubernetes 运行时也新增了许多功能。

## 用 podbag 命令运行 Compose 和 Swarm

- 在 Linux 和 macOS 上，`podbag compose` 在 Podbag 上运行 Docker Compose。你的 `docker` 上下文不会改变。请先安装 Docker CLI 及其 Compose 插件。
- `podbag swarm init` 创建 Swarm 管理节点。`podbag service create` 和 `podbag service scale` 以容器运行副本。`node`、`stack`、`secret` 和 `config` 也可以使用。
- Podbag 和 Docker Engine 节点可以在同一个 Swarm 中作为管理节点或工作节点。工作节点停止后，它的任务会在其他节点上启动。

```sh
podbag compose up -d
podbag swarm init
podbag service create --name web --replicas 3 nginx:alpine
```

[Compose 和 Swarm 命令](/docs/cli/#swarm)

## 从 Desktop、CLI 或 TUI 创建本地 Kubernetes

**Kubernetes** 页面现在先显示集群列表：本地集群和 kubeconfig 中的上下文。每个集群显示 **已连接** 或 **无法连接**。选择 **添加集群** 即可创建本地 Kind 集群。Desktop 软件包自带 Kind。在 macOS 上，集群在 Podbag 虚拟机中运行。

![Podbag Desktop 0.5.0 的 Kubernetes 页面：集群列表、每个集群的状态和添加集群按钮](desktop-clusters-zh-CN.png "在一个页面查看所有集群及其状态。")

- 在 CLI 中使用 `podbag kube status`、`create`、`reset` 和 `delete`。在 TUI 中按 `F6`。三者管理的是同一个集群。
- 关闭对话框后，创建仍会继续。再次打开对话框即可查看结果。
- 实验性功能：选择 **Podbag** 作为 Pod 运行时，或运行 `podbag kube create --runtime podbag`。之后由 `podbag cri serve` 代替 containerd，在标准 Kind 节点中运行 Pod。

## 每个编码任务一个沙箱

`podbag sandbox` 将一个文件夹复制到新容器中。编码代理可以在其中运行测试，而不会访问你的文件。沙箱默认没有网络，并限制为 1 个 CPU、1 GiB 内存和 256 个进程。

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

[沙箱的工作方式](/docs/reference/#coding-task-sandboxes)

## 查看每一层的文件

Desktop 的 **镜像** 页面中，每个镜像只显示一次，名称和标签并排显示。打开镜像后可以看到两个新标签页：

- **文件**：选中文件，查看其大小、共享该文件的镜像以及添加它的层。
- **镜像层**：选中一层，查看它添加或修改了哪些文件。

![Podbag Desktop 0.5.0 中镜像的镜像层标签页：选中的层及其添加或修改的文件](desktop-layers-zh-CN.png "每一层添加或修改了哪些文件。")

## 终端仪表板能做 Desktop 能做的事

`podbag tui` 换了新外观。终端较宽时，资源数量和所选项目的详情显示在列表旁边。

- 按 `R` 运行容器。在镜像列表中，`I` 显示镜像的标签、文件和镜像层，`S` 用 Trivy 扫描镜像。
- `F10`、`F11` 和 `F12` 打开模型、扩展和构建器。`V` 启动或停止 Podbag 虚拟机。
- 按 `F8` 浏览和搜索 Training 目录。鼠标可以点击仪表板按钮和菜单。

![podbag tui 0.5.0 的镜像列表，显示所选镜像的操作、标签和大小](tui-images-zh-CN.png "所选镜像旁边就是操作。")

## Kubernetes 运行时

`podbag cri serve` 补上了大部分缺失的功能：

- `kubectl attach -it` 和 `kubectl run -it`，以及通过 WebSocket 的 exec 和 attach。
- 在 Linux 6.15 或更高版本上，`hostUsers: false` 的 Pod 拥有自己的用户命名空间。
- seccomp `Localhost` 配置、AppArmor 和 SELinux。
- `Bidirectional` 挂载和镜像卷。
- runc 或 crun 等 RuntimeClass 处理程序。
- 用 CRIU 创建检查点，并从检查点恢复。

## 运行时和 macOS

- `--device-cgroup-rule` 按类型和编号允许设备。NVIDIA CDI 文件也可以使用。
- `podbag info` 显示引擎及其容器和镜像。`podbag completions` 为你的 shell 生成 Tab 补全。安装程序会为 Bash、Zsh 和 Fish 设置补全。
- 在 macOS 上，Docker Desktop 等只监听事件的应用不再让虚拟机保持开启。空闲的虚拟机显示 **睡眠模式**，下一条容器命令会启动它。
- 在 macOS 上，虚拟机会选择 Mac 没有使用的网络。它的默认设置适合 Mac 的 CPU 和内存。
- Desktop 和 TUI 支持俄语，本网站也一样。

## 0.4.1 的更新

0.4.1 于 11月30日发布，当时没有发布文章。

- 在 **Training** 中按模块标题、步骤名称或命令搜索。
- 练习进行时，侧边栏在 **Training** 旁显示 **进行中**，模块卡片显示当前步骤。
- **实验容器** 和 **实验卷** 移到了侧边栏的 **Training** 下方。

[下载 Podbag 0.5.0](https://github.com/SteelCrab/podbag/releases/tag/v0.5.0)

## 只安装 CLI

在 Linux 和 macOS 上，可以不装 Desktop，只使用 CLI。安装程序会为你的 CPU 选择合适的版本，并验证下载文件的 SHA-256 校验和。

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.5.0 sh
podbag --version
```

以后要更新这个 CLI，运行 `podbag upgrade`。

[完整变更记录](https://github.com/SteelCrab/podbag/blob/v0.5.0/CHANGELOG.md#v050-2026-12-04)
