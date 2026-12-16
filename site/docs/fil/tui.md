Tumatakbo ang TUI sa terminal at gumagana sa keyboard o mouse. Para sa Podbag 0.6.1 ang gabay na ito.

## Buksan ang TUI at pumili ng engine {#open}

```sh
podbag tui
```

Gumamit ng terminal na hindi bababa sa 80×24. Tingnan ang napiling engine sa itaas. Makikita rin ang estado ng VM at destinasyon ng `docker` kung available. Nare-refresh ang listahan sa mga event ng engine o kada dalawang segundo kung walang event stream. Sa malapad na terminal, makikita sa tabi ng listahan ang bilang ng mga resource at ang detalye ng napiling object.

- Sa menu ng mga aksyon, piliin ang **Mga setting → Engine → Kumonekta**. Pumili ng Podbag, Docker, Podman, Kiri, Docker context o socket. Ginagamit din ng Desktop ang naka-save na pagpili.
- Pindutin ang `E` para lumipat sa pagitan ng Podbag at Docker. Gamitin ang `podbag tui --engine docker` para sa kasalukuyang session lang.
- Pindutin ang `D` para ituro ang `docker` sa Podbag o ibalik ang dating context. Kumpirmahin ang pagbabago. Susundin pa rin ng shell ang nakatakdang `DOCKER_HOST`.

![Listahan ng image sa TUI kasama ang mga aksyon, tag at laki ng napiling image](/blog/tui-images/tui-images-fil.png)

## Mga listahan at shortcut {#keys}

| Mga key | Aksyon |
|---|---|
| `1`, `2`, `3`, `4` | Buksan ang mga container, image, volume o network. |
| `Tab`, `Shift+Tab`, `←`, `→` | Lumipat sa ibang listahan. |
| `Alt+←`, `Alt+→` | Balikan ang mga binuksang listahan, detalye, log, resource ng Kubernetes at module ng Training. |
| `↑` o `k`, `↓` o `j` | Pumili ng row. |
| `PgUp`, `PgDn`, `Home` o `g`, `End` o `G` | Gumalaw nang maraming row o lumipat sa simula o dulo. |
| `Enter` o `i` | Suriin ang napiling resource. |
| `/`, `Ctrl+F`, `Ctrl+K` | Maghanap sa listahan. Pindutin ang `Esc` para alisin ang paghahanap. |
| `F5` | I-refresh ang listahan. |
| `a` o `F2` | Buksan ang mga aksyon. Mag-type para mag-filter at pindutin ang `Enter` para pumili. |
| `R` | Buksan ang **Patakbuhin ang container**. |
| `F6`, `F7`, `F8`, `F9` | Buksan ang Kubernetes, paglipat, tutorial o settings. |
| `F10`, `F11`, `F12` | Buksan ang mga modelo, extension o builder. |
| `W`, `T` | Sa lokal na Podbag engine, buksan ang mga Git sandbox o Terraform. |
| `V` | Simulan o ihinto ang lokal na Podbag VM. Magtatanong muna bago ihinto. |
| `N` | Basahin ang huling 50 resulta ng gawain. |
| `b`, `[`, `]` | Ipakita, itago o baguhin ang lapad ng sidebar. |
| `m`, `?`, `q` | I-on o i-off ang mouse, buksan ang tulong o lumabas. |

## Patakbuhin at pamahalaan ang mga container {#actions}

Pindutin ang `R` para buksan ang **Patakbuhin ang container**. Sa mga image, nagsisimula ang form sa napiling image. Itakda ang pangalan, port, environment variable, volume, command, patakaran sa pag-restart, at pag-alis kapag huminto. Kung wala ang image, kukunin muna ito. Bubukas ang bagong container sa mga log nito.

| Saan | Mga key at aksyon |
|---|---|
| Mga container | `s` para simulan, `x` para ihinto, `r` para mag-restart, at `l` para sa live log. `e` para sa shell sa terminal na ito, at `t` para sa shell sa bagong terminal window. |
| Mga container | Sa engine na may suporta, `p` para i-pause o ituloy at `n` para magpalit ng pangalan. |
| Mga image | `p` para kunin ang image. `R` para patakbuhin ang napiling image. `I` para makita ang mga tag, file at layer nito. `S` para i-scan ito gamit ang Trivy. Sa Podbag, `M` para mag-import ng image mula sa Docker. |
| Mga volume | Pindutin ang `v` para gumawa ng pinangalanang volume. |
| Listahan ng resource | Pindutin ang `d` o `Delete` para alisin ang napili. Pindutin ang `c` para linisin ang mga hindi ginagamit sa kasalukuyang listahan. Basahin ang kumpirmasyon. |
| Mga detalye at log | Gamitin ang arrow at page key para mag-scroll. Sa log, `f` para sundan o ihinto ang pagsunod sa dulo, at `w` para i-wrap ang mahahabang linya. Sa mga dialog na may copy, pindutin ang `y`. Bumalik sa listahan gamit ang `Esc`. |

Depende ang mga aksyon sa engine at naka-install na CLI.

## Kunin o i-import ang mga image {#pull}

1. Pindutin ang `p` sa mga image. Gamitin ang `Tab` o `Shift+Tab` para magpalit ng registry o `F2` para maghanap ng serbisyo o host.
2. Pindutin ang `F3` para mag-log in sa pribadong registry. Sa ECR, GAR at ACR, gamitin ang buong host at ang ipinakitang login command. Ilagay ang server para sa sariling registry.
3. Ilagay ang pangalan o buong reference ng image. Kung suportado ang paghahanap sa Docker Hub, piliin ang resulta gamit ang arrow at pumili ng tag. Pindutin ang `Enter` para kunin.
4. Para kumopya mula sa lokal na Docker, piliin ang Podbag at pindutin ang `M` sa mga image. Markahan ang tag gamit ang `Space` at suriin gamit ang `Enter`.

## Kubernetes, paglipat, mga sandbox at Training {#tools}

- Pindutin ang `F6` para sa Kubernetes. Piliin ang **I-install ang lokal na Kubernetes** o **Pamahalaan ang lokal na cluster** para gumawa, mag-reset o mag-alis ng lokal na Kind cluster. Piliin ang bersyon ng Kubernetes, bilang ng node, at runtime ng pod. Tuloy ang gawain kahit umalis ka sa screen ng progreso.
- Piliin ang **Mga resource ng Kubernetes** para tingnan ang isang cluster. I-install muna ang `kubectl` sa host. Pumili ng context at namespace at tingnan ang mga Pod, Service, Deployment at PVC. Sa OpenShift, buksan o suriin ang mga Route. Maaari kang mag-filter o tumingin ng JSON.
- Pindutin ang `F7` para sa paglipat. Piliin ang pinanggalingang engine o cluster, resource at destinasyon. Suriin ang plano at ang resulta ng pag-verify pagkatapos ng pagkopya.
- Sa lokal na Podbag engine, pindutin ang `W` para sa **Mga Git sandbox**. Pumili ng branch ng kasalukuyang repository para gumawa ng sandbox na may iminungkahing pangalan, o gamitin ang **Mga opsyon** para magtakda ng pangalan o runtime image. Pumili ng workspace para magbukas ng shell sa `/workspace`, mag-save ng Git patch, o ipakita ang **Utos ng MCP server** para sa coding agent. [Detalye ng Git sandbox](/docs/reference/#sandboxes-from-git-commits)
- Sa lokal na Podbag engine, pindutin ang `T` o piliin ang **Mga aksyon → Terraform**. Ilagay ang directory ng proyekto at ang bersyon ng AWS provider, saka patakbuhin ang `init`, `validate` o `plan`. Burahin ang bersyon para gamitin ang karaniwang pag-install ng provider ng proyekto. [Detalye ng Terraform](/docs/reference/#terraform-projects)
- Pindutin ang `F8` para sa mga tutorial. Tingnan at hanapin ang mga module ng Training, at buksan ang gabay o simulan ang practice nito sa CLI o TUI. Maaari ka ring mag-install ng lokal na `.podbag` na aralin.
- Gamitin ang `podbag lab start <module> --tui` para magbukas ng web Training sa TUI. Pindutin ang `:` para sa practice shell o `o` kung hihilingin ng hakbang na magbukas ng web page. [Training sa TUI](/training/tui/)
- Pindutin ang `F10` para sa mga modelo gamit ang lokal na Ollama runner, `F11` para sa mga extension, at `F12` para sa mga Buildx builder.

## Mga setting at mouse {#settings}

Pindutin ang `F9`, o magsimula gamit ang `podbag tui --settings`. Mag-type ng pangalan ng setting para hanapin ito. Baguhin ang engine, wika, theme at pagbukas sa sign-in. Maghanap ng update, pamahalaan ang `podbag` command sa terminal, simulan ang system tray, o magbukas ng bagong terminal window. Sa macOS at Windows, puwedeng tingnan, simulan, ihinto o i-restart ang Podbag VM. Sa macOS, maaari ring itakda ang CPU, memory, idle timeout, disk at mga shared folder. Mag-restart agad o ilapat sa susunod na pagbukas.

I-click ang tab, row at mga button ng dashboard para pumili. I-double click ang row para sa detalye. Sa menu na may paghahanap, i-click ang row at pagkatapos ang **Enter**. Mag-scroll sa listahan at log gamit ang wheel. Puwede ring i-click ang mga shortcut at kumpirmasyon sa ibaba. Para pumili ng teksto sa terminal, i-off ang mouse gamit ang `m` o gamitin ang `podbag tui --no-mouse`.
