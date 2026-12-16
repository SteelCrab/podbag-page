Para sa Podbag 0.6.1 ang gabay na ito. Subukang magpatakbo at magpatigil muna ng isang container.

## Pumili ng interface {#choose}

| Interface | Saan ginagamit | Gamit |
|---|---|---|
| [Desktop (GUI)](/docs/gui/) | Window ng Podbag | Pamahalaan ang mga container gamit ang mga button at form. |
| [Command line (CLI)](/docs/cli/) | Terminal ng system | Magpatakbo ng mga command at gumamit ng script para sa paulit-ulit na gawain. |
| [Terminal UI (TUI)](/docs/tui/) | `podbag tui` | Magpatakbo at pamahalaan ang mga container gamit ang keyboard o mouse. |

Nasa **image** ang mga file na kailangan ng app. Ang **container** ay kapaligirang binubuo mula sa image. Nananatili ang mga file sa **volume** kahit alisin ang container. Sa **network** nag-uusap ang mga container.

## I-install ang Podbag {#install}

- Sa **Linux**, kunin ang package para sa iyong distribution sa [pahina ng pag-install](/#install): `.deb` para sa Debian at Ubuntu, `.rpm` para sa Fedora, o `.pkg.tar.zst` para sa Arch Linux. I-install ang package ng Arch gamit ang `sudo pacman -U <file>`. Sa NixOS, idagdag ang flake ng repository gaya ng nakasaad sa [NixOS](/docs/reference/#nixos). Kailangan ng engine ang Linux 5.12 o mas bago at cgroup v2. Pagkatapos mag-install, patakbuhin ang `podbag check`.
- Sa **macOS**, Apple silicon lang ang sinusuportahan ng Podbag. Kunin ang DMG at ilipat ang app sa Applications. Sa Intel Mac, gamitin ang CLI o Desktop mula sa [Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0). Kung hinarang ang unang pagbukas, piliin ang **Open Anyway** para sa Podbag sa **System Settings → Privacy & Security**. Tumatakbo ang mga container sa Linux virtual machine.
- Eksperimental ang suporta sa **Windows**. Sa PowerShell bilang administrator, patakbuhin ang `wsl --install` at i-restart ang Windows. Kunin ang MSI o executable para sa iyong CPU. Kung pinalitan mo ang pangalan ng executable ng `podbag.exe`, patakbuhin ang `.\podbag.exe --version` mula sa folder nito.

Para sa CLI lang sa Linux o macOS, patakbuhin ang mga command sa ibaba. Kung naka-install ang app, puwede ring idagdag ang `podbag` mula sa **Mga setting → Command sa terminal**.

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

Inihahanda rin ng install script ang Tab completion para sa Bash, Zsh at Fish. Ganoon din ang mga Desktop package sa Linux at ang **Mga setting → Command sa terminal** sa macOS. Para sa ibang shell, patakbuhin ang `podbag completions --help`.

## Patakbuhin ang unang container {#first-container}

Sa **GUI**, buksan ang **Mga container → Magpatakbo ng container**. Ilagay ang `nginx:alpine` bilang image at `podbag-web` bilang pangalan. Iugnay ang host port na `8080` sa port na `80` ng container. Patakbuhin ito at tingnan ang port sa mga detalye. Buksan ang [localhost:8080](http://localhost:8080/) sa browser. Pagkatapos mag-verify, ihinto at alisin ang container.

Sa **CLI**, patakbuhin ang mga command na ito. Sa computer mo lamang maa-access ang port sa halimbawang ito.

```sh
podbag run -d --name podbag-web -p 127.0.0.1:8080:80 nginx:alpine
podbag ps
curl -I http://localhost:8080/
podbag logs podbag-web
```

Kapag nasuri na ang pahina at mga log, ihinto at alisin ang halimbawang container.

```sh
podbag stop podbag-web
podbag rm podbag-web
```

Sa **TUI**, buksan ang `podbag tui` at pindutin ang `R` para buksan ang **Patakbuhin ang container**. Ilagay ang `nginx:alpine` bilang image at `podbag-web` bilang pangalan. Sa **Mga port**, ilagay ang host port na `8080` at ang port na `80` ng container. Bubukas ang bagong container sa mga log nito. Pindutin ang `Esc`, piliin ang `podbag-web`, at pindutin ang `Enter` para sa mga detalye. Pindutin ang `x` upang ihinto, `d` upang alisin, at `?` para sa mga shortcut.

## Tingnan ang parehong resource sa bawat interface {#engine}

Tingnan ang napiling engine sa itaas ng GUI o TUI. Ang `podbag ps` ay kumukuha sa Podbag engine. Kung nakakonekta ang app sa Docker o ibang engine, ang mga resource ng engine na iyon ang makikita. Patakbuhin ang `podbag engine status` para makita ang napiling engine. Patakbuhin ang `podbag info` para makita ang bersyon ng Podbag engine, ang bilang ng container at image, at ang storage.

May sariling destinasyon ang `docker` command. Tingnan ito gamit ang `podbag system docker status`. Nasa [gabay ng CLI](/docs/cli/#docker) ang paglipat at pagbabalik sa dating konteksto. Pinapatakbo ng `podbag compose` ang mga Compose project sa Podbag nang hindi binabago ang destinasyong iyon. Kung walang Docker Compose plugin, ginagamit nito ang mga built-in na Compose command ng Podbag.

## Mga susunod na hakbang {#next}

- Kung ginagamit na ang host port, pumili ng ibang port at buksan ang bagong address.
- Kung agad huminto ang container, tingnan ang estado sa `podbag ps -a` at output sa `podbag logs <pangalan>`.
- Subukan ang [Mga pangunahing kaalaman sa container](/blog/container-basics/). Hiwalay ang workspace ng Training sa mga sarili mong resource.
