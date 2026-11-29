---
title: "Podbag Training · 重启已停止的容器"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, restart, training]
summary: "用 on-failure 让 Podbag 重新启动失败的任务，统计重启次数，然后了解 always 的工作方式，以及 podbag stop 如何结束重启。"
outline: "实验流程"
draft: false
---

重启策略告诉 Podbag 容器停止后该怎么做。Podbag 可以只在出错后重新启动容器，也可以在每次退出后都重新启动。在本模块中，你将运行一个总是失败的任务和一个总是结束的容器，观察 Podbag 如何重新启动它们。

**预计用时** 10 分钟。

![podbag __restart 在 job 失败后重新启动它三次，并在 app 每次退出后重新启动它，直到 podbag stop](architecture-zh-CN-light.svg)

## 开始模块

在 Podbag Desktop 中打开 **Training**，选择**重启已停止的容器**。点击**刷新**后会出现新模块。也可以在终端中运行以下命令：

```sh
podbag lab start restart-policies
```

需要 Podbag 0.4.0 或更高版本。出现 `training $` 提示符后继续。

要在 TUI 而不是 Podbag Desktop 中完成这些步骤，请加上 `--tui`。

```sh
podbag lab start restart-policies --tui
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

## 运行会失败的任务

运行一个名为 `job` 的容器。它打印 `try`，然后以错误码 `1` 结束。选项 `--restart on-failure:3` 会在出错后重新启动它，最多 3 次。

```sh
podbag run -d --name job --restart on-failure:3 docker.io/library/busybox:1.37.0 sh -c 'echo try; exit 1'
```

Podbag 没有守护进程。容器停止时，一个小型 `podbag __restart` 进程会重新启动它。第一次重启前等待 100 ms，之后每次等待的时间是上一次的两倍。Podbag 会等到 `job` 重启 3 次。

## 统计重启次数

`podbag inspect` 以 JSON 格式显示容器详情。查找 `restart_count`。

```sh
podbag inspect job
```

`"restart_count": 3` 这一行表示重启了 3 次。之后 `job` 以错误码 `1` 彻底停止。Podbag 会检查这一行。

## 在日志中查看每次尝试

日志会保留每次运行的输出。

```sh
podbag logs job
```

- **在 Podbag Desktop 中：** 选择**实验容器 → job → 日志**。
- **在 TUI 中：** 在**容器**中选择 `job`，然后按 `l`。

`try` 打印了 4 次：第一次运行和 3 次重启。Podbag 会检查是否有 `try` 这一行。

删除这个任务。它已经停止，所以 `rm` 不需要 `-f`。

```sh
podbag rm job
```

- **在 Podbag Desktop 中：** 选择**实验容器 → job → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `job`，按 `d`，再按 `y`。

## 每次退出后都重新启动容器

选项 `--restart always` 会在容器每次退出后都重新启动它，正常退出也是如此。这个容器打印 `start`，等待 2 秒，然后以退出码 `0` 结束。

```sh
podbag run -d --name app --restart always docker.io/library/busybox:1.37.0 sh -c 'echo start; sleep 2'
```

Podbag 会等到 `app` 至少重启一次。在 Podbag 中，`--restart unless-stopped` 的效果相同，因为机器启动时不会有程序自动启动容器。

## 停止容器

`podbag stop` 停止容器。它也会停止自动重启，直到下一次 `start`。

```sh
podbag stop app
```

- **在 Podbag Desktop 中：** 选择**实验容器 → app → 停止**。停止按钮是 `app` 这一行最右侧的 □ 图标。
- **在 TUI 中：** 在**容器**中选择 `app`，然后按 `x`。

Podbag 会检查 `app` 是否已停止。列出所有容器，确认它保持停止状态。

```sh
podbag ps -a
```

`app` 的状态是 `Exited`。Podbag 会检查这个词。

## 再次启动

`podbag start` 启动容器，并重新开启自动重启。

```sh
podbag start app
```

- **在 Podbag Desktop 中：** 选择**实验容器 → app → 启动**。
- **在 TUI 中：** 在**容器**中选择 `app`，然后按 `s`。

Podbag 会检查 `app` 是否正在运行。

## 清理并结束

删除容器。它可能正在运行，所以 `-f` 会先停止它。然后结束实验。

- **在 Podbag Desktop 中：** 选择**实验容器 → app → 删除**并确认。
- **在 TUI 中：** 在**容器**中选择 `app`，按 `d`，再按 `y`。

```sh
podbag rm -f app
exit
```

临时实验资源会被删除。Training 会显示该模块已完成。
