本指南适用于 Podbag 0.6.1。先运行并停止一个容器。

## 选择操作方式 {#choose}

| 方式 | 在哪里操作 | 适合的任务 |
|---|---|---|
| [桌面应用 (GUI)](/docs/gui/) | Podbag 窗口 | 用按钮和表单管理容器。 |
| [命令行 (CLI)](/docs/cli/) | 系统终端 | 执行命令，用脚本重复操作。 |
| [终端界面 (TUI)](/docs/tui/) | `podbag tui` | 用键盘或鼠标运行和管理容器。 |

**镜像**包含运行应用所需的文件。**容器**是根据镜像创建的运行环境。删除容器后，**卷**继续保存文件。**网络**让容器之间可以通信。

## 安装 Podbag {#install}

- **Linux** 用户可以从[安装页面](/#install)下载与发行版匹配的软件包：Debian 和 Ubuntu 使用 `.deb`，Fedora 使用 `.rpm`，Arch Linux 使用 `.pkg.tar.zst`。用 `sudo pacman -U <文件>` 安装 Arch 软件包。在 NixOS 上，按 [NixOS](/docs/reference/#nixos) 中的说明添加仓库的 flake。引擎需要 Linux 5.12 或更高版本和 cgroup v2。安装后运行 `podbag check` 检查运行条件。
- **macOS** 上的 Podbag 仅支持 Apple 芯片。下载 DMG，将应用移到「应用程序」文件夹。在 Intel Mac 上，请使用 [Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) 的 CLI 或桌面应用。如果首次启动被阻止，请在「系统设置 → 隐私与安全性」中为 Podbag 选择「仍要打开」。容器在 Linux 虚拟机中运行。
- **Windows** 支持处于实验阶段。以管理员身份打开 PowerShell，运行 `wsl --install` 后重启。选择与 CPU 对应的 MSI 或可执行文件。如果将文件改名为 `podbag.exe`，在文件所在目录运行 `.\podbag.exe --version`。

在 Linux 或 macOS 上只安装 CLI 时，运行以下命令。安装桌面应用后，也可以在 **设置 → 终端命令** 中添加 `podbag`。

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

安装脚本还会为 Bash、Zsh 和 Fish 设置 Tab 补全。Linux 桌面软件包和 macOS 上的 **设置 → 终端命令** 也会设置。其他 shell 请运行 `podbag completions --help`。

## 运行第一个容器 {#first-container}

在 **GUI** 中打开 **容器 → 运行容器**。镜像填写 `nginx:alpine`，名称填写 `podbag-web`。将主机端口 `8080` 映射到容器端口 `80`。运行后打开详情确认端口，然后在浏览器访问 [localhost:8080](http://localhost:8080/)。完成后停止并删除该容器。

在 **CLI** 中运行以下命令。此示例的端口只允许从本机访问。

```sh
podbag run -d --name podbag-web -p 127.0.0.1:8080:80 nginx:alpine
podbag ps
curl -I http://localhost:8080/
podbag logs podbag-web
```

检查页面和日志后，停止并删除示例容器。

```sh
podbag stop podbag-web
podbag rm podbag-web
```

使用 **TUI** 时，运行 `podbag tui`，按 `R` 打开 **运行容器**。镜像填写 `nginx:alpine`，名称填写 `podbag-web`。在 **端口** 中填写主机端口 `8080` 和容器端口 `80`。新容器会打开日志。按 `Esc`，选中 `podbag-web`，按 `Enter` 查看详情。按 `x` 停止，按 `d` 删除。按 `?` 查看快捷键。

## 在不同界面查看相同资源 {#engine}

在 GUI 或 TUI 顶部确认选中的引擎。`podbag ps` 查询 Podbag 引擎。应用连接 Docker 等其他引擎时，会显示那个引擎的资源。用 `podbag engine status` 查看应用选中的引擎。用 `podbag info` 查看 Podbag 引擎的版本、容器和镜像数量以及存储。

`docker` 命令有独立的连接目标。用 `podbag system docker status` 查看。切换与恢复方法见 [CLI 指南](/docs/cli/#docker)。`podbag compose` 在 Podbag 上运行 Compose 项目，不会更改这个目标。没有 Docker Compose 插件时，它使用 Podbag 内置的 Compose 命令。

## 接下来 {#next}

- 如果主机端口已被占用，换一个端口并打开新地址。
- 如果容器立刻退出，用 `podbag ps -a` 查看状态，再用 `podbag logs <名称>` 查看输出。
- 通过[容器基础](/blog/container-basics/)练习。实训使用独立的工作环境。
