The TUI runs in a terminal and accepts keyboard and mouse input. This guide is based on Podbag 0.6.1.

## Open the TUI and choose an engine {#open}

```sh
podbag tui
```

Use a terminal of at least 80×24. Check the selected engine at the top. The top line also shows VM status and the `docker` target when available. Lists update on engine events or every two seconds if the event stream is unavailable. In a wide terminal, the resource counts and the selected object's details appear beside the list.

- Use **Actions → Settings → Engine → Connect** to select Podbag, Docker, Podman, Kiri, a Docker context, or a socket. Desktop shares the saved choice.
- Press `E` to switch between Podbag and Docker. Use `podbag tui --engine docker` to select Docker for this run only.
- Press `D` to point the `docker` command at Podbag or restore its previous context. Confirm the change when prompted. Shells with `DOCKER_HOST` set keep using that address.

![TUI image list with the selected image's actions, tags, and size](/blog/tui-images/tui-images-en.png)

## Lists and shortcuts {#keys}

| Keys | Action |
|---|---|
| `1`, `2`, `3`, `4` | Open Containers, Images, Volumes, or Networks. |
| `Tab`, `Shift+Tab`, `←`, `→` | Switch lists. |
| `Alt+←`, `Alt+→` | Revisit lists, details, logs, Kubernetes resources, and Training modules. |
| `↑` or `k`, `↓` or `j` | Select a row. |
| `PgUp`, `PgDn`, `Home` or `g`, `End` or `G` | Move by several rows or jump to the start or end. |
| `Enter` or `i` | Inspect the selected resource. |
| `/`, `Ctrl+F`, `Ctrl+K` | Search the list. Press `Esc` to clear the search. |
| `F5` | Refresh the list. |
| `a` or `F2` | Open Actions. Type to filter the menu and press `Enter` to select. |
| `R` | Open **Run container**. |
| `F6`, `F7`, `F8`, `F9` | Open Kubernetes, Migration, Tutorials, or Settings. |
| `F10`, `F11`, `F12` | Open Models, Extensions, or Builders. |
| `W`, `T` | With the local Podbag engine, open Git sandboxes or Terraform. |
| `V` | Start or stop the local Podbag VM. Stopping asks first. |
| `N` | Read the last 50 task results. |
| `b`, `[`, `]` | Toggle or resize the sidebar. |
| `m`, `?`, `q` | Toggle mouse input, open help, or quit. |

## Run and manage containers {#actions}

Press `R` to open **Run container**. In Images, the form starts with the selected image. Set the name, ports, environment variables, volumes, command, restart policy, and removal when it stops. A missing image is pulled first. The new container opens in its logs.

| Where | Keys and actions |
|---|---|
| Containers | `s` starts, `x` stops, `r` restarts, and `l` opens live logs. `e` opens a shell in this terminal, and `t` opens it in a new terminal window. |
| Containers | On supported engines, `p` pauses or resumes and `n` renames. |
| Images | `p` opens Pull image. `R` runs the selected image. `I` shows its tags, files, and layers. `S` scans it with Trivy. With Podbag, `M` imports images from Docker. |
| Volumes | Press `v` to create a named volume. |
| Resource lists | Press `d` or `Delete` to remove the selected resource. Press `c` to prune unused resources in the current list. Review the confirmation prompt. |
| Details and logs | Use the arrow and page keys to scroll. In logs, `f` toggles following the end and `w` wraps long lines. In dialogs that support copy, press `y`. Press `Esc` to return to the list. |

Available actions depend on the selected engine and installed CLIs.

## Pull or import images {#pull}

1. Press `p` from Images. Use `Tab` or `Shift+Tab` to change registries, or `F2` to find a service name or host.
2. Use `F3` to log in to a private registry. ECR, GAR, and ACR use the full host and the displayed login command. Enter the server for a custom registry.
3. Enter the image name or full reference. With Docker Hub search support, use the arrow keys to select a result and choose a tag. Press `Enter` to pull.
4. To copy from local Docker, select Podbag and press `M` in Images. Mark tags with `Space` and review with `Enter`.

## Kubernetes, migrations, sandboxes, and Training {#tools}

- Press `F6` for Kubernetes. Choose **Install local Kubernetes** or **Manage local cluster** to create, reset, or remove the local Kind cluster. Choose the Kubernetes version, the node count, and the pod runtime. The task keeps running when you leave its progress screen.
- Choose **Kubernetes resources** to browse a cluster. Install `kubectl` on the host first. Choose a context and namespace. Browse Pods, Services, Deployments, and PVCs. On OpenShift, open or inspect Routes. Filter the list or inspect JSON.
- Press `F7` for Migration. Choose the source engine or cluster, resource, and destination. Review the plan before transferring and check destination verification when it completes.
- Press `W` for **Git sandboxes** with the local Podbag engine. Select a branch of the current repository to create a sandbox with a suggested name, or use **Options** to set a name or runtime image. Select a workspace to open a shell in `/workspace`, save a Git patch, or show the **MCP server command** for a coding agent. [Git sandbox details](/docs/reference/#sandboxes-from-git-commits)
- Press `T` or choose **Actions → Terraform** with the local Podbag engine. Enter the project directory and AWS provider version, then run `init`, `validate`, or `plan`. Clear the version to use the project's normal provider installation. [Terraform details](/docs/reference/#terraform-projects)
- Press `F8` for Tutorials. Browse and search the Training modules, then open a guide or start its CLI or TUI practice. You can also install a local `.podbag` lesson.
- Use `podbag lab start <module> --tui` to start a web Training module in its TUI track. Press `:` in Training to open the practice shell. Press `o` when the step asks you to open a web page. [TUI Training](/training/tui/)
- Press `F10` for Models with a local Ollama runner, `F11` for Extensions, and `F12` for Buildx builders.

## Settings and mouse {#settings}

Press `F9`, or start with `podbag tui --settings`. Type a setting name to find it. Change the engine, language, theme, and sign-in startup. Check for updates, manage the `podbag` terminal command, start the system tray, or open a new terminal window. On macOS and Windows, you can inspect, start, stop, or restart the Podbag VM. On macOS, you can also set its CPU count, memory, idle timeout, disk, and shared folders. Apply the settings by restarting now or at the next start.

Click tabs, rows, and dashboard buttons to select them. Double-click a row for details. In a searchable menu, click a row and then **Enter**. Scroll lists or logs with the wheel. You can also click footer shortcuts and confirmation buttons. To select text in your terminal, turn TUI mouse input off with `m` or start with `podbag tui --no-mouse`.
