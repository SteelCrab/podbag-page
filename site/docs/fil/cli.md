Nakaayos ayon sa gawain ang mga pampublikong command ng Podbag 0.6.1. Unahan ng `podbag` ang mga command sa talahanayan. Palitan ang mga placeholder gaya ng `<pangalan>` ng tunay na value. Tingnan ang tulong ng naka-install na bersyon para sa lahat ng argument at opsyon.

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## Patakbuhin at pamahalaan ang mga container {#containers}

| Command | Aksyon |
|---|---|
| `run`, `create` | Patakbuhin ang bagong container o likhain ito bago simulan. |
| `start`, `stop`, `restart` | Simulan, ihinto o i-restart ang container. Dinudugtungan ng `start -a` ang output. Sa `stop -t` at `restart -t`, itakda ang tagal ng paghintay. |
| `ps`, `inspect`, `logs` | Tingnan ang listahan, configuration JSON o output. Kasama ang nakahinto sa `ps -a`. ID lang ang inilalabas ng `ps -q`. Sundan ang mga bagong linya gamit ang `logs -f`. |
| `exec` | Magpatakbo ng command sa aktibong container. Gamitin ang `-it` para sa interactive na shell. Itakda ang user, working directory at environment gamit ang `-u`, `-w` at `-e`. |
| `stats`, `top` | Tingnan ang gamit ng CPU, memory, network at disk o ang mga proseso. Isang snapshot ang `stats --no-stream`. |
| `pause`, `unpause`, `rename` | I-pause o ituloy ang mga proseso, o palitan ang pangalan ng container. |
| `update` | Baguhin ang CPU, memory, swap, mga limitasyon sa proseso, block I/O weight o patakaran sa restart. |
| `kill`, `rm` | Magpadala ng signal gamit ang `kill -s <signal>` o alisin ang container gamit ang `rm`. Tinatanggal din ng `rm -v` ang nakakabit na anonymous volume. |

Ilagay ang mga opsyon ng `run` at `create` bago ang pangalan ng image.

| Gawain | Mga opsyon |
|---|---|
| Pangalan at paraan ng pagtakbo | `--name`, `-d`, `-i`, `-t`, `--rm`, `--rootfs`. |
| Environment ng command | `--entrypoint`, `-e`, `-w`, `-u`, `--hostname`. |
| Mga file | I-mount ang volume o host path gamit ang `-v`. Gamitin ang `--tmpfs` para sa filesystem sa memory o `--read-only` para sa read-only na root filesystem. |
| Mga resource at pahintulot | `-m`, `--cpus`, `--pids-limit`, `--cap-add`, `--cap-drop`, `--security-opt`, `--privileged`, `--device`, `--device-cgroup-rule`, `--gpus`. Suriin ang Linux root at driver para sa device at GPU. |
| Network | `-p`, `--network`, `--network-alias`, `--ip`, `--ip6`, `--add-host`, `--dns`, `--dns-search`, `--dns-option`. |
| Restart at health check | `--restart`, `--health-cmd`, `--health-interval`, `--health-timeout`, `--health-retries`, `--health-start-period`, `--health-start-interval`, `--no-healthcheck`. |
| Mga log | Piliin ang `json-file`, `syslog` o `journald` gamit ang `--log-driver`. Gamitin ang `--log-opt` para sa opsyon at tag. |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[Restart at health check](/docs/reference/#how-containers-run) · [Mga limitasyon at seguridad](/docs/reference/#limits-and-security)

## Mga image, registry at build {#images}

| Command | Aksyon |
|---|---|
| `search`, `pull`, `images`, `rmi` | Maghanap at kumuha ng image. Ilista o alisin ang lokal na image. |
| `login`, `logout`, `tag`, `push` | Mag-log in o out sa registry, magdagdag ng pangalan at tag, o mag-upload. Ilagay ang password kapag hiniling o gamitin ang `--password-stdin`. |
| `save`, `load` | I-save at ibalik ang mga image at layer. Tukuyin ang file gamit ang `save -o` o `load -i`. |
| `image import`, `image history` | I-import ang tar ng root filesystem o tingnan ang kasaysayan. Gamitin ang `history --no-trunc` para sa buong ID at command. |
| `build` | Bumuo ng image mula sa Dockerfile. Kasama sa mga opsyon ang `-t`, `-f`, `--build-arg`, `--target`, `--no-cache`, `--pull`, `--label`, `--network` at `--quiet`. |
| `commit`, `diff`, `export` | Gawing image ang pagbabago, ilista ang nabagong file o i-save ang filesystem. Gamitin ang `export -o` para sa tar ng mga file. Hiwalay ang mga naka-mount na volume. |

Patakbuhin ang mga command sa folder na may Dockerfile. Para sa lokal o OCI output, maraming platform, build secret, SSH forwarding o panlabas na cache, tingnan ang opsyon ng `build --buildkit` sa Linux.

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[Mga build at BuildKit](/docs/reference/#builds) · [Mga registry](/docs/reference/#registries)

## Mga volume at network {#storage}

- Gamitin ang `volume create`, `volume ls`, `volume inspect` at `volume rm` para gumawa, maglista, magsuri o mag-alis. Gamitin ang `create --driver` at `--opt` para sa NFS o naka-configure na driver.
- Gamitin ang `network create`, `network ls`, `network inspect` at `network rm` para sa mga bridge network. Itakda ang `--subnet`, `--ipv6`, `--subnet6` at `--label` kung kailangan.
- Gamitin ang `network connect` at `network disconnect` para ikonekta o idiskonekta ang container sa karagdagang bridge. Puwedeng magtakda ng alias o nakapirming IP. Ulitin ang `run --network` para kumonekta sa maraming network sa paglikha.
- Gamitin ang `-v podbag-data:/data` para sa pinangalanang volume o `-v ./src:/work:ro` para sa read-only na folder ng host. Sa `-p 127.0.0.1:8080:80/tcp`, bukas ang TCP port sa computer mo lang. Gamitin ang `/udp` para sa UDP.

[Mga driver ng volume](/docs/reference/#volumes) · [Network at DNS](/docs/reference/#networks)

## Docker CLI, Compose at buildx {#docker}

Sa Linux at macOS, pinapatakbo ng `compose` ang mga Compose project sa socket ng Podbag. Hindi nito binabago ang context ng `docker`. Kung gumagana ang `docker compose version`, ginagamit ng Podbag ang Docker Compose plugin. Kung hindi, ginagamit nito ang mga built-in na command nito: `version`, `config`, `build`, `up`, `down`, `ps`, `logs`, `exec` at `run`. Sinisimulan ng mga ito ang Linux service o ang macOS VM kung kailangan. Itakda ang `PODBAG_COMPOSE_PROVIDER=native` para gamitin ang mga ito kahit naka-install ang Docker. Gamitin ang iisang provider sa buong buhay ng isang proyekto.

```sh
# Patakbuhin ang Compose sa proyektong may compose.yaml.
export PODBAG_COMPOSE_PROVIDER=native
podbag compose config --services
podbag compose up -d --build
podbag compose ps
podbag compose logs
podbag compose down
```

Binubuo muna ng `up -d --build` ang mga service mula sa kanilang Dockerfile. Gamitin ang `-f` para sa mga override file, `--env-file` para sa mga variable, at `--profile` para sa mga opsyonal na service. Itakda ang `PODBAG_COMPOSE_PROVIDER=docker` para gawing kailangan ang Docker plugin, halimbawa para sa attached na `up`. Kapag plugin ang gamit sa Linux, patakbuhin ang `podbag system service --timeout 0` sa ibang terminal o i-enable ang systemd socket nito. Sa macOS, ang Podbag VM ang nagbibigay ng socket.

Inihahain ng `system service` ang Docker Engine API sa Unix socket. Itakda ang path gamit ang `--socket`. Bilang default, natutulog ang Linux service pagkatapos ng 60 segundong walang gawain ang engine, at gigisingin ito ng susunod na command. Itakda ang `PODBAG_ENGINE_IDLE` sa segundo para baguhin ito (ino-off ng `0` ang sleep). Kapag tahasang itinakda ang `--timeout`, binibilang nito ang oras na walang bukas na koneksyon. Lumilikha ang `--print-units` ng mga systemd unit para sa socket activation. Sa Linux, ino-on ng `--buildkit` ang BuildKit. Inuugnay ng `system dial-stdio` ang standard input at output sa socket.

```sh
podbag system docker status
podbag system docker use
docker ps
podbag system docker restore
```

Inililipat ng `system docker use` ang context ng `docker` sa Podbag. Bumalik gamit ang `restore`. Kapag nakatakda ang `DOCKER_HOST`, inuuna ng shell ang address na iyon. Gumamit ng `docker --host <socket>` para sa isang command lang.

Kumopya ng file gamit ang `docker cp`. Tingnan ang suporta ng API at kailangan ng mga driver para sa archive, Compose, build sa Docker CLI at buildx. [Suporta sa Docker](/docs/reference/#docker-api) · [Detalye ng Compose](/docs/reference/#docker-compose) · [Setup ng buildx](/docs/reference/#buildx)

## Pagpalit ng engine at paglipat {#engines}

| Command | Aksyon |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | Ilista ang mga engine at lokal na endpoint. Tingnan o baguhin ang engine na parehong ginagamit ng GUI at TUI. |
| `engine list`, `engine inspect`, `engine events` | Basahin ang mga listahan, detalye at event bilang JSON. Gumamit ng flag gaya ng `--target docker` para sa isang command lang. |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | Simulan, ihinto, i-restart, i-pause o ituloy ang container. Palitan ang pangalan o alisin ang resource. Kailangan ang `--force` sa malawakang paglilinis. |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | Gumawa ng volume, magpatakbo ng command o tingnan ang mga log, paggamit at proseso. |
| `engine pull`, `engine search` | Kumuha o maghanap ng image sa napiling engine. Gamitin ang `pull --registry` para punan ang maikling pangalan mula sa preset ng registry. |
| `import list`, `import images` | Ilista ang mga tagged image sa pinanggalingang engine o kopyahin ang napiling tag. |
| `migrate` | Itakda ang pinanggalingang engine at destinasyon gamit ang `--from` at `--to`. Kopyahin ang image, volume o nakahintong container. |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## Mga sandbox para sa coding task {#sandbox}

Nagpapatakbo ang `sandbox` ng mga command sa container na may pribado at writable na workspace: kopya ng isang directory o commit ng lokal na Git repository. Gumawa ng isang sandbox para sa bawat gawain. Walang network ang sandbox maliban kung idagdag mo ang `--network`. Inaalis nito ang lahat ng capability. Ang default na limitasyon ay isang CPU, 1 GiB na memory at 256 na proseso.

| Command | Aksyon |
|---|---|
| `sandbox create` | Kopyahin ang isang directory sa `/workspace` ng bagong sandbox gamit ang `--workspace`. O magsimula sa isang commit gamit ang `--repo` at `--ref` (default ang `HEAD`). Itakda ang `--name` at `--image`. Baguhin ang limitasyon gamit ang `--cpus`, `--memory` at `--pids-limit`. |
| `sandbox branches`, `sandbox list` | Ilista ang kasalukuyan at mga lokal na branch ng repository, o ilista ang mga sandbox at ang naka-pin na revision ng mga ito. Idagdag ang `--json` para sa mga script. |
| `sandbox exec` | Magpatakbo ng command sa workspace. Ibinabalik ng Podbag ang exit code nito. Gamitin ang `--interactive` para ipasa ang standard input. |
| `sandbox stop`, `sandbox start` | Ihinto ang sandbox at panatilihin ang mga file nito, o simulan itong muli. |
| `sandbox patch` | Isulat sa standard output bilang Git patch ang mga idinagdag, binago at binura sa isang Git sandbox. |
| `sandbox export`, `sandbox rm` | Isulat ang workspace bilang tar archive sa standard output, o alisin ang sandbox. Hindi nagbabago ang pinagmulang directory o repository. |
| `sandbox mcp` | Ihain ang mga tool ng sandbox sa coding agent sa pamamagitan ng stdio MCP. Gamitin ang `--sandbox <pangalan>` para sa isang workspace o `--repo <path>` para makagawa ang agent ng mga workspace sa isang repository. Sinusuri muna ng `--check` ang target. |

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox stop agent-tests
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

Para magtrabaho sa isang branch nang hindi pinapalitan ang iyong checkout, magsimula mula sa repository.

```sh
podbag sandbox branches --repo .
podbag sandbox create --name agent-git --image node:22 --repo . --ref main
podbag sandbox exec agent-git -- npm test
podbag sandbox patch agent-git > agent-git.patch
podbag sandbox rm agent-git
git apply --check agent-git.patch
```

Isang beses lang iniimbak ang magkakaparehong file ng mga sandbox mula sa iisang commit. Kailangan ng engine ang Git; sa macOS, ang Podbag VM ang nagbibigay nito. Kasama sa kopya ng directory ang mga nakatagong file, kaya ilagay ang mga sikreto sa labas ng directory. [Detalye ng sandbox](/docs/reference/#coding-task-sandboxes) · [Mga Git sandbox at MCP](/docs/reference/#sandboxes-from-git-commits)

## Swarm {#swarm}

| Command | Aksyon |
|---|---|
| `swarm init`, `swarm join`, `swarm join-token`, `swarm leave` | Gumawa ng manager, sumali sa manager ng Docker Engine o Podbag, ipakita ang token ng worker o manager, o umalis. Kailangan ng manager ang `leave --force`. |
| `swarm unlock`, `swarm unlock-key`, `swarm ca`, `swarm update` | I-unlock ang na-restart na manager, ipakita o palitan ang mga key at CA, o i-update ang mga setting ng cluster. |
| `service`, `node`, `stack`, `secret`, `config` | Pamahalaan ang mga service at ang mga task nito, mga node, stack, secret at config. Idagdag ang `--help` para makita ang mga opsyon. |
| `swarm worker-add` | Magparehistro ng Linux worker gamit ang pinagkakatiwalaang SSH key at host key. |

```sh
podbag swarm init
podbag service create --name web --replicas 1 nginx:alpine
podbag service scale web=3
podbag service ls
podbag swarm leave --force
```

Kailangan ng rootful na Linux node ang mga service network sa pagitan ng mga host at ang ingress routing mesh. [Swarm mode](/docs/reference/#swarm-mode)

## Kubernetes, Terraform, Training at mga setting {#tools}

| Command | Aksyon |
|---|---|
| `kube status`, `kube create`, `kube reset`, `kube delete` | Pamahalaan ang lokal na Kind cluster na ginagamit din ng Desktop at TUI. Itinatakda ng `create --nodes` ang bilang ng node. Hinahayaan ng `create --runtime podbag` na Podbag ang magpatakbo ng mga pod (eksperimental). Binubura ng reset at delete ang mga workload at data ng cluster. |
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | Maghanap ng context at resource gamit ang `kubectl`. Kopyahin ang standalone Pod, Service, Deployment at filesystem PVC. Sa suportadong query, gamitin ang `--context`, `--namespace` o `-A` para itakda ang saklaw. |
| `terraform init`, `terraform validate`, `terraform plan` | Patakbuhin ang Terraform sa kasalukuyang directory o sa itinakda gamit ang `--project`. Pinipili ng `--aws-version` (default ang `5.0.0`) ang bersyon ng AWS provider sa shared at read-only na lokal na mirror. Gamitin ang `--aws-version ''` para sa karaniwang pag-install ng provider ng proyekto. |
| `cri serve` | Buksan ang CRI Unix socket para sa kubelet bilang root sa Linux. Itakda ang socket, CNI configuration at binary path, cgroup driver, o mga RuntimeClass handler. |
| `lab list`, `lab install`, `lab start`, `lab remove` | I-sync ang Training, mag-install ng lokal na module, magbukas ng hiwalay na pagsasanay o mag-alis ng module at progreso. Gamitin ang `start --tui` sa mga module na may TUI. |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | I-install, tingnan, patakbuhin, i-automate o alisin ang volume at HTTP tutorial. Binabasa ng `run --input` ang JSON mula sa file o standard input. Ang `session` ay tumatanggap ng isang JSON action bawat linya. |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | Tingnan ang settings ng dashboard o palitan ang wika, theme at sidebar. |
| `settings startup status`, `settings startup enable`, `settings startup disable` | Tingnan o itakda ang pagbukas ng Desktop sa pag-sign in. |
| `settings registry list`, `settings registry show`, `settings registry host` | Ilista ang mga registry preset at account, o itakda ang host ng preset na maaaring baguhin. |
| `tui` | Buksan ang dashboard sa terminal. Gamitin ang `--engine`, `--settings` o `--no-mouse` kung kailangan. |

[Lokal na cluster](/docs/reference/#local-development-cluster) · [Kubernetes](/docs/reference/#kubernetes) · [Terraform](/docs/reference/#terraform-projects) · [Mga shortcut ng TUI](/docs/tui/#keys)

## Pagsusuri, storage, update at VM {#system}

| Command | Aksyon |
|---|---|
| `info` | Ipakita ang bersyon ng engine, bilang ng container ayon sa estado, bilang ng image, storage at mga resource ng system. Ipi-print ng `info --json` ang ulat na tugma sa Docker. |
| `check`, `check-image` | Suriin ang kailangan ng host o ang pagiging tugma ng CPU at C library ng programa sa image. Sa Linux, gamitin ang `check --apparmor-profile` para mag-print ng profile. |
| `completions` | I-print ang mga patakaran ng Tab completion para sa isang shell, gaya ng `bash`, `zsh`, `fish` o `powershell`. |
| `system df`, `system prune`, `system verify` | Tingnan ang paggamit ng disk, alisin ang hindi ginagamit na image o suriin ang hash. Inaalis ng `verify --fix` ang hindi ginagamit na image na may sirang file. Kunin o i-load muli ang mga ito. |
| `system compression`, `system compress`, `system decompress` | Tingnan o baguhin ang awtomatikong compression, i-compress ang hindi ginagamit o i-decompress bago paandarin. Itakda ang tagal gamit ang `compression --after`. |
| `system config show`, `system config check`, `system config apply` | Basahin ang `config.toml` bilang JSON, suriin ang configuration mula sa standard input, o i-save ang nasuring pagbabago. |
| `system registry-proxy`, `system network-settings` | Tingnan o baguhin ang registry proxy, default bridge at built-in DNS. |
| `upgrade` | I-update ang CLI at ang naka-install na Podbag Desktop mula sa iisang release. Ang mga bahaging kailangang i-update lang ang dina-download. Gamitin ang `--check` para tingnan kung may mas bagong bersyon, at idagdag ang `--json` para sa mga script. Gamitin ang `--version` para pumili ng bersyon. |
| `vm start`, `vm stop`, `vm restart`, `vm status` | Kontrolin ang Linux environment sa macOS at Windows. Gamitin ang `status --json` para sa output na mababasa ng programa. Sa Windows, natutulog ang WSL distribution ng Podbag pagkatapos ng 60 segundong idle, at sisimulan ito ng susunod na command sa engine. |
| `vm logs`, `vm resources`, `vm set` (macOS) | Basahin ang console log o tingnan at itakda ang CPU, memory, idle shutdown at mga shared path. |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | Ilista, idagdag, i-sync agad o alisin ang mga naka-sync na folder. |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | Suriin, palakihin o ilipat ang VM disk. |
| `vm rm` (Windows) | Alisin ang WSL distribution ng Podbag at mga data nito. |

[Storage at compression](/docs/reference/#images) · [VM sa macOS](/docs/reference/#macos) · [WSL sa Windows](/docs/reference/#windows-experimental) · [Mga update](/docs/reference/#update-podbag)
