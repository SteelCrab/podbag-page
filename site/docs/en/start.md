This guide is based on Podbag 0.6.1. Start by running and stopping one container.

## Choose an interface {#choose}

| Interface | Where to use it | Use it to |
|---|---|---|
| [Desktop app (GUI)](/docs/gui/) | Podbag window | Manage containers with buttons and forms. |
| [Command line (CLI)](/docs/cli/) | Your system terminal | Run commands and automate repeated work. |
| [Terminal UI (TUI)](/docs/tui/) | `podbag tui` | Run and manage containers with the keyboard or mouse. |

An **image** contains files needed to run an app. A **container** is an environment created from the image. A **volume** keeps files after you remove a container. A **network** lets containers communicate.

## Install Podbag {#install}

- On **Linux**, get the package for your distribution from the [installation page](/#install): `.deb` for Debian and Ubuntu, `.rpm` for Fedora, or `.pkg.tar.zst` for Arch Linux. Install the Arch package with `sudo pacman -U <file>`. On NixOS, add the repository flake as described in [NixOS](/docs/reference/#nixos). The engine needs Linux 5.12 or later and cgroup v2. Run `podbag check` after installing to check the host.
- On **macOS**, Podbag supports Apple silicon only. Download the DMG and move the app to Applications. On an Intel Mac, use the CLI or Desktop from [Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0). If macOS blocks the first launch, open **System Settings → Privacy & Security** and choose **Open Anyway** for Podbag. A Linux virtual machine runs the containers.
- **Windows** support is experimental. Run `wsl --install` in an administrator PowerShell and restart Windows. Install the MSI for your CPU or download the release executable. If you renamed the executable to `podbag.exe`, run `.\podbag.exe --version` from its folder.

For the CLI alone on Linux or macOS, run these commands. If you installed the app, you can also add `podbag` from **Settings → Terminal command**.

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

The install script also sets up Tab completion for Bash, Zsh, and Fish. So do the Linux Desktop packages and **Settings → Terminal command** on macOS. For another shell, run `podbag completions --help`.

## Run your first container {#first-container}

In the **GUI**, open **Containers → Run container**. Use `nginx:alpine` for the image and `podbag-web` for the name. Publish host port `8080` to container port `80`. Run the container and open its details to check the ports. Visit [localhost:8080](http://localhost:8080/) in your browser. Stop and remove the container when you finish.

In the **CLI**, run these commands. The published port in this example is accessible from your computer only.

```sh
podbag run -d --name podbag-web -p 127.0.0.1:8080:80 nginx:alpine
podbag ps
curl -I http://localhost:8080/
podbag logs podbag-web
```

After checking the page and logs, stop and remove the example container.

```sh
podbag stop podbag-web
podbag rm podbag-web
```

In the **TUI**, open `podbag tui` and press `R` to open **Run container**. Enter `nginx:alpine` for the image and `podbag-web` for the name. Under **Ports**, enter host port `8080` and container port `80`. The new container opens in its logs. Press `Esc`, select `podbag-web`, and press `Enter` for details. Press `x` to stop and `d` to remove the container. Press `?` for the keys.

## Find the same resources in each interface {#engine}

Check the selected engine at the top of the GUI or TUI. `podbag ps` queries the Podbag engine. If the app is connected to Docker or another engine, it shows resources on that engine. Run `podbag engine status` to check the selected engine. Run `podbag info` to see the Podbag engine's version, container and image counts, and storage.

The `docker` command has its own target. Run `podbag system docker status` to check it. The [command-line guide](/docs/cli/#docker) explains how to switch and restore it. `podbag compose` runs Compose projects against Podbag without changing that target. Without the Docker Compose plugin, it uses Podbag's built-in Compose commands.

## Next steps {#next}

- If the host port is in use, choose another host port and open the new address.
- If the container exits right away, read its status with `podbag ps -a` and its output with `podbag logs <name>`.
- To practise from the start, open [Container basics](/blog/container-basics/). Training runs in a workspace separate from your own resources.
