The TUI runs in a terminal and accepts keyboard and mouse input. This guide is based on Podbag 0.4.0.

## Open the TUI and choose an engine {#open}

```sh
podbag tui
```

Use a terminal of at least 80×24. Check the selected engine at the top. The top line also shows VM status and the `docker` target when available. Lists update on engine events or every two seconds if the event stream is unavailable.

- Use **Actions → Settings → Engine → Connect** to select Podbag, Docker, Podman, Kiri, a Docker context, or a socket. Desktop shares the saved choice.
- Press `E` to switch between Podbag and Docker. Use `podbag tui --engine docker` to select Docker for this run only.
- Press `D` to point the `docker` command at Podbag or restore its previous context. Confirm the change when prompted. Shells with `DOCKER_HOST` set keep using that address.

![TUI volume list with keyboard shortcuts below the resources](/blog/tui-volumes-networks/tui-volumes-en.png)

## Lists and shortcuts {#keys}

| Keys | Action |
|---|---|
| `1`, `2`, `3`, `4` | Open Containers, Images, Volumes, or Networks. |
| `Tab`, `Shift+Tab`, `←`, `→` | Switch lists. |
| `Alt+←`, `Alt+→` | Move through list history. |
| `↑` or `k`, `↓` or `j` | Select a row. |
| `PgUp`, `PgDn`, `Home` or `g`, `End` or `G` | Move by several rows or jump to the start or end. |
| `Enter` or `i` | Inspect the selected resource. |
| `/`, `Ctrl+F`, `Ctrl+K` | Search the list. Press `Esc` to clear the search. |
| `F5` | Refresh the list. |
| `a` or `F2` | Open Actions. Type to filter the menu and press `Enter` to select. |
| `F6`, `F7`, `F8`, `F9` | Open Kubernetes, Migration, Tutorials, or Settings. |
| `b`, `[`, `]` | Toggle or resize the sidebar. |
| `m`, `?`, `q` | Toggle mouse input, open help, or quit. |

## Manage containers and resources {#actions}

| Where | Keys and actions |
|---|---|
| Containers | `s` starts, `x` stops, `r` restarts, `l` opens live logs, and `e` opens a shell. |
| Containers | On supported engines, `p` pauses or resumes and `n` renames. |
| Images | Press `p` to open Pull image. |
| Volumes | Press `v` to create a named volume. |
| Resource lists | Press `d` or `Delete` to remove the selected resource. Press `c` to prune unused resources in the current list. Review the confirmation prompt. |
| Details and logs | Use the arrow and page keys to scroll. Use `f` in logs to toggle following the end. In dialogs that support copy, press `y`. Press `Esc` to return to the list. |

To create a container while working in the TUI, use `podbag run` from a separate terminal or **Run container** in Desktop. Available actions depend on the selected engine and installed CLIs.

## Pull or import images {#pull}

1. Press `p` from Images. Use `Tab` or `Shift+Tab` to change registries, or `F2` to find a service name or host.
2. Use `F3` to log in to a private registry. ECR, GAR, and ACR use the full host and the displayed login command. Enter the server for a custom registry.
3. Enter the image name or full reference. With Docker Hub search support, use the arrow keys to select a result and choose a tag. Press `Enter` to pull.
4. To copy from local Docker, select Podbag and open **Actions → Import from Docker**. Mark tags with `Space` and review with `Enter`.

## Kubernetes, migrations, and Training {#tools}

- Press `F6` for Kubernetes. Install `kubectl` on the host first. Choose a context and namespace. Browse Pods, Services, Deployments, and PVCs. Routes also appear on OpenShift. Filter the list or inspect JSON.
- Press `F7` for Migration. Choose the source engine or cluster, resource, and destination. Review the plan before transferring and check destination verification when it completes.
- Press `F8` for Tutorials. Install a local `.podbag` lesson. Create a practice volume, edit JSON, save with `Ctrl+S`, and check the HTTP response. You can also remove the lesson there.
- Use `podbag lab start <module> --tui` to start a web Training module in its TUI track. Press `:` in Training to open the practice shell. Press `o` when the step asks you to open a web page. [TUI Training](/training/tui/)

## Settings and mouse {#settings}

Press `F9` to change the engine, language, theme, and sign-in startup. Check for updates or open a host shell or the project page. On macOS and Windows, you can inspect, start, stop, or restart the Podbag VM. On macOS, you can also set its CPU count, memory, and idle timeout. Apply the settings by restarting now or at the next start.

Click tabs and rows to select them. Double-click a row for details. Scroll lists or logs with the wheel. You can also click footer shortcuts and confirmation buttons. To select text in your terminal, turn TUI mouse input off with `m` or start with `podbag tui --no-mouse`.
