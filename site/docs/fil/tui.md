Tumatakbo ang TUI sa terminal at gumagana sa keyboard o mouse. Para sa Podbag 0.4.0 ang gabay na ito.

## Buksan ang TUI at pumili ng engine {#open}

```sh
podbag tui
```

Gumamit ng terminal na hindi bababa sa 80×24. Tingnan ang napiling engine sa itaas. Makikita rin ang estado ng VM at destinasyon ng `docker` kung available. Nare-refresh ang listahan sa mga event ng engine o kada dalawang segundo kung walang event stream.

- Sa menu ng mga aksyon, piliin ang **Mga setting → Engine → Kumonekta**. Pumili ng Podbag, Docker, Podman, Kiri, Docker context o socket. Ginagamit din ng Desktop ang naka-save na pagpili.
- Pindutin ang `E` para lumipat sa pagitan ng Podbag at Docker. Gamitin ang `podbag tui --engine docker` para sa kasalukuyang session lang.
- Pindutin ang `D` para ituro ang `docker` sa Podbag o ibalik ang dating context. Kumpirmahin ang pagbabago. Susundin pa rin ng shell ang nakatakdang `DOCKER_HOST`.

![Listahan ng volume sa TUI at mga shortcut sa ibaba](/blog/tui-volumes-networks/tui-volumes-fil.png)

## Mga listahan at shortcut {#keys}

| Mga key | Aksyon |
|---|---|
| `1`, `2`, `3`, `4` | Buksan ang mga container, image, volume o network. |
| `Tab`, `Shift+Tab`, `←`, `→` | Lumipat sa ibang listahan. |
| `Alt+←`, `Alt+→` | Balikan o puntahan ang mga binuksang listahan. |
| `↑` o `k`, `↓` o `j` | Pumili ng row. |
| `PgUp`, `PgDn`, `Home` o `g`, `End` o `G` | Gumalaw nang maraming row o lumipat sa simula o dulo. |
| `Enter` o `i` | Suriin ang napiling resource. |
| `/`, `Ctrl+F`, `Ctrl+K` | Maghanap sa listahan. Pindutin ang `Esc` para alisin ang paghahanap. |
| `F5` | I-refresh ang listahan. |
| `a` o `F2` | Buksan ang mga aksyon. Mag-type para mag-filter at pindutin ang `Enter` para pumili. |
| `F6`, `F7`, `F8`, `F9` | Buksan ang Kubernetes, paglipat, tutorial o settings. |
| `b`, `[`, `]` | Ipakita, itago o baguhin ang lapad ng sidebar. |
| `m`, `?`, `q` | I-on o i-off ang mouse, buksan ang tulong o lumabas. |

## Pamahalaan ang mga container at resource {#actions}

| Saan | Mga key at aksyon |
|---|---|
| Mga container | `s` para simulan, `x` para ihinto, `r` para mag-restart, `l` para sa live log at `e` para sa shell. |
| Mga container | Sa engine na may suporta, `p` para i-pause o ituloy at `n` para magpalit ng pangalan. |
| Mga image | Pindutin ang `p` para kunin ang image. |
| Mga volume | Pindutin ang `v` para gumawa ng pinangalanang volume. |
| Listahan ng resource | Pindutin ang `d` o `Delete` para alisin ang napili. Pindutin ang `c` para linisin ang mga hindi ginagamit sa kasalukuyang listahan. Basahin ang kumpirmasyon. |
| Mga detalye at log | Gamitin ang arrow at page key para mag-scroll. Sa log, `f` para sundan o ihinto ang pagsunod sa dulo. Sa mga dialog na may copy, pindutin ang `y`. Bumalik sa listahan gamit ang `Esc`. |

Para gumawa ng bagong container habang gumagamit ng TUI, patakbuhin ang `podbag run` sa ibang terminal o piliin ang **Magpatakbo ng container** sa Desktop. Depende ang mga aksyon sa engine at naka-install na CLI.

## Kunin o i-import ang mga image {#pull}

1. Pindutin ang `p` sa mga image. Gamitin ang `Tab` o `Shift+Tab` para magpalit ng registry o `F2` para maghanap ng serbisyo o host.
2. Pindutin ang `F3` para mag-log in sa pribadong registry. Sa ECR, GAR at ACR, gamitin ang buong host at ang ipinakitang login command. Ilagay ang server para sa sariling registry.
3. Ilagay ang pangalan o buong reference ng image. Kung suportado ang paghahanap sa Docker Hub, piliin ang resulta gamit ang arrow at pumili ng tag. Pindutin ang `Enter` para kunin.
4. Para kumopya mula sa lokal na Docker, piliin ang Podbag at buksan ang pag-import mula sa Docker sa menu ng aksyon. Markahan ang tag gamit ang `Space` at suriin gamit ang `Enter`.

## Kubernetes, paglipat at Training {#tools}

- Pindutin ang `F6` para sa Kubernetes. I-install muna ang `kubectl` sa host. Pumili ng context at namespace at tingnan ang mga Pod, Service, Deployment at PVC. Sa OpenShift, makikita rin ang Route. Maaari kang mag-filter o tumingin ng JSON.
- Pindutin ang `F7` para sa paglipat. Piliin ang pinanggalingang engine o cluster, resource at destinasyon. Suriin ang plano at ang resulta ng pag-verify pagkatapos ng pagkopya.
- Pindutin ang `F8` para sa mga tutorial. I-install ang lokal na `.podbag`, gumawa ng volume, i-edit ang JSON at i-save gamit ang `Ctrl+S`. Suriin ang HTTP response. Maaari ring alisin ang tutorial dito.
- Gamitin ang `podbag lab start <module> --tui` para magbukas ng web Training sa TUI. Pindutin ang `:` para sa practice shell o `o` kung hihilingin ng hakbang na magbukas ng web page. [Training sa TUI](/training/tui/)

## Mga setting at mouse {#settings}

Pindutin ang `F9` para sa engine, wika, theme at pagbukas sa sign-in. Maghanap ng update o magbukas ng host shell o pahina ng proyekto. Sa macOS at Windows, puwedeng tingnan, simulan, ihinto o i-restart ang Podbag VM. Sa macOS, maaari ring itakda ang CPU, memory at idle timeout. Mag-restart agad o ilapat sa susunod na pagbukas.

I-click ang tab o row para pumili. I-double click ang row para sa detalye. Mag-scroll sa listahan at log gamit ang wheel. Puwede ring i-click ang mga shortcut at kumpirmasyon sa ibaba. Para pumili ng teksto sa terminal, i-off ang mouse gamit ang `m` o gamitin ang `podbag tui --no-mouse`.
