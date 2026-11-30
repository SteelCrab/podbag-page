Use Podbag Desktop to manage containers, images, volumes, networks, and Kubernetes. This guide is based on Podbag 0.4.0.

![Podbag Desktop showing the container list, engine, and sidebar](/home/desktop-en-light.png)

## Window and engine {#workspace}

- Open a page from the sidebar. Each resource list has search and refresh. The Back and Forward buttons move through visited pages. Use `Command+K` on macOS or `Ctrl+K` on Linux and Windows to focus search.
- Drag the sidebar edge to resize it. Double-click the edge to reset its width. Use the toolbar button to collapse or expand it. The keyboard shortcut is `Control+Command+S` on macOS or `Ctrl+B` on Linux and Windows.
- In **Settings → Engine**, choose Podbag, Docker, Podman, Kiri, a Docker context, or a socket. The TUI reads the same choice. The available actions depend on the selected engine.
- Use the tray or macOS menu bar item to open the window, see the engine status, and check the running container count. Closing the window stops polling. **Quit** ends the app.
- The status bar shows engine version, updates, and the terminal command. Open Settings with `Command+,` on macOS or `Ctrl+,` on Linux and Windows.

## Run and manage containers {#containers}

1. Open **Containers → Run container**. You can also choose **Run** on an image under **Images**.
2. Enter an image reference such as `nginx:alpine`. Optionally enter a name and TCP or UDP ports. Leave the host port empty to let the engine choose it.
3. Under **More options**, set environment variables, a command, a restart policy, or removal on exit. Mount a named volume or absolute host path at a container path. Select read-only if needed.
4. Start the container. Desktop pulls a missing image and opens the container details and logs.

Use the list actions to start, stop, restart, or remove a container. Use pause, resume, rename, stats, and top when the engine offers these actions. Open details for live logs, configuration, published ports, and a shell. Open a web address from the ports view. A shell runs `sh` inside the container. Check the selected engine and resources before removing unused objects in bulk.

## Images and registries {#images}

- Open **Images → Pull image**, or press `Command+Shift+P` on macOS or `Ctrl+Shift+P` on Linux and Windows.
- Search Docker Hub and select a tag if your engine supports search. For another registry, enter a full reference such as `ghcr.io/owner/app:1` or select a registry preset.
- Use **Log in** to enter a user and password or token. For ECR, Google Artifact Registry, and ACR, use the displayed cloud login command. For a private registry, enter the server and optional port.
- With Podbag selected, **Import from Docker** copies selected tagged images from the local Docker engine.
- Open an image to inspect it, run a container, or remove it. Podbag also shows compressed size and status. Configure automatic compression in **Settings → Engine**.
- Under **Security**, select **Scan image** to view packages and vulnerabilities with local Trivy. Install Trivy first. The first scan and database updates need network access. [Image scanning details](/docs/reference/#image-security-analysis)

## Volumes and networks {#storage}

- Open **Volumes → Create volume** and enter a name. Open a volume to inspect it or remove it. Check which containers use a volume before removing it.
- Under **Networks**, inspect names, drivers, and attachments. You can remove unused networks.
- For the Podbag engine, open **Settings → Network settings** to change the default bridge and embedded DNS. [Network settings details](/docs/reference/#desktop-network-settings)

## Kubernetes and migration {#kubernetes}

1. Install `kubectl` on the host. In **Kubernetes**, choose a cluster context and namespace.
2. Browse Pods, Services, Deployments, or PVCs. Open any listed object to inspect its JSON. Routes appear for OpenShift.
3. Open **Local cluster** to create a development cluster. Install `kind`, `kubectl`, and the Docker CLI. Resetting or removing a cluster deletes its workloads and data. [Requirements by platform](/docs/reference/#local-development-cluster)

Open **Migrate** and select Engine or Kubernetes. Choose the source, resource, and destination. After copying, check the destination verification. Between engines you can copy images, volumes, and stopped containers. Between clusters you can copy standalone Pods, Services, Deployments, and filesystem PVCs. Check for a destination name collision first. [Migration limits](/docs/reference/#migrate-between-engines-or-kubernetes-clusters)

## Training, models, and extensions {#tools}

- Open **Training**, select an exercise, and start. Its containers and volumes are in a separate workspace. Follow the current step and check its result. [Desktop Training](/training/gui/)
- To use **Models**, install Ollama. Start the runner, enter a model name, and pull it. Run a prompt in the text generation form. Unload a model to free working memory. Stopping the runner ends active work. [Local models details](/docs/reference/#local-models)
- Under **Extensions**, install a Podbag JSON manifest. Enable, disable, or remove the installed extension. An extension that displays engine resource counts needs a separate grant. [Manifest example](/docs/reference/#desktop-extensions)

## Settings, updates, and Docker CLI {#settings}

| Setting | What you can do |
|---|---|
| Appearance and language | Use a light, dark, or system theme. Choose the display language. |
| Startup and notifications | Start at sign-in. Show or hide routine notifications. Errors always appear. |
| Engine configuration | Read and edit the local Podbag `config.toml`. **Validate** checks without saving. **Apply** validates and saves. |
| Registry proxy | Configure endpoints that forward registry requests. [Proxy details](/docs/reference/#registry-proxies) |
| Linux VM | On macOS, start, stop, or restart the VM. Manage CPUs, memory, idle time, shares, and disk storage. On Windows, inspect, start, or stop WSL. [VM details](/docs/reference/#macos) |
| Synchronized shares (macOS) | Sync host folders with folders inside the VM. Add a share or start a sync immediately. [Synchronized shares details](/docs/reference/#synchronized-shares) |
| About | View app and platform information. |
| Updates | Check app and CLI versions. An app installed from a release package can update from Settings. |
| Terminal command | Make the bundled `podbag` available in the terminal. See the path of a separate CLI if installed. |
| Docker command | Use the status bar, banner, or Settings to point `docker` at Podbag or restore the previous context. Shells with `DOCKER_HOST` set keep using that address. |

Search Settings by name or a related term. When an action fails, read the error and check that the selected engine is running.
