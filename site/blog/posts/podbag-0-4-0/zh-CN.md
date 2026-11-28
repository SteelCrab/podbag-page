---
title: "Podbag 0.4.0 发布"
date: 2026-11-29
author: team
categories: [announcements]
tags: [release, desktop, training, images, networking]
summary: "Podbag Desktop 现在用 GPU 自己绘制窗口，并可以用表单运行容器。Training 模块来自 podbag.dev，podbag 还可以压缩你不用的镜像。"
image: card-zh-CN.png
image_alt: "Podbag 0.4.0 发布"
draft: false
---

Podbag 0.4.0 已发布。Podbag Desktop 换了新的界面，Training 有了 27 个模块。引擎新增了镜像压缩、网络和 DNS 选项，以及托管的 BuildKit。

## 新的 Podbag Desktop

Podbag Desktop 现在用 GPU 自己绘制界面，使用 Metal、Direct3D 12、Vulkan 或 OpenGL。它不再在 WebView 中显示网页。原因请看 [用 GPUI 和 Tauri 做的同一个界面](/blog/gpui-tauri-desktop-ui/) 和 [把 Desktop 移植两次](/blog/rust-ui-layer-vs-gpui/)。

- 页面、对话框、托盘项和设置都没有变，仍支持 7 种语言。
- 设置、登录时启动，以及你对应用提问的回答，都会从 0.3.x 保留下来。
- **Linux。** 应用不再需要 WebKitGTK 和 libxdo。窗口由 Mesa 或 GPU 驱动绘制。
- **Windows。** 安装程序不再下载 WebView2。它会原地替换已安装的 0.3.x，文件夹、快捷方式和登录时启动都不变。
- **macOS。** 窗口有标准标题栏。要移动窗口，请拖动标题栏，而不是工具栏。
- 屏幕阅读器暂时还不能读取窗口。

## 在 Desktop 中运行容器

在 **容器** 页面选择 **运行容器**，也可以在 **镜像** 页面直接运行镜像。表单可以填写镜像、名称、端口、环境变量、卷、命令、重启策略和自动删除选项。缺少镜像时，Desktop 会先拉取。容器启动后，Desktop 会打开它的日志。[在 Desktop 中管理容器](/blog/gui-containers/)

![Podbag Desktop 0.4.0 的运行容器表单，填写了 nginx:alpine、端口 8080→80 和一个只读卷](desktop-run-zh-CN.png "用表单运行容器。")

Desktop 还新增了：

- 按名称搜索 **设置**。
- 配置引擎选项、网络和 DNS 默认值、镜像仓库代理、任务通知和 Buildx 构建器。
- 在 macOS 上配置共享文件夹、同步共享和虚拟机磁盘。
- 创建私有的本地 Kind 集群，并查看 OpenShift Route。
- 分析镜像安全、运行本地模型、安装声明式扩展。

## 来自 podbag.dev 的 Training

Training 模块现在来自 [podbag.dev 上的目录](/training/)。不用更新 podbag，新模块也会出现。Desktop 会在启动时、打开 **Training** 时以及选择 **刷新** 时更新目录。`podbag lab list` 也会更新目录。

- 共有 27 个模块，涵盖容器、镜像、卷、网络、构建、镜像仓库、Compose 等。
- 每一步都可以在 Podbag Desktop 或 TUI 中完成。每篇指南都写了两种做法。要用 TUI，请运行 `podbag lab start <id> --tui`。
- 模块是数据文件。podbag 用目录中的 SHA-256 校验它，并且从不运行模块文件中的命令。
- 离线时，已安装的模块仍会保留。完成的模块在更新后仍是完成状态。

![Podbag Desktop 0.4.0 中的 Training 模块：每一步都写了在 Desktop 中的操作位置和命令](desktop-training-zh-CN.png "每一步可以在 Desktop 中完成，也可以用命令完成。")

## 压缩不用的镜像

podbag 可以用 zstd 逐个文件压缩没有容器使用的镜像。此功能默认关闭。在我们的测试中，存储从 725 MB 降到了 337 MB。[原理和代价](/blog/idle-image-compression/)

- 运行 `podbag system compression idle` 开启。之后，7 天未使用的镜像会被压缩。
- `podbag system compress` 立即压缩。`podbag system decompress` 解压。
- 使用压缩镜像的容器会先解压它。只有第一次启动会变慢：python 用了 1.4 秒，而平时是 30 ms。
- 更新后，Podbag Desktop 会询问一次。**设置** 中也有开关。

## 网络和 DNS

- 为运行中的容器连接或断开网络。在桥接网络上设置静态地址。容器通过内置的 DNS 服务按名称找到彼此。
- `podbag run` 和 `podbag create` 支持 `--add-host NAME:IP`、`--dns`、`--dns-search` 和 `--dns-option`，与 Docker 一样。`host-gateway` 表示主机。Compose 的 `extra_hosts` 和 `dns` 现在也会生效。
- 在 macOS 上，`-p 5353:53/udp` 这样发布的 UDP 端口也会像 TCP 端口一样在 localhost 上响应。

## 构建和运行时

- `podbag build` 和 `docker build` 会用你在各个镜像仓库的登录信息拉取私有基础镜像。
- 在原生 Linux 上，可以用 `podbag build --buildkit` 启用托管的 BuildKit。它支持构建密钥、SSH 代理、缓存挂载、外部缓存和多平台导出。
- 新的镜像命令：`podbag image history` 和 `podbag image import`。
- 使用 Linux 设备、DRM 或 NVIDIA GPU，以及只读的根文件系统。
- 在 rootful Linux 引擎上使用 NFS 和本地 Unix 套接字卷驱动。把容器日志发送到 syslog 或 journald。
- 在已注册的 SSH 工作节点上运行 Swarm 服务副本。

[下载 Podbag 0.4.0](https://github.com/SteelCrab/podbag/releases/tag/v0.4.0)

## 只安装 CLI

在 Linux 和 macOS 上，可以不装 Desktop，只使用 CLI。安装程序会为你的 CPU 选择合适的版本，Intel Mac 也一样。它还会验证下载文件的 SHA-256 校验和。

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.4.0 sh
podbag --version
```

以后要更新这个 CLI，运行 `podbag upgrade`。

[完整变更记录](https://github.com/SteelCrab/podbag/blob/v0.4.0/CHANGELOG.md#v040-2026-11-28)
