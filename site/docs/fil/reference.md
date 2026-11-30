Sinasaklaw ng sangguniang ito ang mga setting at pagiging tugma ng engine ng Podbag 0.4.0. Nasa [orihinal na sanggunian sa English](https://podbag.dev/docs/reference/) ang buong detalye ng API at karagdagang halimbawa.

## Hanapin ang command {#commands}

Nasa [gabay ng CLI](/docs/cli/) ang mga pampublikong command at pangunahing opsyon. Gamitin ang `podbag <command> --help` para makita ang mga argument ng naka-install na bersyon. Nasa `podbag vm --help` ang mga command para sa VM.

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

Sinusuri ng `podbag check` kung handa ang host. Hinahanap ng `podbag check-image <image>` ang mga programang hindi tugma sa CPU o C library. Kapag may sirang file sa storage, gamitin ang `system verify --fix` para alisin ang hindi ginagamit na image na umaasa rito. Kunin o i-load muli ang mga image.

## Mga volume at driver {#volumes}

Ang `-v name:/dir` ay nagma-mount ng pinangalanang volume. Ang `-v /dir` ay lumilikha ng anonymous volume. Ang `-v ./src:/dir:ro` ay read-only na host folder. Ang `--tmpfs` ay filesystem sa memory. Gamitin ang `nocopy` para hindi makopya ang file mula sa image sa unang mount ng walang lamang lokal na volume. Tingnan pati ang nakahintong container bago mag-alis ng volume.

Sa root Linux na may NFS client sa kernel, maaaring gumamit ng `volume create --opt type=nfs`. Maaaring i-configure ang pinagkakatiwalaang Docker v1 volume driver sa Unix socket at piliin gamit ang `volume create --driver`.

## Mga limitasyon at seguridad {#limits-and-security}

Gumagamit ang `--memory`, `--cpus` at `--pids-limit` ng Linux cgroup. Kailangan sa rootless mode ang delegation mula sa systemd user session. Nililimitahan ng `--read-only`, `--cap-drop` at `--security-opt no-new-privileges` ang mga pahintulot. Binabawasan ng `--privileged` ang isolation. Gamitin ito sa container na nangangailangan nito. Kailangan ang Linux root at mga driver para sa device at GPU.

## Tingnan at baguhin ang aktibong container {#watch-and-change-containers}

Tingnan ang CPU, memory, network at disk sa `stats`, at mga proseso sa `top`. Gamitin ang `pause` at `unpause`, palitan ang pangalan sa `rename` o baguhin ang suportadong limitasyon at restart policy gamit ang `update`.

## Mga network {#networks}

Piliin ang default bridge, `host`, `none` o isang pinangalanang bridge. Nagkikita sa pangalan at alias ang mga container sa iisang bridge. Ilathala ang TCP o UDP port gamit ang `-p`. Gamitin ang host IP na `127.0.0.1` para bukas lang sa computer mo. Itakda ang name resolution sa `--add-host`, `--dns` at `--dns-search`. Tinutukoy ng `host-gateway` ang gateway ng host.

### Mga setting ng network sa Desktop {#desktop-network-settings}

Sa lokal na Podbag engine, buksan ang **Mga setting → Network**. Itakda ang default na IPv4 at IPv6 subnet at built-in DNS. Nalalapat ang subnet kapag unang ginawa ang default bridge. Para sa DNS, maaaring i-filter ang A o AAAA query. Makikita ang pagbabago sa susunod na takbo ng container. Direktang ginagamit ang DNS server kung tahasang itinakda ito.

## Docker Engine API at Compose {#docker-api}

Naghahain ang `podbag system service` ng API 1.47 sa Unix socket at tumatanggap ng mga client mula 1.24. Nagsasara ang service kapag walang koneksyon sa loob ng 60 segundo bilang default. Ino-off ng `--timeout 0` ang paghihintay. Lumipat ng context gamit ang `system docker use` at bumalik gamit ang `system docker restore`. Nauuna ang `DOCKER_HOST`. Walang direktang socket access ang Windows Docker CLI sa WSL engine ng Podbag.

Suportado ang karaniwang serbisyo ng Compose at mga operasyon sa image, container, volume at network. Gamitin ang `docker cp` para sa mga file. May limitasyon sa mga Docker plugin, host PID mode at port range.

### buildx {#buildx}

Patakbuhin ang BuildKit gamit ang driver na `docker-container`. Gamitin ang `--load` para i-load ang resulta sa lokal na engine. Sa Linux, gamitin ang `podbag system service --buildkit` para sa managed BuildKit. Depende sa builder ang platform, output at cache.

## Mga engine sa GUI at TUI {#tui-and-gui}

Parehong client ng Docker API ang GUI at TUI. Kumokonekta ang mga ito sa Podbag, Docker, Podman, Kiri, Docker context o sariling socket. Suriin ang napiling engine bago magbago ng resource. [Gabay sa GUI](/docs/gui/) · [Gabay sa TUI](/docs/tui/)

### Paglipat sa pagitan ng mga engine o Kubernetes cluster {#migrate-between-engines-or-kubernetes-clusters}

Kopyahin ang tagged image, lokal na volume o nakahintong container sa pagitan ng mga engine. Suriin kung may kapangalan sa destinasyon. Sa pagitan ng cluster, suportado ang standalone Pod, Service, Deployment at filesystem PVC. Gawing muli ang OpenShift Route sa destinasyon. Tingnan ang resulta ng pag-verify pagkatapos ng kopya.

### Lokal na development cluster {#local-development-cluster}

I-install ang `kind`, `kubectl` at Docker CLI. Sa **Lokal na cluster**, piliin ang bilang ng node at tag. Nakikinig ang API sa loopback at gumagamit ng sariling kubeconfig. Sa macOS, maaaring gamitin ang Podbag VM. Sa Windows, gumamit ng ibang lokal na Docker engine. Binubura ng pag-reset o pag-alis ng cluster ang data nito.

### Seguridad ng image {#image-security-analysis}

I-install ang Trivy at buksan ang **Seguridad → I-scan ang image**. Gumagawa ang Desktop ng pansamantalang archive ng napiling image para sa lokal na Trivy. Kailangan ng network sa unang scan at sa pag-update ng database. Awtomatikong nililinis ang pansamantalang file pagkatapos.

### Mga extension ng Desktop {#desktop-extensions}

Mag-install ng UTF-8 JSON manifest. Ginagamit ng v1 ang `apiVersion`, `id`, `name`, `version`, `description` at `content`. Puwedeng magpakita ng heading, teksto, listahan at code. Kailangan ng hiwalay na pahintulot para sa `engineSummary`, na nagpapakita ng bilang ng resource.

### Mga lokal na modelo {#local-models}

I-install ang Ollama at simulan ang runner sa **Mga modelo**. Kunin ang modelo at ilagay ang prompt sa form. Nakikinig ang runner sa loopback. I-unload ang modelo para mapalaya ang memory. Itigil ang runner para tapusin ang tumatakbong gawain.

## Swarm mode {#swarm-mode}

Gamitin ang `docker swarm init` at `docker service` para sa mga serbisyo sa iisang manager. Irehistro ang pinagkakatiwalaang Linux worker sa SSH gamit ang `podbag swarm worker-add`. Sa root mode, maaaring ipamahagi ang koneksyon sa maraming task. Sa rootless mode, sa unang task ito napupunta. May limitasyon sa pagdagdag ng manager, failover at rolling update sa maraming worker.

## Runtime ng Kubernetes node {#kubernetes}

Patakbuhin ang `podbag cri serve` bilang root sa Linux. Ikonekta ang kubelet sa CRI Unix socket. Itinatakda ng CNI ang network ng mga Pod. Suportado ang lifecycle, `kubectl logs`, `exec`, probe at stats. May limitasyon sa user namespace ng Pod, ilang security profile at bidirectional mount propagation.

## Linux VM sa macOS {#macos}

Gumamit ng `linux/arm64` sa Apple silicon at `linux/amd64` sa Intel. Gamitin ang `podbag vm start`, `stop`, `restart` at `status`. Itakda ang CPU, memory, idle time at shared folder sa `vm set`. Tingnan ang disk sa `vm storage` o gamitin ang `grow` at `move`.

### Mga naka-sync na folder {#synchronized-shares}

Ilagay ang project sa loob ng shared folder ng VM. Idagdag ito sa settings o gamit ang `podbag vm sync add`. I-mount ang `podbag-sync-<name>` sa container. May conflict kung magkaiba ang pagbabago sa magkabilang panig. Nananatili ang napalitan o naburang regular na file sa `.podbag-sync-recovery/` ng destinasyon.

## WSL 2 sa Windows {#windows-experimental}

Eksperimental ang suporta. Tumatakbo ang Linux engine sa sariling WSL 2 distribution. Kino-convert ang Windows path sa WSL path. Nasa distribution ang mga image at volume. Itinatakda ang CPU at memory sa `.wslconfig` para sa buong WSL. Binubura ng `podbag vm rm` ang distribution at data nito.

## Pag-update {#update-podbag}

Tingnan ang release gamit ang `podbag upgrade --check`. Sinusuri ng `podbag upgrade` ang checksum ng download. Maaaring i-update mula sa settings ang Desktop na na-install gamit ang release package. Sa macOS, magagamit ng tumatakbong VM ang bagong engine sa susunod na boot.

## Mga kailangan sa Linux {#requirements-on-linux}

Kailangan ang Linux 5.12 pataas at cgroup v2. Kailangan ng composefs sa root Linux ang Linux 6.5 pataas at EROFS. Sa rootless mode, tingnan ang `newuidmap` at `newgidmap` sa `uidmap`, pati ang mga saklaw ng subordinate UID at GID. Kailangan ng rootless bridge ang `pasta` mula sa `passt`.

## AppArmor {#apparmor}

Maaaring limitahan ng AppArmor sa Ubuntu 24.04 pataas ang paggawa ng user namespace. Gamitin ang `podbag check --apparmor-profile` para gumawa ng profile para sa executable. Inilalapat ito ng opisyal na installer kapag kailangan. Suriin ang profile kung lilipat ang executable.
