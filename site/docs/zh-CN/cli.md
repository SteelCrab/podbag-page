按任务介绍 Podbag 0.4.0 的公开命令。请在表中的命令前加上 `podbag`。将 `<名称>` 等占位符换成实际值。完整参数和选项请查阅已安装版本的帮助。

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## 运行和管理容器 {#containers}

| 命令 | 操作 |
|---|---|
| `run`, `create` | 运行新容器，或先创建容器再单独启动。 |
| `start`, `stop`, `restart` | 启动、停止或重启容器。`start -a` 连接其输出。`stop -t` 和 `restart -t` 指定等待时间。 |
| `ps`, `inspect`, `logs` | 查看列表、配置 JSON 或输出。`ps -a` 包含已停止容器，`ps -q` 只输出 ID，`logs -f` 持续显示新行。 |
| `exec` | 在运行中的容器执行命令。`-it` 打开交互式 shell。`-u`、`-w`、`-e` 指定用户、工作目录和环境变量。 |
| `stats`, `top` | 查看 CPU、内存、网络和磁盘用量或列出进程。`stats --no-stream` 只输出一次。 |
| `pause`, `unpause`, `rename` | 暂停或恢复进程，或更改容器名称。 |
| `update` | 更改 CPU、内存、交换空间、进程限制、块 I/O 权重或重启策略。 |
| `kill`, `rm` | 用 `kill -s <signal>` 发送信号，或用 `rm` 删除容器。`rm -v` 还会删除所挂载的匿名卷。 |

将 `run` 和 `create` 的选项写在镜像名称前。

| 任务 | 选项 |
|---|---|
| 名称和启动方式 | `--name`、`-d`、`-i`、`-t`、`--rm`、`--rootfs`。 |
| 命令环境 | `--entrypoint`、`-e`、`-w`、`-u`、`--hostname`。 |
| 文件 | 用 `-v` 挂载卷或主机目录，用 `--tmpfs` 创建内存文件系统，用 `--read-only` 将根文件系统设为只读。 |
| 资源和权限 | `-m`、`--cpus`、`--pids-limit`、`--cap-add`、`--cap-drop`、`--security-opt`、`--privileged`、`--device`、`--gpus`。设备和 GPU 需要满足 Linux root 权限和驱动条件。 |
| 网络 | `-p`、`--network`、`--network-alias`、`--ip`、`--ip6`、`--add-host`、`--dns`、`--dns-search`、`--dns-option`。 |
| 重启与健康检查 | `--restart`、`--health-cmd`、`--health-interval`、`--health-timeout`、`--health-retries`、`--health-start-period`、`--health-start-interval`、`--no-healthcheck`。 |
| 日志 | 用 `--log-driver` 选择 `json-file`、`syslog` 或 `journald`。用 `--log-opt` 设置驱动选项和标签。 |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[重启与健康检查](/docs/reference/#how-containers-run) · [资源限制和安全](/docs/reference/#limits-and-security)

## 镜像、仓库和构建 {#images}

| 命令 | 操作 |
|---|---|
| `search`, `pull`, `images`, `rmi` | 搜索和下载镜像，列出或删除本地镜像。 |
| `login`, `logout`, `tag`, `push` | 登录或退出镜像仓库，添加名称和标签，或上传镜像。按提示输入密码，或使用 `--password-stdin`。 |
| `save`, `load` | 保存和恢复镜像及其层。用 `save -o` 或 `load -i` 指定文件。 |
| `image import`, `image history` | 导入根文件系统的 tar 包或查看镜像历史。用 `history --no-trunc` 查看完整 ID 和命令。 |
| `build` | 从 Dockerfile 构建镜像。支持 `-t`、`-f`、`--build-arg`、`--target`、`--no-cache`、`--pull`、`--label`、`--network` 和 `--quiet` 等选项。 |
| `commit`, `diff`, `export` | 将容器更改生成镜像，列出已更改文件，或保存文件系统。用 `export -o` 保存 tar 包。挂载的卷在归档之外。 |

在有 Dockerfile 的目录执行。需要本地或 OCI 输出、多平台、构建机密、转发 SSH 或外部缓存时，请查阅 Linux 上 `build --buildkit` 的选项。

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[构建和 BuildKit](/docs/reference/#builds) · [镜像仓库](/docs/reference/#registries)

## 卷和网络 {#storage}

- 用 `volume create`、`volume ls`、`volume inspect` 和 `volume rm` 创建、列出、检查或删除卷。用 `create --driver` 和 `--opt` 指定 NFS 或已配置的卷驱动。
- 用 `network create`、`network ls`、`network inspect` 和 `network rm` 管理网桥。按需设定 `--subnet`、`--ipv6`、`--subnet6` 和 `--label`。
- 用 `network connect` 和 `network disconnect` 将容器接入或移出辅助网桥。可以指定别名或固定 IP。启动时可以重复传入 `run --network` 接入多个网络。
- `-v podbag-data:/data` 挂载命名卷，`-v ./src:/work:ro` 以只读方式挂载主机目录。`-p 127.0.0.1:8080:80/tcp` 仅向本机开放 TCP 端口。UDP 使用 `/udp`。

[卷驱动](/docs/reference/#volumes) · [网络与 DNS](/docs/reference/#networks)

## Docker CLI、Compose 和 buildx {#docker}

`system service` 通过 Unix 套接字提供 Docker Engine API。用 `--socket` 和 `--timeout` 设置路径与空闲超时。用 `--print-units` 生成套接字激活所用的 systemd 单元。Linux 上可用 `--buildkit` 启用 BuildKit。`system dial-stdio` 将标准输入和输出连接到套接字。

```sh
podbag system docker status
podbag system docker use
docker ps
# 在包含 compose.yaml 的项目中运行 Compose 命令。
docker compose up -d
docker compose down
podbag system docker restore
```

`system docker use` 将 `docker` 上下文切换到 Podbag。`restore` 恢复原上下文。设置了 `DOCKER_HOST` 时优先使用该地址。用 `docker --host <socket>` 临时指定一次连接目标。

用 `docker cp` 复制文件。归档、Compose、Docker CLI 构建和 buildx 的 API 支持与驱动要求请参阅技术参考。[Docker 兼容性](/docs/reference/#docker-api) · [buildx 设置](/docs/reference/#buildx)

## 切换引擎和迁移 {#engines}

| 命令 | 操作 |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | 列出可选引擎和本地端点。查看或更改 GUI 与 TUI 共用的引擎。 |
| `engine list`, `engine inspect`, `engine events` | 以 JSON 读取资源列表、详情和事件。可用 `--target docker` 等选项为单条命令指定引擎。 |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | 启动、停止、重启、暂停或恢复容器。可重命名或移除资源。批量清理时需要 `--force`。 |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | 创建卷，在容器中运行命令，或查看日志、用量和进程。 |
| `engine pull`, `engine search` | 通过所选引擎拉取或搜索镜像。用 `pull --registry` 按仓库预设补全短名称。 |
| `import list`, `import images` | 列出源引擎的带标签镜像，或复制选定标签。 |
| `migrate` | 用 `--from` 和 `--to` 指定源引擎和目标引擎，复制镜像、卷或已停止的容器。 |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## Kubernetes、Swarm、实训与设置 {#tools}

| 命令 | 操作 |
|---|---|
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | 通过 `kubectl` 查询上下文和资源。复制独立的 Pod、Service、Deployment 和文件系统 PVC。支持的查询可用 `--context`、`--namespace` 或 `-A` 设置范围。 |
| `cri serve` | 在 Linux 上以 root 身份提供 kubelet 使用的 CRI Unix 套接字。可以设置套接字、CNI 配置和程序路径或 cgroup 驱动。 |
| `swarm worker-add` | 使用可信 SSH 密钥和主机密钥登记 Linux 工作节点。用连接到 Podbag API 的 Docker CLI 管理 Swarm 服务。 |
| `lab list`, `lab install`, `lab start`, `lab remove` | 同步实训列表、安装本地模块、开始独立练习或删除模块及进度。支持的模块可用 `start --tui` 打开 TUI 路线。 |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | 安装、查看、运行、自动化或移除卷和 HTTP 教程。`run --input` 读取 JSON 文件或标准输入。`session` 每行读取一条 JSON 操作。 |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | 读取仪表板设置，或更改语言、主题和 TUI 侧边栏。 |
| `settings startup status`, `settings startup enable`, `settings startup disable` | 查看或配置登录时是否启动桌面应用。 |
| `settings registry list`, `settings registry show`, `settings registry host` | 列出镜像仓库预设及账号，或设置可配置预设的主机。 |
| `tui` | 打开终端仪表板。可用 `--engine` 或 `--no-mouse`。 |

[Kubernetes](/docs/reference/#kubernetes) · [Swarm](/docs/reference/#swarm-mode) · [TUI 快捷键](/docs/tui/#keys)

## 诊断、存储、更新和虚拟机 {#system}

| 命令 | 操作 |
|---|---|
| `check`, `check-image` | 检查主机要求，或检查镜像中程序的 CPU 和 C 库兼容性。Linux 上用 `check --apparmor-profile` 输出配置。 |
| `system df`, `system prune`, `system verify` | 查看磁盘用量、删除未用镜像或校验文件哈希。`verify --fix` 删除引用损坏文件的未用镜像，随后重新拉取或加载。 |
| `system compression`, `system compress`, `system decompress` | 查看或修改自动压缩模式、压缩未用镜像或提前解压。用 `compression --after` 设置空闲时长。 |
| `system config show`, `system config check`, `system config apply` | 以 JSON 读取 `config.toml`，验证标准输入中的配置，或保存通过验证的编辑。 |
| `system registry-proxy`, `system network-settings` | 查看或更改镜像仓库代理、默认网桥及内置 DNS。 |
| `upgrade` | 从发行版本更新 CLI。用 `--check` 检查更新，用 `--version` 选择版本。 |
| `vm start`, `vm stop`, `vm restart`, `vm status` | 管理 macOS 和 Windows 的 Linux 环境。`status --json` 以机器可读格式输出。 |
| `vm logs`, `vm resources`, `vm set` (macOS) | 查看控制台日志，检查或配置 CPU、内存、空闲关闭和共享路径。 |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | 列出、新增、立即同步或移除同步共享。 |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | 检查、扩展或迁移虚拟机磁盘。 |
| `vm rm` (Windows) | 删除 Podbag WSL 发行版及其中的数据。 |

[镜像存储和压缩](/docs/reference/#images) · [macOS 虚拟机](/docs/reference/#macos) · [Windows WSL](/docs/reference/#windows-experimental) · [更新](/docs/reference/#update-podbag)
