Use Podbag Desktop to manage containers, images, volumes, networks, Git sandboxes, Terraform projects, and Kubernetes. This guide is based on Podbag 0.6.1.

![Podbag Desktop showing the container list, engine, and sidebar](/home/desktop-en-light.png)

## Window and engine {#workspace}

- Open a page from the sidebar. Each resource list has search and refresh. The Back and Forward buttons move through visited pages. Use `Command+K` on macOS or `Ctrl+K` on Linux and Windows to focus search.
- Drag the sidebar edge to resize it. Double-click the edge to reset its width. Use the toolbar button to collapse or expand it. The keyboard shortcut is `Control+Command+S` on macOS or `Ctrl+B` on Linux and Windows.
- In **Settings → Engine**, choose Podbag, Docker, Podman, Kiri, a Docker context, or a socket. The TUI reads the same choice. The available actions depend on the selected engine.
- Use the tray or macOS menu bar item to open the window, see the engine status, and check the running container count. On macOS it can also start or stop the VM. Closing the window stops polling. **Quit** ends the app.
- On macOS, the VM powers off when it is idle. The sidebar, the tray, and the status bar then show **Sleep mode**. The next container command starts the VM again. You can also select **Start VM**.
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
- **Images** shows each image once. Its repository names and tags are in separate columns. Search matches names, tags, image IDs, and digests.
- Open an image to inspect it, run a container, or remove it. Podbag also shows compressed size and status. Configure automatic compression in **Settings → Engine**.
- With Podbag, open an image and select **Files**. Select a file to see its size, the images that share it, and the layer that added it. Select **Layers** to see which files each layer added or modified.
- Under **Security**, select **Scan image** to view packages and vulnerabilities with local Trivy. Install Trivy first. The first scan and database updates need network access. [Image scanning details](/docs/reference/#image-security-analysis)

## Volumes and networks {#storage}

- Open **Volumes → Create volume** and enter a name. Open a volume to inspect it or remove it. Check which containers use a volume before removing it.
- Under **Networks**, inspect names, drivers, and attachments. You can remove unused networks.
- For the Podbag engine, open **Settings → Network settings** to change the default bridge and embedded DNS. [Network settings details](/docs/reference/#desktop-network-settings)

## Git sandboxes and Terraform {#projects}

Select the local Podbag engine to use these pages.

1. Open **Git sandboxes** and choose **New sandbox**. Select a local repository with **Browse…** and choose a branch, or enter a commit or other Git ref. Use **Options** to set a workspace name or runtime image. Then select **Create sandbox**. In a repository with no commits, select **Create first commit and sandbox**.
2. Select a workspace to open its shell in `/workspace`, rename it, or **Save Git patch** to export your edits. Workspaces from the same commit store identical files once. Each workspace keeps its own changes. **Quick guide** shows the steps again.
3. To connect a coding agent, select a workspace and choose **Copy MCP settings**. To let the agent create workspaces in a repository, choose **Copy repository MCP settings** under **New sandbox**. Paste the entry into the agent's MCP server settings and reload them. [Git sandbox details](/docs/reference/#sandboxes-from-git-commits)

Open **Terraform** to run `init`, `validate`, or `plan` in a project. Enter the absolute path of the project folder and an AWS provider version. Projects with the same version share a read-only local provider mirror. After `init`, a card compares the project file total with the mirror's disk usage. Leave the version blank to use the project's normal provider installation. [Terraform details](/docs/reference/#terraform-projects)

## Kubernetes and migration {#kubernetes}

1. Install `kubectl` on the host. Open **Kubernetes** to see **Clusters**: the local cluster and the contexts in your kubeconfig. **State** shows **Connected** or **Not reachable**.
2. Select a cluster and a namespace. Browse Pods, Services, Deployments, or PVCs. Open any listed object to inspect its JSON. Routes appear for OpenShift. Select **Kubernetes** in the sidebar to return to the cluster list.
3. Select **Add cluster** to open **Install local Kubernetes**. Desktop packages include Kind. On macOS, also install the Docker CLI. Choose the engine, Kubernetes version, and node count, then select **Create cluster**. You can close the dialog while the cluster is created. [Requirements by platform](/docs/reference/#local-development-cluster)
4. With a local cluster, the button reads **Manage local cluster**. Resetting or removing a cluster deletes its workloads and data.

Under **Pod runtime**, containerd is the default. **Podbag (experimental)** lets Podbag run the pods with `podbag cri serve`. It needs the Podbag VM on macOS or a rootful Podbag engine on Linux. Each creation downloads the system images (about 560 MB).

Open **Migrate** and select Engine or Kubernetes. Choose the source, resource, and destination. After copying, check the destination verification. Between engines you can copy images, volumes, and stopped containers. Between clusters you can copy standalone Pods, Services, Deployments, and filesystem PVCs. Check for a destination name collision first. [Migration limits](/docs/reference/#migrate-between-engines-or-kubernetes-clusters)

## Training, models, and extensions {#tools}

- Open **Training**, select an exercise, and start. Its containers and volumes are in a separate workspace. Follow the current step and check its result. [Desktop Training](/training/gui/)
- Search **Training** by a module's title, a step's name, or a command such as `podbag logs`. While a session runs, the sidebar shows **In progress** beside **Training**. **Practice containers** and **Practice volumes** are under it.
- To use **Models**, install Ollama. Start the runner, enter a model name, and pull it. Run a prompt in the text generation form. Unload a model to free working memory. Stopping the runner ends active work. [Local models details](/docs/reference/#local-models)
- Under **Extensions**, install a Podbag JSON manifest. Enable, disable, or remove the installed extension. An extension that displays engine resource counts needs a separate grant. [Manifest example](/docs/reference/#desktop-extensions)

## Settings, updates, and Docker CLI {#settings}

| Setting | What you can do |
|---|---|
| Appearance and language | Use a light, dark, or system theme. Choose the display language. |
| Startup and notifications | Start at sign-in. Show or hide routine notifications. Errors always appear. |
| Engine configuration | Read and edit the local Podbag `config.toml`. **Validate** checks without saving. **Apply** validates and saves. |
| Registry proxy | Configure endpoints that forward registry requests. [Proxy details](/docs/reference/#registry-proxies) |
| Linux VM | On macOS, start, stop, or restart the VM. Manage CPUs, memory, idle time, shares, and disk storage. After an idle power-off, the state is **Sleep mode**. Desktop asks before stopping or restarting a VM that may have running containers. On Windows, inspect, start, or stop WSL. [VM details](/docs/reference/#macos) |
| Synchronized shares (macOS) | Sync host folders with folders inside the VM. Add a share or start a sync immediately. [Synchronized shares details](/docs/reference/#synchronized-shares) |
| About | View app and platform information. |
| Updates | Check app and CLI versions. When a newer version is available, the status bar shows an update button. An app installed from a release package can update from Settings. On Arch Linux, install the new package with `pacman -U`. |
| Terminal command | Make the bundled `podbag` available in the terminal. See the path of a separate CLI if installed. |
| Docker command | Use the status bar, banner, or Settings to point `docker` at Podbag or restore the previous context. Shells with `DOCKER_HOST` set keep using that address. |

Search Settings by name or a related term. When an action fails, read the error and check that the selected engine is running.
