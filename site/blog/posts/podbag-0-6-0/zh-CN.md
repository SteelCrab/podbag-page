---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "为 Git 分支创建独立沙箱，通过共享 AWS provider 文件运行 Terraform，让空闲的 Windows 和 Linux 引擎进入休眠模式。"
image: card-zh-CN.png
image_alt: "Podbag 0.6.0"
draft: false
---

多个编码智能体同时修改同一个 Git 工作树时，修改可能相互冲突。Podbag 0.6.0 已经发布，带来了 Git 快照沙箱、Terraform 操作和 Windows、Linux 引擎的空闲休眠模式。

## 用 Git 快照创建分支工作空间 {#git-sandboxes}

沙箱可以从本地分支或提交启动。内容和 Git 文件模式相同的已跟踪文件在快照之间共享存储，每个工作空间独立保存自己的修改。

在 Desktop 中打开 **Git 沙箱**，选择 **新建沙箱**，指定仓库和分支或提交。在 TUI 中按 `W`。还可以复制所选工作空间的 MCP 配置，将编码智能体连接到该空间。

![Podbag Desktop 的 Git 沙箱界面及选中的分支](/images/git-sandboxes/desktop.png "使用示例工作空间数据的开发预览。")

在 Git 仓库中使用 HEAD 创建工作空间，修改文件，并把改动导出为 Git 补丁。

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

在原始基准提交上检查并应用补丁。为导出补丁保留原始仓库。快照包含所选提交中的已跟踪文件。对于未提交的改动或子模块，可以通过 `--workspace` 使用目录沙箱。

在 Linux ARM64 上进行的开发版本公开测试中，10 个分支各含 300 MiB 文件，快照额外占用 {{n:442.20}} MiB 磁盘空间。[10 分支基准测试](/blog/git-sandbox-worktree-benchmark/) 记录了存储、内存和准备时间的测量结果。

## 共享 AWS 镜像的 Terraform {#terraform}

Podbag 在引擎中运行 Terraform 1.10.0。选择相同 AWS provider 版本的项目可以复用共享本地镜像中的已验证文件。Terraform 界面会显示项目文件总大小和镜像实际占用的磁盘空间。

![Podbag Desktop 中的 Terraform 命令和镜像磁盘用量](terraform-mirror.png "使用示例镜像数据的开发预览。")

在 Terraform 项目目录中运行以下命令，也可以在 Desktop 中打开 **Terraform**。在 Podbag TUI 中按 `T`。

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[查看 Terraform provider 镜像基准测试](/blog/terraform-aws-provider-mirrors/)。

## 休眠模式与 Windows TUI {#platforms}

- Windows 中基于 WSL 的引擎和 Linux 按需服务会在空闲时休眠，并在下一条容器命令到来时自动启动。正在运行的工作负载会让引擎继续运行。
- Windows Console Host 中的 TUI 使用兼容的字符来显示图标、边框和按键提示。

## 更新与下载 {#downloads}

0.5.0 之后的两个版本也改进了更新功能。

- 从 0.5.1 起，`podbag upgrade` 可以一起检查 CLI 和已安装的 Desktop 版本，并安装可用更新。
- 0.5.2 增加了 x86-64 和 ARM64 的 [NixOS flake 支持](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos)，Desktop 在有新版本时显示更新控件。

运行以下命令更新已有安装并确认版本。

```sh
podbag upgrade
podbag --version
```

Linux CLI 的不同构建使用各自的文件名。glibc 版本在 Debian 12 上构建，musl 版本采用静态链接。

| Linux 构建 | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| 静态 musl | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

两种构建都可以使用 [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS) 校验。也可以通过 [crates.io](https://crates.io/crates/podbag/0.6.0) 安装 CLI，执行 `cargo install podbag --version 0.6.0 --locked`。

[下载 Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [完整变更记录](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)
