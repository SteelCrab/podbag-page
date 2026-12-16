Pamahalaan ang mga container, image, volume, network, Git sandbox, proyekto ng Terraform at Kubernetes sa Podbag Desktop. Para sa Podbag 0.6.1 ang gabay na ito.

![Listahan ng mga container, engine at sidebar sa Podbag Desktop](/home/desktop-fil-light.png)

## Window at engine {#workspace}

- Buksan ang mga pahina sa sidebar. Bawat listahan ay may paghahanap at refresh. Gamitin ang mga button na pabalik at pasulong sa toolbar para sa kasaysayan. Pindutin ang `Command+K` sa macOS o `Ctrl+K` sa Linux at Windows para pumunta sa paghahanap.
- I-drag ang gilid ng sidebar para baguhin ang lapad. I-double click ito para ibalik ang dating lapad. Ipakita o itago ang sidebar gamit ang toolbar, `Control+Command+S` sa macOS, o `Ctrl+B` sa Linux at Windows.
- Sa **Mga setting → Engine**, piliin ang Podbag, Docker, Podman, Kiri, Docker context o socket. Ginagamit din ng TUI ang napiling engine. Depende sa engine ang mga available na aksyon.
- Sa tray o menu bar ng macOS, buksan ang window at tingnan ang estado ng engine at bilang ng tumatakbong container. Sa macOS, puwede rin nitong simulan o ihinto ang VM. Titigil ang pagkuha ng impormasyon kapag isinara ang window. Piliin ang opsyong lumabas para isara ang app. Nasa status bar ang bersyon, update at command sa terminal. Buksan ang settings gamit ang `Command+,` o `Ctrl+,`.
- Sa macOS, namamatay ang VM kapag idle ito. Ipapakita ng sidebar, tray at status bar ang **Sleep mode**. Sisimulan muli ng susunod na container command ang VM. Puwede mo ring piliin ang **Simulan ang VM**.

## Patakbuhin at pamahalaan ang mga container {#containers}

1. Buksan ang **Mga container → Magpatakbo ng container**. Maaari ring gamitin ang button na pangpatakbo sa isang image sa **Mga image**.
2. Ilagay ang reference gaya ng `nginx:alpine`. Magtakda ng pangalan at TCP o UDP port kung kailangan. Iwang blangko ang host port para ang engine ang pumili.
3. Sa **Iba pang opsyon**, ilagay ang environment variable, command, patakaran sa pag-restart, o awtomatikong pag-alis sa pag-exit. I-mount ang pinangalanang volume o buong host path sa path sa container. Piliin ang read-only kung kailangan.
4. Patakbuhin ang container. Kung wala ang image, kukunin muna ito ng app. Pagkatapos, bubuksan ang mga detalye at log.

Mula sa listahan, simulan, ihinto, i-restart o alisin ang container. Maaaring i-pause, ituloy, palitan ang pangalan, o tingnan ang paggamit at mga proseso kung sinusuportahan ng engine. Buksan ang detalye para sa mga live na log, configuration at port. Sa port view, buksan ang pahina sa browser. Ang **Buksan ang shell** ay nagpapatakbo ng `sh` sa container. Suriin ang engine at mga resource bago maglinis nang maramihan.

## Mga image at registry {#images}

- Buksan ang **Mga image → Kunin ang image**. Ang shortcut ay `Command+Shift+P` o `Ctrl+Shift+P`. Sa engine na may suporta sa paghahanap sa Docker Hub, pumili ng resulta at tag. Maglagay ng buong reference gaya ng `ghcr.io/owner/app:1` o pumili ng registry preset.
- Sa **Mag-log in**, ilagay ang username at password o token. Para sa ECR, Google Artifact Registry at ACR, gamitin ang ipinakitang cloud login command. Sa sarili mong registry, ilagay ang server at port kung kailangan.
- Kapag Podbag ang engine, gamitin ang **Mag-import mula sa Docker** para kumopya ng mga napiling tagged image mula sa lokal na Docker.
- Isang beses lang lumalabas ang bawat image sa **Mga image**. Nasa magkahiwalay na column ang mga pangalan ng repository at mga tag. Hinahanap ng search ang mga pangalan, tag, image ID at digest.
- Buksan ang image para makita ang mga detalye, laki at compression. Maaari itong gamitin sa pagpapatakbo ng container o alisin. Nasa **Mga setting → Engine** ang awtomatikong compression.
- Sa Podbag, buksan ang image at piliin ang **Mga file**. Pumili ng file para makita ang laki nito, ang mga image na may kapareho nito, at ang layer na nagdagdag nito. Piliin ang **Mga layer** para makita kung aling mga file ang idinagdag o binago ng bawat layer.
- I-install ang Trivy. Sa detalye ng image, gamitin ang **Seguridad → I-scan ang image** para makita ang mga package at kahinaan. Kailangan ng network sa unang scan at sa pag-update ng database. [Detalye ng pag-scan](/docs/reference/#image-security-analysis)

## Mga volume at network {#storage}

- Sa **Mga volume → Gumawa ng volume**, ilagay ang pangalan. Suriin ang detalye o alisin ang volume sa listahan. Tingnan muna kung aling container ang gumagamit nito bago ito alisin.
- Sa **Mga network**, tingnan ang mga pangalan, driver at koneksyon. Maaaring alisin ang hindi ginagamit na network.
- Sa **Mga setting → Network**, itakda ang default bridge at built-in DNS ng Podbag. [Mga setting ng network](/docs/reference/#desktop-network-settings)

## Mga Git sandbox at Terraform {#projects}

Piliin ang lokal na Podbag engine para magamit ang mga pahinang ito.

1. Buksan ang **Mga Git sandbox** at piliin ang **Bagong sandbox**. Pumili ng lokal na repository gamit ang **Mag-browse…** at pumili ng branch, o maglagay ng commit o ibang Git ref. Sa **Mga opsyon**, itakda ang pangalan ng workspace o ang runtime image. Pagkatapos, piliin ang **Gumawa ng sandbox**. Sa repository na wala pang commit, piliin ang **Gumawa ng unang commit at sandbox**.
2. Pumili ng workspace para buksan ang shell nito sa `/workspace`, palitan ang pangalan nito, o piliin ang **I-save ang Git patch** para i-export ang mga pagbabago mo. Isang beses lang iniimbak ang magkakaparehong file ng mga workspace mula sa iisang commit. Hiwalay ang mga pagbabago ng bawat workspace. Ipinapakita ulit ng **Mabilis na gabay** ang mga hakbang.
3. Para ikonekta ang coding agent, pumili ng workspace at piliin ang **Kopyahin ang mga setting ng MCP**. Para makagawa ang agent ng mga workspace sa isang repository, piliin ang **Kopyahin ang mga setting ng MCP ng repository** sa ilalim ng **Bagong sandbox**. I-paste ang entry sa mga setting ng MCP server ng agent at i-reload ang mga ito. [Detalye ng Git sandbox](/docs/reference/#sandboxes-from-git-commits)

Buksan ang **Terraform** para patakbuhin ang `init`, `validate` o `plan` sa isang proyekto. Ilagay ang absolute path ng folder ng proyekto at ang bersyon ng AWS provider. Iisang read-only na lokal na provider mirror ang ginagamit ng mga proyektong pareho ang bersyon. Pagkatapos ng `init`, ikinukumpara ng isang card ang kabuuang laki ng mga file ng proyekto sa paggamit ng disk ng mirror. Iwang blangko ang bersyon para gamitin ang karaniwang pag-install ng provider ng proyekto. [Detalye ng Terraform](/docs/reference/#terraform-projects)

## Kubernetes at paglipat {#kubernetes}

1. I-install ang `kubectl` sa host. Buksan ang **Kubernetes** para makita ang **Mga cluster**: ang lokal na cluster at ang mga context sa iyong kubeconfig. Ipinapakita ng **Estado** ang **Nakakonekta** o **Hindi maabot**.
2. Pumili ng cluster at namespace. Tingnan ang mga Pod, Service, Deployment o PVC. Buksan ang JSON ng isang resource. May mga Route rin sa OpenShift. Piliin ang **Kubernetes** sa sidebar para bumalik sa listahan ng cluster.
3. Piliin ang **Magdagdag ng cluster** para buksan ang **I-install ang lokal na Kubernetes**. Kasama na ang Kind sa mga Desktop package. Sa macOS, i-install din ang Docker CLI. Piliin ang engine, bersyon ng Kubernetes at bilang ng node, at piliin ang **Gumawa ng cluster**. Puwede mong isara ang dialog habang ginagawa ang cluster. [Mga kailangan sa bawat platform](/docs/reference/#local-development-cluster)
4. Kapag may lokal na cluster, **Pamahalaan ang lokal na cluster** ang nakasulat sa button. Binubura ng pag-reset o pag-alis ang mga workload at data ng cluster.

Sa **Runtime ng pod**, containerd ang default. Sa **Podbag (eksperimental)**, pinapatakbo ng Podbag ang mga pod gamit ang `podbag cri serve`. Kailangan nito ang Podbag VM sa macOS o rootful na Podbag engine sa Linux. Dina-download ng bawat paggawa ang mga system image (mga 560 MB).

Sa **Ilipat**, piliin ang engine o Kubernetes. Piliin ang pinagmulan, resource at destinasyon. Pagkatapos kopyahin, tingnan ang resulta ng pag-verify. Maaaring kopyahin ang mga image, volume at nakahintong container sa pagitan ng engine. Maaaring kopyahin ang standalone Pod, Service, Deployment at filesystem PVC sa pagitan ng cluster. Suriin kung may resource na kapangalan sa destinasyon. [Mga limitasyon sa paglipat](/docs/reference/#migrate-between-engines-or-kubernetes-clusters)

## Training, mga modelo at extension {#tools}

- Sa **Training**, pumili ng pagsasanay. Nasa hiwalay na workspace ang mga container at volume nito. Sundin ang hakbang at tingnan ang resulta. [Training sa Desktop](/training/gui/)
- Maghanap sa **Training** gamit ang pamagat ng module, pangalan ng hakbang, o command gaya ng `podbag logs`. Habang may session, ipinapakita ng sidebar ang **Ginagawa** sa tabi ng **Training**. Nasa ilalim nito ang **Mga practice container** at **Mga practice volume**.
- Para sa **Mga modelo**, i-install ang Ollama at piliin ang **Simulan ang runner**. Ilagay ang pangalan ng modelo at i-download ito. Gumamit ng form para bumuo ng teksto. I-unload ang modelo para palayain ang memory. Kapag itinigil ang runner, matatapos din ang kasalukuyang trabaho. [Mga lokal na modelo](/docs/reference/#local-models)
- Sa **Mga extension → I-install ang manifest**, pumili ng Podbag JSON. Maaaring i-enable, i-disable o alisin ang extension. Kailangan ng hiwalay na pahintulot para makita ng extension ang bilang ng mga resource. [Halimbawa ng manifest](/docs/reference/#desktop-extensions)

## Mga setting, update at Docker CLI {#settings}

| Setting | Aksyon |
|---|---|
| Hitsura at wika | Piliin ang light, dark o system theme. Palitan ang wika. |
| Pagbukas at mga notification | Simulan sa pag-sign in. Ipakita o itago ang karaniwang notification. Laging ipinapakita ang mga error. |
| Configuration ng engine | Basahin at i-edit ang lokal na `config.toml`. Suriin ang draft o ilapat ito pagkatapos ng pagsusuri. |
| Registry proxy | Itakda kung saan ipinapasa ang mga request sa registry. [Detalye ng proxy](/docs/reference/#registry-proxies) |
| Linux VM | Sa macOS, simulan, ihinto o i-restart ang VM. Itakda ang CPU, memory, idle time, share at disk. Pagkatapos mamatay dahil sa idle, **Sleep mode** ang estado. Nagtatanong muna ang Desktop bago ihinto o i-restart ang VM na maaaring may tumatakbong container. Sa Windows, tingnan, simulan o ihinto ang WSL. [Detalye ng VM](/docs/reference/#macos) |
| Mga naka-sync na folder | Sa macOS, ipares ang mga folder ng host at VM. Magdagdag ng folder o i-sync ito agad. [Detalye ng sync](/docs/reference/#synchronized-shares) |
| Tungkol dito at mga update | Tingnan ang bersyon ng app at CLI. Kapag may mas bagong bersyon, may lalabas na button ng update sa status bar. Maaaring i-update mula sa settings ang app na naka-install mula sa release package. Sa Arch Linux, i-install ang bagong package gamit ang `pacman -U`. |
| Command sa terminal | Gamitin sa terminal ang kasamang `podbag`. Makikita rin ang path ng hiwalay na CLI. |
| Docker command | Gamitin ang status bar o settings para ituro ang `docker` sa Podbag o bumalik sa dating context. Susundin ng shell ang `DOCKER_HOST` kung nakatakda ito. |

Maghanap sa settings gamit ang pangalan o kaugnay na salita. Kung pumalya ang aksyon, basahin ang error at tingnan ang estado ng engine.
