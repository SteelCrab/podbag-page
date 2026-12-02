---
title: "不用 containerd 的 Kind：用 Podbag 运行 30 个 Pod，占用 444 MiB"
date: 2026-12-02
author: steelcrab
categories: [engineering, benchmarks]
tags: [kind, kubernetes, k3s, cri, containerd]
summary: "我们让 Podbag 代替节点中的 containerd，运行 Kind 集群的 Pod。运行 30 个 Pod 的节点占用 444 MiB，而不是 749 MiB。随后我们运行了 Kubernetes 一致性测试、1,000 个 Pod 和 8 小时的故障测试。"
image: card-zh-CN.png
image_alt: "不用 containerd 的 Kind：用 Podbag 运行 30 个 Pod，占用 444 MiB"
draft: false
---

Kind 节点是一个容器。在它里面，由 containerd 运行 Pod。Podbag 有自己的 CRI 服务器 `podbag cri serve`。CRI 是 kubelet 启动 Pod 时使用的接口。所以我们提出一个问题：如果由 Podbag 运行 Kind 节点的 Pod，会怎样？

我们先测量了内存。然后检验了这个结果是否可信。这个选项现在是 podbag main 分支上的实验性设置，会随下一个版本发布。

## 节点中有什么变化

- **使用 containerd**：kubelet 调用 containerd。每个 Pod 有一个 shim 进程和一个 pause 进程，然后才是它的应用。
- **使用 Podbag**：kubelet 调用 `podbag cri serve`。每个 Pod 只有它的应用。一个小进程监视节点上的所有容器。

所以在使用 containerd 的节点上，每个 Pod 增加 3 个进程；使用 Podbag 时只增加 1 个。

## Kind 集群的内存

笔记本上的 Linux 虚拟机 · Ubuntu 26.04 · ARM64 · 4 个 CPU · 3.8 GiB · kind v0.33.0 · `kindest/node` v1.35.8 · podbag 0.4.1 · Pod：运行 `sleep` 的 `busybox:1.36`

两列中的 Kind 节点都由 Podbag 运行。只有节点内的运行时不同。我们创建集群，并每次添加 10 个 Pod。每个值是系统为集群占用的内存，取 3 轮的中位数。

| 集群 | 节点内为 containerd | 节点内为 Podbag |
|---|---:|---:|
| 1 个节点，无 Pod | {{n:492.8}} MiB | {{n:386.8}} MiB |
| 1 个节点，30 个 Pod | {{n:748.7}} MiB | {{n:444.2}} MiB |
| 3 个节点，无 Pod | {{n:711.4}} MiB | {{n:526.9}} MiB |
| 3 个节点，30 个 Pod | {{n:970.8}} MiB | {{n:584.6}} MiB |
| 每增加一个 Pod | {{n:8.5}} MiB | {{n:1.9}} MiB |
| 每增加一个工作节点 | {{n:109}} MiB | {{n:70}} MiB |

一个节点上有 30 个 Pod 时，集群少占用 {{n:304.5}} MiB。大部分来自 Pod：每个 Pod 占用 {{n:1.9}} MiB，而不是 {{n:8.5}} MiB。

## 结果可信吗？

一个小数字还不够。运行时必须正确，而且要连续几个小时保持正确。所以我们在 AWS 上搭建了两个 k3s 集群，每个有 4 个节点。一个用 k3s 自带的 containerd 运行 Pod。另一个用 `podbag cri serve` 运行 Pod。两者的机器和 k3s 版本相同。

8 × m7i-flex.large · x86_64 · 2 vCPU · 8 GiB · Ubuntu 26.04.1 LTS · Linux 7.0.0-1018-aws · k3s v1.37.2+k3s1 · containerd 2.3.7-k3s1 · Podbag：2026-12-01 main 分支的构建，全部包含在 [18aeb37](https://github.com/SteelCrab/podbag/commit/18aeb37cfd7baf673e0ffea88fff52e0ffa0dcbf) 中

### 一致性测试和真实应用

- **Kubernetes 一致性测试**：Podbag 通过了 462 项中的 461 项。失败的那一项检查 API 服务器，它在 containerd 集群上也失败了。
- **CRI 验证**（critest v1.37.0）：117 项测试通过，没有失败。
- **真实应用**：13 项检查中 13 项通过。检查涵盖 Web 应用发布、Redis、使用卷且数据在 Pod 重启后仍保留的 PostgreSQL、ConfigMap、Secret、Service DNS、20 个 Pod 的 Job、日志、CronJob 和 port-forward。在负载下进行滚动更新时，532 个请求中失败 0 个。

### 300 个 Pod，然后 {{n:1000}} 个 Pod

我们在 4 个节点上启动 300 个 Pod，再删除它们。然后一个 Job 运行 {{n:1000}} 个短时 Pod，每次 25 个。下文的“运行时”指一个节点上容器运行时的进程。PSS 是进程占用的内存，共享页只计算一次。

| 测量项 | containerd | Podbag |
|---|---:|---:|
| 300 个 Pod 就绪 | {{n:21}} s | {{n:15}} s |
| 300 个 Pod 删除完成 | {{n:15}} s | {{n:14}} s |
| {{n:1000}} 个短时 Pod 完成 | {{n:138}} s | {{n:105}} s |
| 每个节点的运行时进程数，0 → 75 个 Pod | 3–9 → 153–159 | 2 → 2 |
| 每个节点的运行时内存（PSS），0 → 75 个 Pod | 135–149 → 575–596 MiB | {{n:6.8}}–{{n:9.7}} → {{n:6.8}}–{{n:9.7}} MiB |
| 每个节点的运行时打开文件数，0 → 75 个 Pod | 61–181 → {{n:3012}}–{{n:3126}} | 22–37 → 402–407 |

两个集群上的 {{n:1000}} 个 Pod 全部成功。测试后，Podbag 没有留下任何残留：cgroup、挂载、网络命名空间和打开的文件都与之前相同。

### 带故障运行 8 小时

每个集群在 8 小时内通过 Service 处理 HTTP 请求，并向 PostgreSQL 写入行。每 5 分钟，一个脚本在一个节点上制造一次故障，共 93 次：杀死 Web 服务器进程（23）、杀死运行时（16）、重启 kubelet（16）、杀死监视容器的进程（16）、让节点与服务器断开 30 秒（15）、重启节点（7）。

| 测量项 | containerd | Podbag |
|---|---:|---:|
| 发送的请求 | {{n:133440}} | {{n:132857}} |
| 失败的请求 | {{n:0.27}}% | {{n:0.26}}% |
| 失败的数据库写入 | {{n:2831}} 次中 27 次 | {{n:2832}} 次中 19 次 |
| 每个节点的运行时内存（PSS） | 132–193 MiB | {{n:7}}–{{n:9.5}} MiB |
| 每个节点的运行时打开文件数 | 60–181 | 27–32 |

最后，4 个节点全部就绪，每个 Pod 都在运行。每一次得到响应的数据库写入都在表中。Podbag 的内存和打开文件数在 8 小时内没有增长。

## 使用方法

这个选项是实验性的，默认仍是 containerd。

```sh
podbag kube create --runtime podbag
kubectl get nodes -o wide      # CONTAINER-RUNTIME 显示 podbag://
```

- 在 Podbag Desktop 和 TUI 中，创建本地集群时，在**Pod 运行时**下选择**Podbag（实验性）**。
- 在 macOS 上需要 Podbag 虚拟机，在 Linux 上需要以 root 运行的 Podbag 引擎。
- 节点使用原版 Kind 节点镜像。Podbag 在每个节点中挂载 4 个小文件，因此不需要构建节点镜像。
- 重置后，这个选择仍然保留。

[GitHub 上的改动](https://github.com/SteelCrab/podbag/pull/252) · [Kind](https://kind.sigs.k8s.io/) · [k3s](https://k3s.io/) · [critest](https://github.com/kubernetes-sigs/cri-tools) · [Kubernetes 一致性测试](https://github.com/cncf/k8s-conformance)
