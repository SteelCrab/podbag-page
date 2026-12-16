Sinasaklaw ng sangguniang ito ang mga setting at pagiging tugma ng engine ng Podbag 0.6.1. Nasa [orihinal na sanggunian sa English](https://podbag.dev/docs/reference/) ang buong detalye ng API at karagdagang halimbawa.

## Hanapin ang command {#commands}

Nasa [gabay ng CLI](/docs/cli/) ang mga pampublikong command at pangunahing opsyon. Gamitin ang `podbag <command> --help` para makita ang mga argument ng naka-install na bersyon. Nasa `podbag vm --help` ang mga command para sa VM.

## Mga sandbox para sa coding task {#coding-task-sandboxes}

Gumagawa ang `podbag sandbox create --name <pangalan> --image <image>` ng bagong container na may pribado at writable na workspace sa `/workspace`: kopya ng isang folder (`--workspace <dir>`) o commit ng lokal na Git repository (`--repo`). Gumawa ng isang sandbox para sa bawat gawain. Pinapatakbo ng `podbag sandbox exec <pangalan> -- <command>` ang command doon at ibinabalik ang exit code nito. Walang network ang sandbox maliban kung idagdag mo ang `--network`. Inaalis nito ang lahat ng capability at nakakakuha ito ng isang CPU, 1 GiB na memory at 256 na proseso bilang default. Kasama sa kopya ang mga nakatagong file, kaya ilagay ang mga sikreto sa labas ng directory. Pinapanatili ng `sandbox stop` ang mga file, isinusulat ito ng `sandbox export` bilang tar archive, at inaalis ng `sandbox rm` ang sandbox. Hindi nagbabago ang pinagmulang directory.

### Mga sandbox mula sa Git commit {#sandboxes-from-git-commits}

Nagsisimula ang `podbag sandbox create --name <pangalan> --image <image> --repo <repository> --ref <ref>` ng sandbox mula sa naka-commit na tree ng lokal na Git repository. `HEAD` ang default na ref. Inililista ng `podbag sandbox branches --repo .` ang mga branch. Inililista ng `podbag sandbox list` ang mga sandbox at ang naka-pin na revision ng mga ito. Pinagsasaluhan ng mga snapshot ang storage ng magkakaparehong file na pareho ang Git mode. Hiwalay ang mga pagbabago ng bawat sandbox. Kasama sa snapshot ang mga tracked file, executable bit at symbolic link. Kailangan ng folder sandbox (`--workspace`) para sa mga submodule at path na hindi UTF-8. Isinusulat ng `podbag sandbox patch <pangalan>` ang mga idinagdag, binago at binura bilang Git patch kasama ang ID ng base commit. Ilapat ito sa parehong base commit. Kailangan ng engine ang Git sa `PATH`; sa macOS, ang Podbag VM ang nagbibigay nito. Sa Desktop, buksan ang **Mga Git sandbox**. Sa TUI, pindutin ang `W` kapag lokal na engine ang napili.

Para ikonekta ang coding agent sa MCP, piliin ang **Kopyahin ang mga setting ng MCP** sa Desktop. O patakbuhin ang `podbag sandbox mcp --sandbox <pangalan>` para sa isang workspace, o `podbag sandbox mcp --repo <path>` para makapaglista rin ang agent ng mga branch at makagawa ng mga workspace. Sinusuri ng `--check` ang target bago mo simulan ang client. Ipinapasa ng agent ang mga command bilang `argv` array. Ibinabalik ng bawat takbo ang exit code at hanggang 64 KiB ng stdout at 64 KiB ng stderr. Gumagamit ang mga bagong workspace ng `python:3.13-alpine` maliban kung ibinigay ang `--image`, at wala silang network.

## Paano tumatakbo ang mga container {#how-containers-run}

Sa unang container, nagsisimula ang keeper ng user para sa mga log at paglabas ng mga proseso. Karaniwan itong humihinto 10 segundo matapos ang huling container. Gumagamit ang Podbag ng mga Linux namespace para ihiwalay ang container. Sa rootless mode, gumagamit din ito ng user namespace.

Pumili ng `no`, `always`, `unless-stopped` o `on-failure[:max]` sa `--restart`. Itakda ang pangsuri gamit ang `--health-cmd` at ang mga opsyon para sa pagitan, timeout at retry. Ino-off ng `--no-healthcheck` ang health check ng image. Hiwalay ang health check sa patakaran sa restart.

Binabasa ng `podbag logs` ang lokal na log. Ipinapasa rin ng `--log-driver=syslog` at `--log-driver=journald` ang mga bagong linya. Kailangang maabot ang destinasyon mula sa host o VM ng engine.

## Storage at compression ng image {#images}

Pinagsasaluhan ng mga image ang mga file na pareho ang laman. Gumagamit ang suportadong root Linux engine ng EROFS at composefs. Sa ibang kapaligiran, maaaring gumamit ng mga hard link. Sinusuri ng `podbag system verify` ang hash ng mga nakaimbak na file.

Naka-off ang awtomatikong compression bilang default. I-on ito gamit ang `podbag system compression idle --after 7d`. Hindi kasama ang image na ginagamit o tinutukoy ng container. Gamitin ang `system compress` para mag-compress at `system decompress <image>` para mag-decompress bago gamitin. May dagdag na oras para sa unang container na gagawin mula sa compressed image.

## Mga registry {#registries}

Pareho ang credential na ginagamit ng `podbag login <host>`, `logout` at Docker CLI. Maaaring ipasa ang password o token gamit ang `--password-stdin`. Gamitin ang `pull` upang kumuha. Para mag-upload, ibigay sa image ang pangalan na may target registry gamit ang `tag`, saka gamitin ang `push`.

### Mga proxy ng registry {#registry-proxies}

Sa Linux o macOS, piliin ang lokal na Podbag engine at buksan ang registry proxy sa settings. Gamitin ang environment ng engine, kumonekta nang direkta, o magtakda ng HTTP(S) proxy. Ilagay ang URL nang walang credential. Sa macOS, kailangang maabot ng VM ang proxy. Hiwalay ang proxy settings ng mga app sa container at ng BuildKit.

## Pagbuo ng image {#builds}

Ginagamit ng `podbag build -t app:1 .` ang Dockerfile sa kasalukuyang directory. Gamitin ang `.dockerignore` para magbukod ng mga file, `--target` para pumili ng stage at `--no-cache` para laktawan ang cache. Sa Linux, sinusuportahan ng `--buildkit` ang maraming platform, OCI o lokal na output, secret, SSH forwarding at external cache. Itinatala ng `commit` ang pagbabago bilang image. Ini-export ng `export` ang mga file sa tar.

## Pagsusuri {#checks}

Ipinapakita ng `podbag info` ang bersyon ng engine, ang bilang ng container ayon sa estado, ang bilang ng image, ang storage at ang mga resource ng system. Ipi-print ng `podbag info --json` ang parehong ulat gaya ng `GET /info` ng Docker API. Sinusuri ng `podbag check` kung handa ang host. Hinahanap ng `podbag check-image <image>` ang mga programang hindi tugma sa CPU o C library. Kapag may sirang file sa storage, gamitin ang `system verify --fix` para alisin ang hindi ginagamit na image na umaasa rito. Kunin o i-load muli ang mga image.

## Mga volume at driver {#volumes}

Ang `-v name:/dir` ay nagma-mount ng pinangalanang volume. Ang `-v /dir` ay lumilikha ng anonymous volume. Ang `-v ./src:/dir:ro` ay read-only na host folder. Ang `--tmpfs` ay filesystem sa memory. Gamitin ang `nocopy` para hindi makopya ang file mula sa image sa unang mount ng walang lamang lokal na volume. Tingnan pati ang nakahintong container bago mag-alis ng volume.

Sa root Linux na may NFS client sa kernel, maaaring gumamit ng `volume create --opt type=nfs`. Maaaring i-configure ang pinagkakatiwalaang Docker v1 volume driver sa Unix socket at piliin gamit ang `volume create --driver`.

## Mga limitasyon at seguridad {#limits-and-security}

Gumagamit ang `--memory`, `--cpus` at `--pids-limit` ng Linux cgroup. Kailangan sa rootless mode ang delegation mula sa systemd user session. Nililimitahan ng `--read-only`, `--cap-drop` at `--security-opt no-new-privileges` ang mga pahintulot. Binabawasan ng `--privileged` ang isolation. Gamitin ito sa container na nangangailangan nito. Kailangan ang Linux root at mga driver para sa device at GPU. Pinapayagan ng `--device-cgroup-rule 'c 189:* rmw'` ang mga device ayon sa uri at numero, halimbawa ang USB device na ikakabit mo mamaya. Kailangan nito ang Linux engine na tumatakbo bilang root.

## Tingnan at baguhin ang aktibong container {#watch-and-change-containers}

Tingnan ang CPU, memory, network at disk sa `stats`, at mga proseso sa `top`. Gamitin ang `pause` at `unpause`, palitan ang pangalan sa `rename` o baguhin ang suportadong limitasyon at restart policy gamit ang `update`.

## Mga network {#networks}

Piliin ang default bridge, `host`, `none` o isang pinangalanang bridge. Nagkikita sa pangalan at alias ang mga container sa iisang bridge. Ilathala ang TCP o UDP port gamit ang `-p`. Gamitin ang host IP na `127.0.0.1` para bukas lang sa computer mo. Itakda ang name resolution sa `--add-host`, `--dns` at `--dns-search`. Tinutukoy ng `host-gateway` ang gateway ng host.

### Mga setting ng network sa Desktop {#desktop-network-settings}

Sa lokal na Podbag engine, buksan ang **Mga setting → Network**. Itakda ang default na IPv4 at IPv6 subnet at built-in DNS. Nalalapat ang subnet kapag unang ginawa ang default bridge. Para sa DNS, maaaring i-filter ang A o AAAA query. Makikita ang pagbabago sa susunod na takbo ng container. Direktang ginagamit ang DNS server kung tahasang itinakda ito.

## Docker Engine API at Compose {#docker-api}

Naghahain ang `podbag system service` ng API 1.47 sa Unix socket at tumatanggap ng mga client mula 1.24. Bilang default, natutulog ang Linux service pagkatapos ng 60 segundong walang gawain ang engine. Pinapanatili itong gising ng mga tumatakbong container at aktibong command, at gigisingin ito ng susunod na Podbag command. Itakda ang `PODBAG_ENGINE_IDLE` sa segundo bago ito magsimula (ino-off ng `0` ang sleep). Kapag tahasang itinakda ang `--timeout`, binibilang nito ang oras na walang bukas na koneksyon. Lumipat ng context gamit ang `system docker use` at bumalik gamit ang `system docker restore`. Nauuna ang `DOCKER_HOST`. Walang direktang socket access ang Windows Docker CLI sa WSL engine ng Podbag.

### Compose {#docker-compose}

Sa Linux at macOS, kayang mag-build at magpatakbo ng Podbag ng mga Compose project nang mag-isa. Kung gumagana ang `docker compose version`, patuloy na ginagamit ng `podbag compose` ang plugin na iyon. Kung hindi, ginagamit nito ang mga built-in na command nito. Parehong ginagamit ng dalawa ang socket ng Podbag at hindi nila binabago ang Docker context. Pinipilit ng `PODBAG_COMPOSE_PROVIDER=native` ang paggamit ng mga built-in na command. Hinihingi naman ng `docker` ang plugin, na kailangan ng attached na `up`. Gamitin ang iisang provider sa buong buhay ng isang proyekto, dahil kanya-kanyang resource ang pinamamahalaan ng bawat isa. Ang mga built-in na command ay `version`, `config`, `build`, `up`, `down`, `ps`, `logs`, `exec` at `run`. Sinisimulan ng mga ito ang Linux service o ang macOS VM kung kailangan. Pinagsasama ng mga ito ang inulit na `-f` file at mga override file, pinapalawak ang mga variable mula sa shell at `.env`, at sinusuportahan ang `env_file`, `--env-file`, mga profile, lokal at remote na build context (mga HTTP(S) archive at Git URL), mga network at volume ng proyekto, health check, patakaran sa pag-restart at mga kondisyon ng `depends_on`. Nagbi-build muna ulit ang `up -d --build`. Sinusuri ng `config -q` ang configuration nang hindi ipini-print ang mga sikreto. Gamitin ang `docker cp` para sa mga file. May limitasyon sa mga Docker plugin, host PID mode at port range. Suriin ang mga feature ng tunay mong Compose file bago mag-deploy.

### buildx {#buildx}

Patakbuhin ang BuildKit gamit ang driver na `docker-container`. Gamitin ang `--load` para i-load ang resulta sa lokal na engine. Sa Linux, gamitin ang `podbag system service --buildkit` para sa managed BuildKit. Depende sa builder ang platform, output at cache.

## Mga engine sa GUI at TUI {#tui-and-gui}

Parehong client ng Docker API ang GUI at TUI. Kumokonekta ang mga ito sa Podbag, Docker, Podman, Kiri, Docker context o sariling socket. Suriin ang napiling engine bago magbago ng resource. [Gabay sa GUI](/docs/gui/) · [Gabay sa TUI](/docs/tui/)

### Mga proyekto ng Terraform {#terraform-projects}

Pinapatakbo ng `podbag terraform init --aws-version 5.0.0`, `podbag terraform validate` at `podbag terraform plan` ang Terraform sa kasalukuyang folder o sa itinakda gamit ang `--project`. May read-only na AWS provider mirror ang bawat proyekto, at muling ginagamit ng mga proyekto ang mga na-verify nang file. Iisang lokal na mirror ang ginagamit ng CLI, ng TUI (`T`, o **Mga aksyon → Terraform**) at ng Desktop (**Terraform**). Pagkatapos ng `init`, ikinukumpara ng dalawang bar ang kabuuang laki ng mga file ng proyekto sa espasyo sa disk na nakalaan sa mirror. Gamitin ang `--aws-version ''`, o burahin ang bersyon sa TUI o Desktop, para gamitin ang karaniwang pag-install ng provider ng proyekto.

### Paglipat sa pagitan ng mga engine o Kubernetes cluster {#migrate-between-engines-or-kubernetes-clusters}

Kopyahin ang tagged image, lokal na volume o nakahintong container sa pagitan ng mga engine. Suriin kung may kapangalan sa destinasyon. Sa pagitan ng cluster, suportado ang standalone Pod, Service, Deployment at filesystem PVC. Gawing muli ang OpenShift Route sa destinasyon. Tingnan ang resulta ng pag-verify pagkatapos ng kopya.

### Lokal na development cluster {#local-development-cluster}

Kasama na ang Kind sa mga Desktop package. I-install ang `kubectl` sa host, at ang Docker CLI sa macOS. Sa Desktop, buksan ang **Kubernetes** at piliin ang **Magdagdag ng cluster**. Sa TUI, pindutin ang `F6`. Sa CLI, patakbuhin ang `podbag kube create`. Piliin ang bersyon ng Kubernetes at ang bilang ng node. Nakikinig ang API sa loopback, at may sariling kubeconfig ang Podbag. Sa macOS, ang Podbag VM ang default na engine. Sa **Runtime ng pod**, containerd ang default. Pinapatakbo ng **Podbag (eksperimental)** ang mga pod gamit ang `podbag cri serve`. Kailangan nito ang Podbag VM sa macOS o rootful na Podbag engine sa Linux, at nagda-download ang bawat paggawa ng mga 560 MB na system image. Binubura ng pag-reset o pag-alis ng cluster ang data nito.

### Seguridad ng image {#image-security-analysis}

I-install ang Trivy at buksan ang **Seguridad → I-scan ang image**. Gumagawa ang Desktop ng pansamantalang archive ng napiling image para sa lokal na Trivy. Kailangan ng network sa unang scan at sa pag-update ng database. Awtomatikong nililinis ang pansamantalang file pagkatapos.

### Mga extension ng Desktop {#desktop-extensions}

Mag-install ng UTF-8 JSON manifest. Ginagamit ng v1 ang `apiVersion`, `id`, `name`, `version`, `description` at `content`. Puwedeng magpakita ng heading, teksto, listahan at code. Kailangan ng hiwalay na pahintulot para sa `engineSummary`, na nagpapakita ng bilang ng resource.

### Mga lokal na modelo {#local-models}

I-install ang Ollama at simulan ang runner sa **Mga modelo**. Kunin ang modelo at ilagay ang prompt sa form. Nakikinig ang runner sa loopback. I-unload ang modelo para mapalaya ang memory. Itigil ang runner para tapusin ang tumatakbong gawain.

## Swarm mode {#swarm-mode}

Gumagawa ng manager ang `podbag swarm init`, at pinapatakbo ng `podbag service create` at `podbag service scale` ang mga replica bilang container. Puwedeng sumali ang mga node ng Podbag at Docker Engine sa iisang Swarm bilang manager o worker. Kapag huminto ang isang worker, magsisimula ang mga task nito sa ibang node. Pinamamahalaan ng `podbag node`, `podbag stack`, `podbag secret` at `podbag config` ang iba pa. Kailangan ng rootful na Linux node ang mga service network sa pagitan ng mga host at ang ingress routing mesh. Nagpaparehistro pa rin ang `podbag swarm worker-add` ng Linux worker sa SSH.

## Runtime ng Kubernetes node {#kubernetes}

Sa Linux na may root, patakbuhin ang `podbag cri serve` at ikonekta ang kubelet sa CRI Unix socket nito. Itinatakda ng mga CNI plugin ang network ng mga Pod. Gumagana ang lifecycle ng Pod at container, `kubectl logs`, `exec`, `attach -it`, health check at stats. Nakakakuha ng sariling user namespace ang mga Pod na may `hostUsers: false` sa Linux 6.15 o mas bago. Gumagana rin ang mga profile ng seccomp, AppArmor at SELinux, mga `Bidirectional` mount, image volume, mga RuntimeClass handler gaya ng runc o crun, at mga CRIU checkpoint. Hindi suportado ang checkpoint ng ilang Pod at ang mga OCI checkpoint image.

## Linux VM sa macOS {#macos}

Sa macOS, Apple silicon lang ang sinusuportahan ng Podbag. Pinapatakbo nito ang mga container sa arm64 Linux VM at kumukuha ito ng mga `linux/arm64` image. Walang Rosetta ang VM. Sa Intel Mac, gamitin ang Podbag 0.6.0. Gamitin ang `podbag vm start`, `stop`, `restart` at `status`. Itakda ang CPU, memory, idle time at shared folder sa `vm set`. Tingnan ang disk sa `vm storage` o gamitin ang `grow` at `move`. Namamatay ang VM 60 segundo pagkatapos ng huling container. Ipapakita ng Podbag Desktop at ng TUI ang **Sleep mode**, at sisimulan muli ng susunod na container command ang VM. Hindi pinapanatiling bukas ng app na nagbabantay lang ng mga event, gaya ng Docker Desktop, ang VM.

### Mga naka-sync na folder {#synchronized-shares}

Ilagay ang project sa loob ng shared folder ng VM. Idagdag ito sa settings o gamit ang `podbag vm sync add`. I-mount ang `podbag-sync-<name>` sa container. May conflict kung magkaiba ang pagbabago sa magkabilang panig. Nananatili ang napalitan o naburang regular na file sa `.podbag-sync-recovery/` ng destinasyon.

## WSL 2 sa Windows {#windows-experimental}

Eksperimental ang suporta. Tumatakbo ang Linux engine sa sariling WSL 2 distribution. Kino-convert ang Windows path sa WSL path. Nasa distribution ang mga image at volume. Itinatakda ang CPU at memory sa `.wslconfig` para sa buong WSL. Pagkatapos ng 60 segundong walang Podbag command, magiging standby ang `podbag` distribution kapag tapos na ang gawain nito. Sisimulan itong muli ng susunod na command sa engine. Itakda ang `PODBAG_VM_IDLE` sa segundo (ino-off ng `0` ang sleep). Patuloy na tumatakbo ang ibang WSL distribution. Binubura ng `podbag vm rm` ang distribution at data nito.

## Pag-update {#update-podbag}

Hinahanap ng `podbag upgrade --check` ang bagong release. Ina-update ng `podbag upgrade` ang CLI at ang naka-install na release package ng Podbag Desktop mula sa iisang release. Dina-download lang nito ang mga bahaging kailangang i-update at sinusuri ang mga ito gamit ang `SHA256SUMS` ng release. Mananatiling CLI lang ang installation na CLI lang. Ina-update kasama ng package nito ang CLI na kasama sa Desktop. Iniuulat din ng `--check --json` ang bersyon ng Desktop. Kung pumalya ang update ng Desktop pagkatapos ma-update ang CLI, patakbuhin muli ang parehong command. Maaaring i-update mula sa settings ang Desktop na na-install gamit ang release package. Sa macOS, magagamit ng tumatakbong VM ang bagong engine sa susunod na boot. Sa Arch Linux, i-install ang bagong Desktop package gamit ang `pacman -U`.

## NixOS {#nixos}

Sa x86-64 o ARM64, idagdag ang Podbag sa flake ng iyong system.

```nix
inputs.podbag.url = "github:SteelCrab/podbag";
```

Isama ang `podbag` sa mga argument ng `outputs`. Idagdag ang module at mga setting sa `modules` ng iyong `nixpkgs.lib.nixosSystem` configuration.

```nix
modules = [
  podbag.nixosModules.default
  {
    programs.podbag.enable = true;
    programs.podbag.desktop.enable = true; # Opsyonal
  }
];
```

Ilapat ito gamit ang `sudo nixos-rebuild switch --flake .#HOSTNAME`. Ini-install ng module ang CLI, mga shell completion, mga tool para sa rootless networking, at kung gusto mo, ang Podbag Desktop. Para mag-update, patakbuhin ang `nix flake update podbag` at i-rebuild. Pinapatakbo ng `nix run github:SteelCrab/podbag -- --version` ang CLI nang mag-isa.

## Mga kailangan sa Linux {#requirements-on-linux}

Kailangan ang Linux 5.12 pataas at cgroup v2. Kailangan ng composefs sa root Linux ang Linux 6.5 pataas at EROFS. Sa rootless mode, tingnan ang `newuidmap` at `newgidmap` sa `uidmap`, pati ang mga saklaw ng subordinate UID at GID. Kailangan ng rootless bridge ang `pasta` mula sa `passt`.

## AppArmor {#apparmor}

Maaaring limitahan ng AppArmor sa Ubuntu 24.04 pataas ang paggawa ng user namespace. Gamitin ang `podbag check --apparmor-profile` para gumawa ng profile para sa executable. Inilalapat ito ng opisyal na installer kapag kailangan. Suriin ang profile kung lilipat ang executable.
