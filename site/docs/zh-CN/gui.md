用 Podbag Desktop 管理容器、镜像、卷、网络、Git 沙箱、Terraform 项目和 Kubernetes。本指南适用于 Podbag 0.6.1。

![Podbag Desktop 的容器列表、引擎和侧边栏](/home/desktop-zh-CN-light.png)

## 窗口和引擎 {#workspace}

- 从侧边栏打开页面。资源列表支持搜索和刷新。用工具栏的后退和前进按钮浏览访问记录。用 `Command+K` (macOS) 或 `Ctrl+K` (Linux 和 Windows) 聚焦搜索框。
- 拖动侧边栏边缘调整宽度，双击恢复默认宽度。用工具栏按钮、macOS 的 `Control+Command+S` 或 Linux 和 Windows 的 `Ctrl+B` 展开或收起侧边栏。
- 在 **设置 → 引擎** 中选择 Podbag、Docker、Podman、Kiri、Docker 上下文或套接字。TUI 共用已保存的选择。可用操作取决于所选引擎。
- 通过托盘或 macOS 菜单栏打开窗口，查看引擎状态和运行中的容器数量。在 macOS 上还可以启动或停止虚拟机。关闭窗口后停止轮询。选择退出可结束应用。状态栏显示版本、更新和终端命令。用 `Command+,` 或 `Ctrl+,` 打开设置。
- 在 macOS 上，虚拟机空闲时会关机。侧边栏、托盘和状态栏随后显示 **睡眠模式**。下一条容器命令会再次启动虚拟机。也可以选择 **启动虚拟机**。

## 运行和管理容器 {#containers}

1. 打开 **容器 → 运行容器**。也可以在 **镜像** 中选择镜像的运行按钮。
2. 输入 `nginx:alpine` 等镜像引用。按需指定名称和 TCP 或 UDP 端口。留空主机端口，让引擎自动选择。
3. 在 **更多选项** 中设置环境变量、命令、重启策略或退出时删除。可以将命名卷或主机绝对路径挂载到容器中的路径，按需选择只读。
4. 启动容器。应用会先拉取缺失的镜像，再打开容器详情和日志。

在列表中启动、停止、重启或删除容器。引擎支持时，还可以暂停、恢复、重命名、查看资源用量和进程。在详情中查看实时日志、配置和已发布的端口。可以打开端口对应的网页，也可以进入容器运行 `sh`。批量清理前确认引擎和资源。

## 镜像和镜像仓库 {#images}

- 打开 **镜像 → 拉取镜像**。快捷键是 `Command+Shift+P` 或 `Ctrl+Shift+P`。引擎支持搜索时，可以搜索 Docker Hub 并选择标签。也可以输入 `ghcr.io/owner/app:1` 等完整引用，或选择仓库预设。
- 用 **登录** 输入用户名和密码或令牌。ECR、Google Artifact Registry 和 ACR 使用界面提供的云端登录命令。自建仓库需要输入服务器和可选端口。
- 选择 Podbag 引擎后，用 **从 Docker 导入** 复制本地 Docker 中选定的带标签镜像。
- **镜像** 中每个镜像只显示一次。仓库名和标签分列显示。搜索会匹配名称、标签、镜像 ID 和摘要。
- 打开镜像查看详情、压缩状态和大小，也可以运行容器或删除镜像。在 **设置 → 引擎** 中配置自动压缩。
- 使用 Podbag 时，打开镜像并选择 **文件**。选中文件可查看其大小、共享该文件的镜像以及添加它的层。选择 **镜像层** 可查看每层添加或修改了哪些文件。
- 安装 Trivy 后，在镜像详情选择 **安全 → 扫描镜像**，查看软件包和漏洞。首次扫描和更新数据库需要网络。[镜像扫描详情](/docs/reference/#image-security-analysis)

## 卷和网络 {#storage}

- 在 **卷 → 创建卷** 中输入名称。在列表中查看详情或删除卷。删除前检查有哪些容器使用它。
- 在 **网络** 中查看名称、驱动和连接。可以删除未使用的网络。
- 在 **设置 → 网络** 中更改 Podbag 引擎的默认网桥和内置 DNS。[网络设置详情](/docs/reference/#desktop-network-settings)

## Git 沙箱和 Terraform {#projects}

选择本地 Podbag 引擎后才能使用这些页面。

1. 打开 **Git 沙箱**，选择 **新建沙箱**。用 **浏览…** 选择本地仓库并选择分支，或输入提交或其他 Git 引用。在 **选项** 中设置工作区名称或运行时镜像。然后选择 **创建沙箱**。仓库中还没有提交时，选择 **创建首次提交和沙箱**。
2. 选择工作区，可以在 `/workspace` 中打开其 shell、重命名工作区，或用 **保存 Git 补丁** 导出修改。基于同一提交的工作区，相同的文件只存储一次。每个工作区单独保存自己的修改。**快速指南** 会再次显示这些步骤。
3. 要连接编码智能体，选择工作区，再选择 **复制 MCP 设置**。要让智能体在仓库中创建工作区，在 **新建沙箱** 下选择 **复制仓库 MCP 设置**。将该条目粘贴到智能体的 MCP 服务器设置中，然后重新加载设置。[Git 沙箱详情](/docs/reference/#sandboxes-from-git-commits)

打开 **Terraform**，在项目中运行 `init`、`validate` 或 `plan`。输入项目文件夹的绝对路径和 AWS 提供程序版本。版本相同的项目共用一个只读的本地提供程序镜像。`init` 之后，卡片会对比项目文件总量和镜像的磁盘占用。版本留空时，使用项目常规的提供程序安装方式。[Terraform 详情](/docs/reference/#terraform-projects)

## Kubernetes 和迁移 {#kubernetes}

1. 在主机上安装 `kubectl`。打开 **Kubernetes** 查看 **集群**：本地集群和 kubeconfig 中的上下文。**状态** 显示 **已连接** 或 **无法连接**。
2. 选择集群和命名空间，浏览 Pod、Service、Deployment 或 PVC。打开列表中的对象可查看 JSON。使用 OpenShift 时还会显示 Route。在侧边栏选择 **Kubernetes** 可返回集群列表。
3. 选择 **添加集群** 打开 **安装本地 Kubernetes**。桌面软件包自带 Kind。macOS 上还需安装 Docker CLI。选择引擎、Kubernetes 版本和节点数，然后选择 **创建集群**。创建集群期间可以关闭对话框。[各平台的要求](/docs/reference/#local-development-cluster)
4. 已有本地集群时，按钮显示为 **管理本地集群**。重置或移除会删除该集群的工作负载和数据。

在 **Pod 运行时** 中，默认使用 containerd。**Podbag（实验性）** 让 Podbag 用 `podbag cri serve` 运行 Pod。它在 macOS 上需要 Podbag 虚拟机，在 Linux 上需要以 root 运行的 Podbag 引擎。每次创建都会下载系统镜像（约 560 MB）。

在 **迁移** 中选择引擎或 Kubernetes，然后选择来源、资源和目标。复制完成后检查目标验证结果。引擎之间可以复制镜像、卷和已停止的容器。集群之间支持独立的 Pod、Service、Deployment 和文件系统类型的 PVC。开始前检查目标是否已有同名资源。[迁移限制](/docs/reference/#migrate-between-engines-or-kubernetes-clusters)

## 实训、模型和扩展 {#tools}

- 在 **Training** 中选择练习并开始。练习中的容器和卷位于独立的工作空间。按步骤操作并检查结果。[桌面应用实训](/training/gui/)
- 在 **Training** 中可以按模块标题、步骤名称或 `podbag logs` 等命令搜索。练习进行时，侧边栏在 **Training** 旁显示 **进行中**。**实验容器** 和 **实验卷** 位于其下方。
- 用 **模型** 前先安装 Ollama。选择 **启动运行器**，输入模型名称并拉取。通过表单生成文本。卸载模型会释放工作内存，停止运行器将结束正在运行的任务。[本地模型](/docs/reference/#local-models)
- 通过 **扩展 → 安装清单** 添加 Podbag 的 JSON 清单。可以启用、停用或删除扩展。显示引擎资源计数需要单独授权。[清单示例](/docs/reference/#desktop-extensions)

## 设置、更新和 Docker CLI {#settings}

| 设置 | 可执行的操作 |
|---|---|
| 外观和语言 | 选择浅色、深色或跟随系统。切换显示语言。 |
| 启动和通知 | 设置登录时启动。选择是否显示常规通知。错误仍会显示。 |
| 引擎配置 | 编辑本地 Podbag 的 `config.toml`。可以只验证，也可以验证后保存。 |
| 镜像仓库代理 | 配置转发仓库请求的端点。[代理详情](/docs/reference/#registry-proxies) |
| Linux 虚拟机 | macOS 上管理启动、停止、重启、CPU、内存、空闲时间、共享和磁盘。空闲关机后，状态为 **睡眠模式**。停止或重启可能有容器在运行的虚拟机前，桌面应用会先确认。Windows 上可以查看、启动或停止 WSL。[虚拟机详情](/docs/reference/#macos) |
| 同步共享文件夹 | 在 macOS 主机与虚拟机之间同步文件夹。可添加共享或立即同步。[同步详情](/docs/reference/#synchronized-shares) |
| 关于和更新 | 查看应用与 CLI 版本。有新版本时，状态栏会显示更新按钮。通过发布软件包安装的应用可以在设置中更新。在 Arch Linux 上，用 `pacman -U` 安装新软件包。 |
| 终端命令 | 让终端可以使用应用自带的 `podbag`。如果单独安装了 CLI，也可以查看其路径。 |
| Docker 命令 | 从状态栏或设置将 `docker` 切换到 Podbag，或恢复以前的上下文。设置了 `DOCKER_HOST` 的终端优先使用该地址。 |

按名称或相关词搜索设置。如果操作失败，查看报错并确认所选引擎正在运行。
