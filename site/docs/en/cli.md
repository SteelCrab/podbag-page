This guide describes the public commands in Podbag 0.5.0. Prefix the commands in the tables with `podbag`. Replace placeholders such as `<name>` with your own values. For all arguments and options, use the help in your installed version.

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## Run and manage containers {#containers}

| Command | Action |
|---|---|
| `run`, `create` | Run a new container or create it without starting it. |
| `start`, `stop`, `restart` | Start, stop, or restart a container. `start -a` attaches to its output. `stop -t` and `restart -t` set the wait time. |
| `ps`, `inspect`, `logs` | Read the list, configuration JSON, or output. `ps -a` includes stopped containers. `ps -q` prints IDs only. `logs -f` follows new lines. |
| `exec` | Run a command in a running container. Use `-it` for an interactive shell. Use `-u`, `-w`, and `-e` to set the user, working directory, and environment. |
| `stats`, `top` | Read CPU, memory, network, and disk usage or list processes. `stats --no-stream` prints one snapshot. |
| `pause`, `unpause`, `rename` | Freeze or resume processes, or give a container a new name. |
| `update` | Change CPU, memory, swap, process limits, block I/O weight, or restart policy. |
| `kill`, `rm` | Send a signal with `kill -s <signal>` or remove a container with `rm`. `rm -v` also removes attached anonymous volumes. |

Put `run` and `create` options before the image name.

| Task | Options |
|---|---|
| Name and launch mode | `--name`, `-d`, `-i`, `-t`, `--rm`, `--rootfs`. |
| Command environment | `--entrypoint`, `-e`, `-w`, `-u`, `--hostname`. |
| Files | Mount volumes or host paths with `-v`. Use `--tmpfs` for an in-memory filesystem or `--read-only` for a read-only root filesystem. |
| Resources and permissions | `-m`, `--cpus`, `--pids-limit`, `--cap-add`, `--cap-drop`, `--security-opt`, `--privileged`, `--device`, `--device-cgroup-rule`, `--gpus`. Check Linux root and driver requirements for devices and GPUs. |
| Networking | `-p`, `--network`, `--network-alias`, `--ip`, `--ip6`, `--add-host`, `--dns`, `--dns-search`, `--dns-option`. |
| Restarts and health checks | `--restart`, `--health-cmd`, `--health-interval`, `--health-timeout`, `--health-retries`, `--health-start-period`, `--health-start-interval`, `--no-healthcheck`. |
| Logging | Use `--log-driver` for `json-file`, `syslog`, or `journald`. Use `--log-opt` to set driver options and tags. |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[Restarts and health checks](/docs/reference/#how-containers-run) · [Resource limits and security](/docs/reference/#limits-and-security)

## Images, registries, and builds {#images}

| Command | Action |
|---|---|
| `search`, `pull`, `images`, `rmi` | Find and download images. List or remove local images. |
| `login`, `logout`, `tag`, `push` | Sign in or out of a registry, add a name and tag, or upload. Enter a password when prompted or use `--password-stdin`. |
| `save`, `load` | Save and restore images and layers. Use `save -o` or `load -i` to specify a file. |
| `image import`, `image history` | Import a root filesystem tar or view an image's history. Use `history --no-trunc` for full IDs and commands. |
| `build` | Build an image from a Dockerfile. Options include `-t`, `-f`, `--build-arg`, `--target`, `--no-cache`, `--pull`, `--label`, `--network`, and `--quiet`. |
| `commit`, `diff`, `export` | Turn container changes into an image, list changed files, or save the filesystem. Use `export -o` to save a tar of the container's files. Mounted volumes are outside that archive. |

Run these commands from a directory with a Dockerfile. For local or OCI output, multiple platforms, build secrets, SSH forwarding, or external caches, see the flags for `build --buildkit` on Linux.

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[Builds and BuildKit](/docs/reference/#builds) · [Registries](/docs/reference/#registries)

## Volumes and networks {#storage}

- Use `volume create`, `volume ls`, `volume inspect`, and `volume rm` to create, list, inspect, or remove volumes. Use `create --driver` and `--opt` for NFS or a configured volume driver.
- Use `network create`, `network ls`, `network inspect`, and `network rm` to manage bridge networks. Set `--subnet`, `--ipv6`, `--subnet6`, and `--label` as needed.
- Use `network connect` and `network disconnect` to attach or detach a container from a secondary bridge. Give `connect` an alias or fixed IP where needed. Repeat `run --network` to attach several networks at creation.
- Use `-v podbag-data:/data` for a named volume or `-v ./src:/work:ro` for a read-only host directory. Use `-p 127.0.0.1:8080:80/tcp` to publish a TCP port to your computer only. Use `/udp` for UDP.

[Volume drivers](/docs/reference/#volumes) · [Networks and DNS](/docs/reference/#networks)

## Docker CLI, Compose, and buildx {#docker}

On Linux and macOS, `compose` runs Docker Compose against the Podbag socket. It does not change the `docker` context. Install the Docker CLI and its Compose plugin first. On Linux, run `podbag system service --timeout 0` in another terminal or enable its systemd socket. On macOS, the Podbag VM provides the socket.

```sh
# Run Compose commands from a project with compose.yaml.
podbag compose up -d
podbag compose ps
podbag compose down
```

`system service` serves the Docker Engine API on a Unix socket. Set the path with `--socket` and the idle time with `--timeout`. Use `--print-units` to generate systemd units for socket activation. On Linux, `--buildkit` enables the BuildKit build path. `system dial-stdio` connects standard input and output to the socket.

```sh
podbag system docker status
podbag system docker use
docker ps
podbag system docker restore
```

`system docker use` switches the `docker` context to Podbag. Use `restore` to return to the previous context. Shells with `DOCKER_HOST` set use that address first. For a one-time target, use `docker --host <socket>`.

Use `docker cp` to copy files. Check API support and driver requirements for archives, Compose, Docker CLI builds, and buildx. [Docker compatibility](/docs/reference/#docker-api) · [Buildx setup](/docs/reference/#buildx)

## Engine switching and migration {#engines}

| Command | Action |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | List engine choices and local endpoints. Read or change the engine shared by the GUI and TUI. |
| `engine list`, `engine inspect`, `engine events` | Read resource lists, details, and events as JSON. Use a flag such as `--target docker` for a single command. |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | Start, stop, restart, pause, or resume containers. Rename or remove resources. Bulk pruning requires `--force`. |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | Create a volume, run a command, or read logs, usage, and processes. |
| `engine pull`, `engine search` | Pull or search from the selected engine. Use `pull --registry` to qualify a short image name with a registry preset. |
| `import list`, `import images` | List tagged images on the source engine or copy selected tags. |
| `migrate` | Set source and destination engines with `--from` and `--to`. Copy an image, volume, or stopped container. |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## Coding task sandboxes {#sandbox}

`sandbox` runs commands in a container with its own copy of a workspace. Create one sandbox for each task. The sandbox has no network unless you add `--network`. It drops all capabilities. The default limits are one CPU, 1 GiB of memory, and 256 processes.

| Command | Action |
|---|---|
| `sandbox create` | Copy a directory into `/workspace` of a new sandbox. Set `--name`, `--image`, and `--workspace`. Change limits with `--cpus`, `--memory`, and `--pids-limit`. |
| `sandbox exec` | Run a command in the workspace. Podbag returns its exit code. Use `--interactive` to pass standard input. |
| `sandbox stop`, `sandbox start` | Stop a sandbox and keep its files, or start it again. |
| `sandbox export`, `sandbox rm` | Write the workspace as a tar archive to standard output, or remove the sandbox. The source directory does not change. |

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox stop agent-tests
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

The workspace copy includes hidden files. Keep secrets outside the directory. [Sandbox details](/docs/reference/#coding-task-sandboxes)

## Swarm {#swarm}

| Command | Action |
|---|---|
| `swarm init`, `swarm join`, `swarm join-token`, `swarm leave` | Create a manager, join a Docker Engine or Podbag manager, show the worker or manager token, or leave. A manager needs `leave --force`. |
| `swarm unlock`, `swarm unlock-key`, `swarm ca`, `swarm update` | Unlock a restarted manager, show or rotate keys and the CA, or update the cluster settings. |
| `service`, `node`, `stack`, `secret`, `config` | Manage services and their tasks, nodes, stacks, secrets, and configs. Add `--help` to see the options. |
| `swarm worker-add` | Enroll a Linux worker with a trusted SSH key and host key. |

```sh
podbag swarm init
podbag service create --name web --replicas 1 nginx:alpine
podbag service scale web=3
podbag service ls
podbag swarm leave --force
```

Cross-host service networks and the ingress routing mesh need rootful Linux nodes. [Swarm mode](/docs/reference/#swarm-mode)

## Kubernetes, Training, and preferences {#tools}

| Command | Action |
|---|---|
| `kube status`, `kube create`, `kube reset`, `kube delete` | Manage the local Kind cluster that Desktop and the TUI also use. `create --nodes` sets the node count. `create --runtime podbag` lets Podbag run the pods (experimental). Reset and delete erase the cluster's workloads and data. |
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | Use `kubectl` to query contexts and resources. Copy standalone Pods, Services, Deployments, and filesystem PVCs. Use `--context`, `--namespace`, or `-A` with the supported queries to set scope. |
| `cri serve` | Serve a CRI Unix socket for kubelet as root on Linux. Set the socket path, CNI configuration and binary paths, cgroup driver, or RuntimeClass handlers. |
| `lab list`, `lab install`, `lab start`, `lab remove` | Sync the Training list, install a local module, start an isolated exercise, or remove a module and its progress. Use `start --tui` for a supported module's TUI track. |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | Install, check, run, automate, or remove the volume and HTTP exercise. `run --input` reads JSON from a file or standard input. `session` reads one JSON action per line. |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | Read dashboard preferences or change the language, theme, or TUI sidebar. |
| `settings startup status`, `settings startup enable`, `settings startup disable` | Read or configure Desktop startup when you sign in. |
| `settings registry list`, `settings registry show`, `settings registry host` | List registry presets and accounts, or set the host of a configurable preset. |
| `tui` | Open the terminal dashboard. Use `--engine`, `--settings`, or `--no-mouse` as needed. |

[Local cluster](/docs/reference/#local-development-cluster) · [Kubernetes](/docs/reference/#kubernetes) · [TUI shortcuts](/docs/tui/#keys)

## Diagnostics, storage, updates, and VM {#system}

| Command | Action |
|---|---|
| `info` | Show the engine version, container counts by state, image count, storage, and system resources. `info --json` prints the Docker-compatible report. |
| `check`, `check-image` | Check host requirements or inspect programs in an image for CPU and C library compatibility. Use `check --apparmor-profile` on Linux to print a profile. |
| `completions` | Print Tab completion rules for a shell, such as `bash`, `zsh`, `fish`, or `powershell`. |
| `system df`, `system prune`, `system verify` | Show disk usage, remove unused images, or check stored file hashes. `verify --fix` removes unused images that use damaged files. Pull or load them again afterward. |
| `system compression`, `system compress`, `system decompress` | Read or change the automatic compression mode, compress unused images, or decompress before the next run. Set the idle age with `compression --after`. |
| `system config show`, `system config check`, `system config apply` | Read `config.toml` as JSON, validate configuration from standard input, or save a validated edit. |
| `system registry-proxy`, `system network-settings` | Read or update registry proxies, the default bridge, or embedded DNS. |
| `upgrade` | Update the CLI from a release. Use `--check` to see if a newer version is available. Use `--version` to choose a version. |
| `vm start`, `vm stop`, `vm restart`, `vm status` | Control the Linux environment on macOS and Windows. Use `status --json` for machine-readable output. |
| `vm logs`, `vm resources`, `vm set` (macOS) | Read console logs or inspect and configure CPUs, memory, idle shutdown, and shared paths. |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | List, add, sync, or remove synchronized shares. |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | Inspect, enlarge, or move the VM disk. |
| `vm rm` (Windows) | Delete the Podbag WSL distribution and its data. |

[Image storage and compression](/docs/reference/#images) · [macOS VM](/docs/reference/#macos) · [Windows WSL](/docs/reference/#windows-experimental) · [Updates](/docs/reference/#update-podbag)
