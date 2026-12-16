本页说明 Podbag 0.6.1 的引擎设置和兼容范围。完整的 API 项目和示例见[英语原文](https://podbag.dev/docs/reference/)。

## 查找命令 {#commands}

[CLI 指南](/docs/cli/)列出了公开命令与常用选项。用 `podbag <command> --help` 查看已安装版本的详细参数。虚拟机命令见 `podbag vm --help`。

## 编码任务沙箱 {#coding-task-sandboxes}

`podbag sandbox create --name <name> --image <image>` 为新容器的 `/workspace` 提供私有、可写的工作区：可以是文件夹的副本（`--workspace <dir>`），也可以是本地 Git 仓库的某个提交（`--repo`）。每个任务创建一个沙箱。`podbag sandbox exec <name> -- <command>` 在其中运行命令并返回退出码。除非添加 `--network`，沙箱没有网络。它默认移除所有 capability，并限制为 1 个 CPU、1 GiB 内存和 256 个进程。副本包含隐藏文件，请将机密放在该目录之外。`sandbox stop` 保留文件，`sandbox export` 将文件写成 tar 包，`sandbox rm` 删除沙箱。源目录不会改变。

### 从 Git 提交创建沙箱 {#sandboxes-from-git-commits}

`podbag sandbox create --name <name> --image <image> --repo <repository> --ref <ref>` 从本地 Git 仓库已提交的目录树启动沙箱。默认引用为 `HEAD`。`podbag sandbox branches --repo .` 列出分支，`podbag sandbox list` 列出沙箱及其固定的修订版本。内容和 Git 模式都相同的文件在各快照之间共用存储。每个沙箱单独保存自己的更改。快照包含已跟踪的文件、可执行位和符号链接。子模块和非 UTF-8 路径需要使用文件夹沙箱（`--workspace`）。`podbag sandbox patch <name>` 将新增、修改和删除连同基准提交 ID 写成 Git 补丁。请将补丁应用到相同的基准提交。引擎需要 `PATH` 中有 Git；在 macOS 上由 Podbag 虚拟机提供。在桌面应用中打开 **Git 沙箱**。在 TUI 中，使用本地引擎时按 `W`。

要通过 MCP 连接编码智能体，在桌面应用中选择 **复制 MCP 设置**。也可以运行 `podbag sandbox mcp --sandbox <name>` 连接一个工作区，或运行 `podbag sandbox mcp --repo <path>`，让智能体还能列出分支和创建工作区。`--check` 会在启动客户端前验证目标。智能体以 `argv` 数组传递命令。每次运行返回退出码，以及 stdout 和 stderr 各最多 64 KiB 的输出。除非指定 `--image`，新工作区使用 `python:3.13-alpine`，并且没有网络。

## 容器的运行方式 {#how-containers-run}

启动第一个容器时，用户专属的 keeper 开始管理日志和退出。最后一个容器退出后，keeper 默认在 10 秒后退出。容器由 Linux 命名空间隔离。无 root 权限运行时还会使用用户命名空间。

用 `--restart` 选择 `no`、`always`、`unless-stopped` 或 `on-failure[:次数]`。用 `--health-cmd` 与间隔、超时和重试选项配置健康检查。`--no-healthcheck` 也会关闭镜像默认的检查。健康检查和重启策略各自运行。

用 `podbag logs` 读取本地日志。`--log-driver=syslog` 或 `--log-driver=journald` 可以转发新日志，同时保留本地副本。转发目标必须能够从引擎的主机或虚拟机访问。

## 镜像存储和压缩 {#images}

不同镜像可以共享内容相同的文件。在支持的 root Linux 上，Podbag 用 EROFS 和 composefs 呈现镜像文件。其他环境可以使用硬链接目录树。用 `podbag system verify` 校验存储文件的哈希。

自动压缩默认关闭。用 `podbag system compression idle --after 7d` 开启。容器引用的镜像不参与压缩。用 `system compress` 压缩，用 `system decompress <image>` 提前解压。用压缩镜像首次创建容器时需要等待解压。

## 镜像仓库 {#registries}

用 `podbag login <host>` 登录，用 `logout` 退出。Podbag 和 Docker CLI 共用仓库凭据。可以用 `--password-stdin` 传入密码或令牌。用 `pull` 下载。上传时用 `tag` 添加含目标仓库的名称，再运行 `push`。

### 镜像仓库代理 {#registry-proxies}

在 Linux 或 macOS 上选中本地 Podbag 引擎，打开设置中的仓库代理。可以使用引擎环境、直接连接或指定 HTTP(S) 代理。代理地址不应包含凭据。在 macOS 上，虚拟机必须能访问代理。容器内的应用和 BuildKit 各自配置代理。

## 构建镜像 {#builds}

`podbag build -t app:1 .` 使用当前目录的 Dockerfile。`.dockerignore` 可排除输入文件。`--target` 选择阶段，`--no-cache` 跳过缓存。Linux 上的 `--buildkit` 支持多平台、OCI 或本地输出、构建机密、SSH 转发及外部缓存。`commit` 将容器更改保存到镜像，`export` 将容器文件保存为 tar。

## 诊断 {#checks}

`podbag info` 显示引擎版本、按状态统计的容器数、镜像数、存储和系统资源。`podbag info --json` 输出与 Docker API 的 `GET /info` 相同的报告。`podbag check` 检查主机能否运行容器。`podbag check-image <image>` 检查程序的 CPU 和 C 库兼容性。如果存储文件损坏，可用 `system verify --fix` 移除引用这些文件的未用镜像，再重新拉取或加载。

## 卷和驱动 {#volumes}

`-v name:/dir` 挂载命名卷，`-v /dir` 创建匿名卷，`-v ./src:/dir:ro` 以只读方式挂载主机目录。`--tmpfs` 使用内存文件系统。用 `nocopy` 可关闭首次将镜像文件复制到空的本地卷的行为。已停止的容器仍可能引用卷，需先检查再删除。

在具有 NFS 客户端的 root Linux 引擎上可用 `volume create --opt type=nfs` 创建 NFS 卷。也可以用 Unix 套接字配置可信的 Docker v1 卷驱动，并用 `volume create --driver` 选择。

## 资源限制和安全 {#limits-and-security}

`--memory`、`--cpus`、`--pids-limit` 通过 Linux cgroup 生效。无 root 模式需要 systemd 用户会话的资源委派。`--read-only`、`--cap-drop` 和 `--security-opt no-new-privileges` 可以降低权限。`--privileged` 放宽隔离，仅用于需要它的容器。设备和 GPU 需要 Linux root 权限和兼容驱动。`--device-cgroup-rule 'c 189:* rmw'` 按类型和编号允许设备，例如之后才连接的 USB 设备。它需要以 root 运行的 Linux 引擎。

## 查看和更改运行中的容器 {#watch-and-change-containers}

`stats` 显示 CPU、内存、网络和磁盘用量，`top` 显示进程。`pause` 和 `unpause` 暂停或恢复进程。`rename` 修改名称，`update` 修改受支持的限制和重启策略。

## 网络 {#networks}

可选择默认网桥、`host`、`none` 或命名网桥。同一网桥中的容器可以用名称和别名通信。`-p` 发布 TCP 或 UDP 端口。只向本机开放时，将主机 IP 设为 `127.0.0.1`。`--add-host`、`--dns` 和 `--dns-search` 控制域名解析。`host-gateway` 代表主机网关。

### 桌面网络设置 {#desktop-network-settings}

选择本地 Podbag，再打开 **设置 → 网络**。可设置默认 IPv4、IPv6 子网和内置 DNS。子网设置在首次创建默认网桥时生效。DNS 过滤器可筛除 A 或 AAAA 查询，并从相应容器下次启动时生效。显式指定的 DNS 服务器不经过内置 DNS。

## Docker Engine API 和 Compose {#docker-api}

`podbag system service` 在 Unix 套接字上提供 Docker Engine API 1.47，并兼容 1.24 以上的客户端。默认的 Linux 服务在 60 秒没有引擎任务后进入睡眠。运行中的容器和正在执行的命令会让它保持唤醒，下一条 Podbag 命令会唤醒它。在服务启动前用 `PODBAG_ENGINE_IDLE` 以秒为单位设置该时间（`0` 关闭睡眠）。显式指定的 `--timeout` 计算没有打开连接的时间。用 `system docker use` 切换上下文，用 `system docker restore` 恢复。`DOCKER_HOST` 优先。Windows 上的 Docker CLI 不能通过套接字直接连接 WSL 引擎。

### Compose {#docker-compose}

在 Linux 和 macOS 上，Podbag 可以自行构建和运行 Compose 项目。如果 `docker compose version` 运行成功，`podbag compose` 会继续使用该插件，否则使用内置命令。两者都使用 Podbag 的套接字，不会更改 Docker 上下文。`PODBAG_COMPOSE_PROVIDER=native` 强制使用内置命令，设为 `docker` 则要求使用插件，前台运行 `up` 时需要插件。每种提供程序各自管理自己的资源，因此同一项目请始终使用同一种提供程序。内置命令有 `version`、`config`、`build`、`up`、`down`、`ps`、`logs`、`exec` 和 `run`，会按需启动 Linux 服务或 macOS 虚拟机。它们会合并重复传入的 `-f` 文件和覆盖文件，展开来自 shell 和 `.env` 的变量，并支持 `env_file`、`--env-file`、profile、本地和远程构建上下文（HTTP(S) 归档和 Git URL）、项目网络和卷、健康检查、重启策略以及 `depends_on` 条件。`up -d --build` 会先重新构建。`config -q` 只验证配置，不输出机密。用 `docker cp` 复制文件。Docker 插件、主机 PID 模式和端口范围受限。部署前请检查实际 Compose 文件用到的功能。

### buildx {#buildx}

用 `docker-container` 驱动运行 BuildKit，使用 `--load` 将结果加载到本地引擎。在 Linux 上使用托管 BuildKit 时，用 `podbag system service --buildkit` 开启相应入口。支持的输出、缓存和平台取决于构建方式。

## GUI 与 TUI 的引擎 {#tui-and-gui}

GUI 和 TUI 通过 Docker API 工作，可连接 Podbag、Docker、Podman、Kiri、Docker 上下文或自定义套接字。执行变更前先核对目标。[GUI 指南](/docs/gui/) · [TUI 指南](/docs/tui/)

### Terraform 项目 {#terraform-projects}

`podbag terraform init --aws-version 5.0.0`、`podbag terraform validate` 和 `podbag terraform plan` 在当前文件夹或 `--project` 指定的文件夹中运行 Terraform。每个项目都会获得只读的 AWS 提供程序镜像，各项目复用已验证的文件。CLI、TUI（`T` 或操作菜单中的 **Terraform**）和桌面应用（**Terraform**）共用同一个本地镜像。`init` 之后，两个条形图会对比项目文件总量和镜像实际分配的磁盘空间。用 `--aws-version ''`，或在 TUI 或桌面应用中清空版本，即可使用项目常规的提供程序安装方式。

### 引擎与 Kubernetes 集群之间的迁移 {#migrate-between-engines-or-kubernetes-clusters}

引擎之间可以复制带标签镜像、本地卷和已停止的容器。检查目标是否已有同名资源。集群之间支持独立 Pod、Service、Deployment 和文件系统 PVC。OpenShift Route 需要在目标集群重新创建。完成后检查目标验证结果。

### 本地开发集群 {#local-development-cluster}

桌面软件包自带 Kind。在主机上安装 `kubectl`，macOS 上还需安装 Docker CLI。在桌面应用中打开 **Kubernetes** 并选择 **添加集群**。在 TUI 中按 `F6`。在 CLI 中运行 `podbag kube create`。选择 Kubernetes 版本和节点数。API 监听回环地址，Podbag 保留专用 kubeconfig。macOS 上默认引擎是 Podbag 虚拟机。在 **Pod 运行时** 中，默认使用 containerd。**Podbag（实验性）** 用 `podbag cri serve` 运行 Pod。它在 macOS 上需要 Podbag 虚拟机，在 Linux 上需要以 root 运行的 Podbag 引擎。每次创建都会下载约 560 MB 的系统镜像。重置或移除会删除集群数据。

### 镜像安全分析 {#image-security-analysis}

安装 Trivy，再打开 **安全 → 扫描镜像**。桌面应用将选中的镜像导出到临时文件，交给本地 Trivy。首次扫描和漏洞数据库更新需要网络。扫描结束后应用清理临时文件。

### 桌面扩展 {#desktop-extensions}

安装 UTF-8 JSON 清单。版本 1 使用 `apiVersion`、`id`、`name`、`version`、`description` 和 `content`。内容可以包含标题、文本、列表和代码。显示资源计数的 `engineSummary` 需要单独授权。

### 本地模型 {#local-models}

安装 Ollama 后在模型页面启动运行器。拉取模型并提交提示词。运行器监听回环地址。卸载模型可以释放工作内存。停止运行器会结束当前任务。

## Swarm 模式 {#swarm-mode}

`podbag swarm init` 创建管理节点，`podbag service create` 和 `podbag service scale` 以容器运行副本。Podbag 和 Docker Engine 节点可以作为管理节点或工作节点加入同一个 Swarm。工作节点停止后，其任务会在其他节点上启动。其余部分由 `podbag node`、`podbag stack`、`podbag secret` 和 `podbag config` 管理。跨主机的服务网络和 ingress 路由网格需要以 root 运行的 Linux 节点。`podbag swarm worker-add` 仍可通过 SSH 登记 Linux 工作节点。

## Kubernetes 节点运行时 {#kubernetes}

在 root Linux 上运行 `podbag cri serve`，将 kubelet 连接到 CRI Unix 套接字。CNI 插件负责 Pod 网络。支持 Pod 和容器的生命周期、`kubectl logs`、`exec`、`attach -it`、健康检查和统计。在 Linux 6.15 或更高版本上，`hostUsers: false` 的 Pod 拥有自己的用户命名空间。seccomp、AppArmor 和 SELinux 配置、`Bidirectional` 挂载、镜像卷、runc 或 crun 等 RuntimeClass 处理程序以及 CRIU 检查点也可用。部分 Pod 的检查点和 OCI 检查点镜像不受支持。

## macOS 的 Linux 虚拟机 {#macos}

Podbag 在 macOS 上仅支持 Apple 芯片。它在 arm64 Linux 虚拟机中运行容器，并拉取 `linux/arm64` 镜像。虚拟机中没有 Rosetta。在 Intel Mac 上请使用 Podbag 0.6.0。用 `podbag vm start`、`stop`、`restart` 和 `status` 管理。用 `vm set` 设置 CPU、内存、空闲时间和共享目录。用 `vm storage` 查看磁盘，并用 `grow` 或 `move` 扩容或移动。最后一个容器结束 60 秒后，虚拟机关机。Podbag Desktop 和 TUI 随后显示 **睡眠模式**，下一条容器命令会再次启动虚拟机。Docker Desktop 等只监听事件的应用不会让虚拟机保持开启。

### 同步共享文件夹 {#synchronized-shares}

将项目放在已与虚拟机共享的目录下。通过设置或 `podbag vm sync add` 添加，再将 `podbag-sync-<name>` 卷挂载到容器。两边对同一文件做出不同更改时会报告冲突。目标目录的 `.podbag-sync-recovery/` 保留被替换或删除的常规文件。

## Windows 的 WSL 2 {#windows-experimental}

这是实验功能。Podbag 在专用 WSL 2 发行版中运行 Linux 引擎。Windows 路径会转换为 WSL 路径。镜像和卷保存在发行版内。用 `.wslconfig` 统一设置 WSL 的 CPU 和内存。`podbag` 发行版在 60 秒没有 Podbag 命令后，会在完成手头工作时进入待机。下一条引擎命令会再次启动它。用 `PODBAG_VM_IDLE` 以秒为单位设置该时间（`0` 关闭睡眠）。其他 WSL 发行版继续运行。`podbag vm rm` 会删除发行版及其中的数据。

## 更新 {#update-podbag}

`podbag upgrade --check` 检查新的发布版本。`podbag upgrade` 从同一发布版本更新 CLI 和已安装的 Podbag 桌面应用发布包。它只下载需要更新的部分，并用该发布版本的 `SHA256SUMS` 校验。只安装了 CLI 时，更新后仍只有 CLI。桌面应用自带的 CLI 随其软件包一起更新。`--check --json` 还会报告桌面应用的版本。如果 CLI 更新后桌面应用更新失败，请再次运行同一命令。通过发布包安装的桌面应用可以从设置更新。macOS 上运行中的虚拟机将在下一次启动时使用新引擎。在 Arch Linux 上，用 `pacman -U` 安装新的桌面应用软件包。

## NixOS {#nixos}

在 x86-64 或 ARM64 上，将 Podbag 添加到系统 flake：

```nix
inputs.podbag.url = "github:SteelCrab/podbag";
```

在 `outputs` 的参数中加入 `podbag`。在 `nixpkgs.lib.nixosSystem` 配置的 `modules` 中添加模块和设置：

```nix
modules = [
  podbag.nixosModules.default
  {
    programs.podbag.enable = true;
    programs.podbag.desktop.enable = true; # 可选
  }
];
```

用 `sudo nixos-rebuild switch --flake .#HOSTNAME` 应用配置。该模块会安装 CLI、shell 补全、无 root 网络工具，以及可选的 Podbag 桌面应用。更新时运行 `nix flake update podbag`，然后重新构建。`nix run github:SteelCrab/podbag -- --version` 可单独运行 CLI。

## Linux 运行要求 {#requirements-on-linux}

要求 Linux 5.12 或更高版本以及 cgroup v2。root 模式的 composefs 需要 Linux 6.5 或更高版本与 EROFS。无 root 模式需检查 `uidmap` 提供的 `newuidmap`、`newgidmap` 和子 UID、GID 范围。无 root 网桥需要 `passt` 中的 `pasta`。

## AppArmor {#apparmor}

Ubuntu 24.04 和更新版本的 AppArmor 设置可能限制普通用户创建命名空间。用 `podbag check --apparmor-profile` 生成适配可执行文件路径的配置。官方安装脚本会在需要时应用配置。移动可执行文件后请核对配置路径。
