---
title: "三个 Terraform 镜像目录共用一份 AWS 提供程序"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "在首尔和东京的三个项目部署 Fargate 服务。用硬链接共享提供程序节省了 657.11 MiB 本地磁盘，并在 Docker 卷上验证了同一布局。"
image: architecture.png
image_alt: "AWS 云内的首尔和东京 VPC，以及云外的 Terraform 执行端和提供程序卷。"
draft: false
---

PODBAG 按文件管理容器镜像。如果多个镜像包含内容相同的文件，镜像存储可以只保留一份。我们想知道，运行 Terraform 时能否沿用这个思路。

一个项目部署在首尔，另一个部署在东京。只要运行平台和 AWS 提供程序版本相同，两者就可以使用完全相同的提供程序二进制文件。如果每个项目保留独立的镜像目录，但让这些路径指向同一个文件，会怎样？我们预期这样能节省磁盘空间，也能让操作系统复用已经载入内存的文件页。为验证这个想法，我们在三个项目中分别测量了磁盘占用、文件驻留页和 Terraform 进程内存。

## 在私有 Fargate 服务上重新测量 {#fargate}

首尔开发、首尔生产和东京生产各有一个跨两个可用区的 VPC。公网 ALB 仅允许测试客户端的 /32 地址。两个私有 Fargate 任务从区域 ECR 拉取相同摘要的镜像。ECR 和日志使用接口端点，镜像层通过 S3 网关端点获取。

![在私有 Fargate 服务上重新测量](fargate.svg)

| 方式 | 镜像目录 · MiB | 文件缓存 · MiB | 计划或查询 RSS · MiB | HTTP 就绪 · 秒 | 删除 · 秒 |
| --- | ---: | ---: | ---: | ---: | ---: |
| AWS CLI | — | — | {{n:87.59}} | {{n:54.79}} | {{n:240.04}} |
| Terraform CLI | {{n:1166.39}} | {{n:100.75}} | {{n:440.98}} | {{n:54.98}} | {{n:233.56}} |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:446.57}} | {{n:54.96}} | {{n:243.59}} |
| PODBAG | {{n:985.76}} | {{n:985.69}} | {{n:442.62}} | {{n:60.80}} | {{n:233.49}} |
| PODBAG + links | {{n:328.65}} | {{n:328.56}} | {{n:463.48}} | {{n:60.41}} | {{n:234.04}} |

磁盘和文件缓存是三个目录的总量。其余列是三个根模块各运行一次的中位数。AWS CLI 直接查询 ECS。Terraform 计划复用已有基础设施状态。macOS 保留原有缓存。

与普通 PODBAG 相比，硬链接节省了 {{n:657.11}} MiB（{{n:66.66}}%）磁盘和 {{n:657.12}} MiB 常驻文件页。Docker 卷的三次离线初始化也只保留一份文件，磁盘为 {{n:328.64}} MiB，缓存为 {{n:328.56}} MiB。

15 次部署均通过 ALB 的 HTTP 200 健康检查和任务内的响应内容检查，两个目标健康，两个任务的镜像摘要均匹配。每个任务预留 512 MiB，应用进程 RSS 为 {{n:0.39}}–{{n:0.43}} MiB。

每轮保留网络和 ALB。销毁后，两个区域中所查的测试资源均为零。 审计时，有 6 个已停用的任务定义修订版本仍为 DELETE_IN_PROGRESS。

[配置](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/README.md) · [原始数据](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/measurements.json) · [AWS ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html) · [ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/delete-task-definition-v2.html)

## 初次实验的 VPC 和安全组

开发环境首尔、生产环境首尔和生产环境东京各有一个根模块。每个根模块创建一个 VPC 和一个没有出入站规则的应用安全组。AWS 外部的执行端共用一种官方 Terraform 容器镜像。发布脚本按锁文件验证软件包，计算文件哈希，再将同一份文件硬链接到各个目录。项目以只读方式挂载卷。

![AWS 云内的首尔和东京 VPC，以及云外的 Terraform 执行端和提供程序卷。](architecture.svg)

## 磁盘、文件缓存与进程内存

在 Apple M5 上，Docker 和 PODBAG 各使用一台 5 vCPU、6 GiB 的 Linux ARM64 虚拟机。版本为 Terraform 1.10.0 和 AWS 提供程序 5.0.0。仅清除测试文件的缓存后，依次初始化三个根模块，按 inode 统计驻留页。普通副本从 328.56 增至 657.12 和 985.69 MiB；硬链接始终为 328.56 MiB。

| Linux 镜像目录 | 磁盘 · MiB | 文件缓存 · MiB | plan 峰值 RSS · MiB |
| --- | ---: | ---: | ---: |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:401.11}} |
| PODBAG | {{n:985.77}} | {{n:985.69}} | {{n:434.85}} |
| PODBAG · hard links | {{n:328.64}} | {{n:328.56}} | {{n:432.81}} |

RSS 取三个根模块各自进程树采样峰值的中位数。RSS 与文件缓存有重叠。使用硬链接后 plan 仍需约 433 MiB。若无需独立路径，共用一个 Terraform 镜像目录也只需一份文件。相同类型文件系统上的 Docker 卷也能使用硬链接。

macOS 原生 Terraform 的三个镜像目录占用 1,166.39 MiB，plan 的峰值 RSS 中位数为 399.97 MiB。文件复制后已驻留内存。AWS CLI 无需 Terraform 提供程序。其安装占用 199.64 MiB，只读查询 VPC 后有 31.94 MiB 的安装文件驻留内存，查询的峰值 RSS 中位数为 127.48 MiB。

## 在 AWS 中创建和删除

每种方式在每个根模块中创建并删除一个 VPC 和一个应用安全组。表格为每个根模块一次、共三次的合计。Terraform 包含 init、plan、apply 和 destroy。AWS CLI 统计直接创建和删除命令，单独验证和下载耗时不计入。

| 方式 | 创建 · 秒 | 删除 · 秒 | 总计 · 秒 |
| --- | ---: | ---: | ---: |
| AWS CLI | {{n:10.23}} | {{n:5.73}} | {{n:15.96}} |
| Terraform CLI | {{n:13.46}} | {{n:13.94}} | {{n:39.24}} |
| Docker | {{n:13.20}} | {{n:13.34}} | {{n:32.20}} |
| PODBAG | {{n:12.75}} | {{n:12.62}} | {{n:29.76}} |
| PODBAG · hard links | {{n:14.05}} | {{n:13.65}} | {{n:32.41}} |

15 个 VPC 和 15 个应用安全组均已删除。查询两个区域后，这些 VPC 下的路由表、网络 ACL、安全组和网络接口均为零。

## 运行示例

先执行离线验证。团队部署示例使用独立的 S3 状态键、原生锁、KMS 加密、账户校验和短期角色凭证。实测采用本地状态，未计入 S3 后端耗时。

```sh
cd dev/bench/terraform-aws
export TF_MIRROR_VOLUME=tf-aws-example
./prepare.sh "$TF_MIRROR_VOLUME"
podbag run --rm --network none -v "$PWD:/lab:ro" -v "$TF_MIRROR_VOLUME:/store:ro" \
  --entrypoint /bin/sh docker.io/hashicorp/terraform:1.10.0 /lab/tests/offline.sh
```

[示例与步骤](https://github.com/SteelCrab/podbag/tree/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws) · [原始数据](https://github.com/SteelCrab/podbag/blob/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws/measurements.json) · [AWS 安全指南](https://docs.aws.amazon.com/prescriptive-guidance/latest/terraform-aws-provider-best-practices/security.html) · [AWS 架构图标](https://aws.amazon.com/architecture/icons/)
