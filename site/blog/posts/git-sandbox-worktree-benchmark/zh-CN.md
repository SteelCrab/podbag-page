---
title: "十个 Git 分支，共用一份相同文件"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [git, sandboxes, storage]
summary: "每个分支包含 300 MiB 文件。十个分支的额外磁盘占用从 3,001.71 MiB 降至 442.20 MiB，首次准备多用 13.11 秒。"
image: benchmark.png
image_alt: "磁盘、文件内存和准备时间对比"
draft: false
---

PODBAG 可以在多个容器镜像间共享相同文件。我们想知道，当十个任务在不同分支上并行修改代码时，能否独立保存改动，同时共享磁盘上和内存中读取的文件。

## 不同分支如何共享文件 {#architecture}

在 Docker 中，我们为每个分支创建 Git 工作树，再将其挂载到独立容器中。在 PODBAG 中，每个沙箱从分支的指定提交创建只读快照。内容和 Git 文件模式一致的文件共享同一份数据。每个沙箱的修改都写入自己的可写层。

![十个独立工作树与共享文件的十个快照](architecture.png)

## 十个分支的测量结果 {#results}

每个分支中有 285 MiB 相同文件和 15 MiB 独有文件。十个工作树共存储 3,000 MiB 文件数据。快照保存一份 285 MiB 的公共文件和共计 150 MiB 的独有文件，合计 435 MiB。

| 指标 | Docker + Git worktree | PODBAG |
| --- | ---: | ---: |
| 额外磁盘占用（含元数据，MiB） | {{n:3001.71}} | {{n:442.20}} |
| 已读取文件的内存占用（PSS，MiB） | {{n:3000.0}} | {{n:434.8}} |
| 首次准备（秒） | {{n:4.83}} | {{n:17.94}} |
| 再次准备相同分支（秒） | {{n:6.79}} | {{n:0.05}} |

额外磁盘占用减少了 85.3%，所读文件的内存占用减少了 85.5%。我们仅统计跟踪文件映射的 PSS。该指标按共享进程数分摊内存页。

我们在同一台 Linux ARM64 虚拟机（4 vCPU、6 GiB 内存、ext4）中预置了仓库和运行镜像。Docker 29.5.2 与基于 PODBAG 0.5.2 的开发版本各做了一次首次准备和一次重复测量。重复前删除工作树和沙箱，并保留 PODBAG 的快照缓存。

![磁盘、文件内存和准备时间对比](benchmark.png)

在另一次 8 MiB 的模型实验中，两种方式的十个任务都共用了 903 个输入 token 和 163 个输出 token。

## 选择分支并导出修改 {#workflow}

在 Desktop 的 Git sandboxes 页面用 Browse 选择仓库，然后搜索分支。在终端中进入仓库，运行 `podbag tui` 并按 W。Desktop 截图使用演示数据，TUI 和 CLI 截图来自运行中的 Linux 引擎。

![Desktop 沙箱列表](desktop.png)

![Desktop 分支搜索](desktop-branches.png)

![TUI 分支选择](tui.png)

CLI 可以从当前提交启动沙箱。完成修改后，在原始提交上检查导出的补丁。本次测试导出的 20 个补丁全部通过检查。

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

![CLI 操作示例](cli.png)

[原始测量数据（JSON）](measurements.json) · [功能实现 PR](https://github.com/SteelCrab/podbag/pull/320)
