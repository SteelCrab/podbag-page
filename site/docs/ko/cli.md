Podbag 0.6.1의 공개 명령을 작업별로 설명합니다. 표의 명령 앞에는 `podbag`을 붙입니다. `<이름>` 같은 표시는 내가 사용하는 이름으로 바꿉니다. 인수와 옵션의 전체 목록은 설치한 버전의 도움말에서 확인합니다.

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## 컨테이너 실행과 관리 {#containers}

| 명령 | 동작 |
|---|---|
| `run`, `create` | 각각 컨테이너를 실행하거나 시작 전 상태로 만듭니다. |
| `start`, `stop`, `restart` | 만들었거나 멈춘 컨테이너를 시작합니다. 실행 중인 컨테이너를 중지하거나 재시작합니다. `start -a`는 출력에 연결합니다. `stop -t`와 `restart -t`는 대기 시간을 지정합니다. |
| `ps`, `inspect`, `logs` | 목록, 설정 JSON, 출력을 봅니다. `ps -a`는 멈춘 항목도 표시합니다. `ps -q`는 ID만 받습니다. `logs -f`는 새 출력을 따라갑니다. |
| `exec` | 실행 중인 컨테이너에 명령을 보냅니다. `-it`로 대화형 셸을 엽니다. `-u`, `-w`, `-e`는 사용자, 경로, 환경 변수를 지정합니다. |
| `stats`, `top` | CPU·메모리·네트워크·디스크 사용량과 현재 프로세스를 봅니다. `stats --no-stream`은 한 번 출력합니다. |
| `pause`, `unpause`, `rename` | 프로세스를 일시 정지하거나 재개합니다. 실행 중에도 컨테이너 이름을 바꿀 수 있습니다. |
| `update` | CPU, 메모리, 스왑, 프로세스 제한, 블록 I/O 가중치, 재시작 정책을 변경합니다. |
| `kill`, `rm` | `kill -s <신호>`는 프로세스에 신호를 보냅니다. `rm`은 컨테이너를 삭제합니다. `rm -v`는 연결된 익명 볼륨도 삭제합니다. |

`run`과 `create`에서 옵션은 이미지 이름 앞에 씁니다.

| 작업 | 옵션 |
|---|---|
| 이름·실행 방식 | `--name`, `-d`, `-i`, `-t`, `--rm`, `--rootfs`. |
| 명령 환경 | `--entrypoint`, `-e`, `-w`, `-u`, `--hostname`. |
| 파일 | `-v`로 볼륨이나 호스트 경로를 연결합니다. `--tmpfs`는 메모리 파일시스템입니다. `--read-only`는 컨테이너의 루트 파일시스템을 읽기 전용으로 엽니다. |
| 리소스와 권한 | `-m`, `--cpus`, `--pids-limit`, `--cap-add`, `--cap-drop`, `--security-opt`, `--privileged`, `--device`, `--device-cgroup-rule`, `--gpus`. 장치와 GPU는 Linux의 root 권한과 필요한 드라이버를 확인합니다. |
| 네트워크 | `-p`, `--network`, `--network-alias`, `--ip`, `--ip6`, `--add-host`, `--dns`, `--dns-search`, `--dns-option`. |
| 재시작과 상태 검사 | `--restart`, `--health-cmd`, `--health-interval`, `--health-timeout`, `--health-retries`, `--health-start-period`, `--health-start-interval`, `--no-healthcheck`. |
| 로그 | `--log-driver`는 `json-file`, `syslog`, `journald`를 선택합니다. `--log-opt`에 전달 방식과 태그를 지정합니다. |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[재시작과 상태 검사](/docs/reference/#how-containers-run) · [리소스 제한과 보안](/docs/reference/#limits-and-security)

## 이미지, 레지스트리, 빌드 {#images}

| 명령 | 동작 |
|---|---|
| `search`, `pull`, `images`, `rmi` | 이미지를 검색하고 받습니다. 로컬 이미지 목록을 보거나 삭제합니다. |
| `login`, `logout`, `tag`, `push` | 레지스트리 계정에 로그인하거나 연결을 해제합니다. 업로드할 이름과 태그를 붙이고 전송합니다. 암호를 입력하거나 `--password-stdin`을 사용합니다. |
| `save`, `load` | 이미지와 레이어를 파일로 저장하고 불러옵니다. `save -o`, `load -i`로 파일을 지정합니다. |
| `image import`, `image history` | 루트 파일시스템 tar를 이미지로 만들거나 이미지의 빌드 기록을 봅니다. `history --no-trunc`는 전체 ID와 명령을 표시합니다. |
| `build` | Dockerfile로 이미지를 만듭니다. `-t`, `-f`, `--build-arg`, `--target`, `--no-cache`, `--pull`, `--label`, `--network`, `--quiet`를 사용할 수 있습니다. |
| `commit`, `diff`, `export` | 컨테이너의 변경을 이미지에 담거나 바뀐 파일을 봅니다. `export -o`는 컨테이너의 파일을 tar로 저장합니다. 연결한 볼륨은 tar에 포함되지 않습니다. |

Dockerfile이 있는 폴더에서 다음 명령을 실행합니다. 로컬 출력이나 OCI 출력, 멀티플랫폼, 빌드 비밀, SSH 전달, 캐시 입출력이 필요하면 Linux의 `build --buildkit`과 해당 옵션을 확인합니다.

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[빌드 및 BuildKit](/docs/reference/#builds) · [레지스트리](/docs/reference/#registries)

## 볼륨과 네트워크 {#storage}

- `volume create`, `volume ls`, `volume inspect`, `volume rm`으로 볼륨을 만듭니다. 목록을 보거나 세부 정보를 확인하고 삭제합니다. `create --driver`와 `--opt`로 NFS나 구성한 볼륨 드라이버를 지정합니다.
- `network create`, `network ls`, `network inspect`, `network rm`으로 브리지 네트워크를 관리합니다. `--subnet`, `--ipv6`, `--subnet6`, `--label`로 구성합니다.
- `network connect`와 `network disconnect`로 보조 브리지에 컨테이너를 연결하거나 해제합니다. `connect`는 별칭과 고정 IP를 받을 수 있습니다. `run --network`를 여러 번 써서 시작할 때 여러 네트워크에 연결할 수도 있습니다.
- `-v podbag-data:/data`는 볼륨을 연결합니다. `-v ./src:/work:ro`는 호스트 폴더를 읽기 전용으로 연결합니다. `-p 127.0.0.1:8080:80/tcp`는 내 컴퓨터에 TCP 포트를 공개합니다. UDP에는 `/udp`를 사용합니다.

[볼륨 드라이버](/docs/reference/#volumes) · [네트워크와 DNS](/docs/reference/#networks)

## Docker CLI, Compose, buildx {#docker}

Linux와 macOS에서 `compose`는 Podbag 소켓으로 Compose 프로젝트를 실행합니다. `docker` 컨텍스트는 바꾸지 않습니다. `docker compose version`이 동작하면 Docker Compose 플러그인을 사용합니다. 그렇지 않으면 내장 명령 `version`, `config`, `build`, `up`, `down`, `ps`, `logs`, `exec`, `run`을 사용합니다. 내장 명령은 필요할 때 Linux 서비스나 macOS VM을 시작합니다. Docker가 설치되어 있어도 내장 명령을 쓰려면 `PODBAG_COMPOSE_PROVIDER=native`를 설정합니다. 한 프로젝트에서는 처음 고른 방식을 계속 사용합니다.

```sh
# compose.yaml이 있는 프로젝트에서 실행합니다.
export PODBAG_COMPOSE_PROVIDER=native
podbag compose config --services
podbag compose up -d --build
podbag compose ps
podbag compose logs
podbag compose down
```

`up -d --build`는 서비스를 Dockerfile로 먼저 빌드합니다. 덮어쓰기 파일은 `-f`, 변수 파일은 `--env-file`, 선택 서비스는 `--profile`로 지정합니다. Docker 플러그인을 반드시 쓰려면 `PODBAG_COMPOSE_PROVIDER=docker`를 설정합니다. 터미널에 붙어서 실행하는 `up`이 그런 경우입니다. Linux에서 플러그인을 쓸 때는 다른 터미널에서 `podbag system service --timeout 0`을 실행하거나 systemd 소켓을 켭니다. macOS에서는 Podbag VM이 소켓을 제공합니다.

`system service`는 Unix 소켓에서 Docker Engine API를 엽니다. `--socket`으로 위치를 지정합니다. 기본 Linux 서비스는 엔진 작업 없이 60초가 지나면 절전하고, 다음 명령이 다시 깨웁니다. 이 시간은 `PODBAG_ENGINE_IDLE`에 초 단위로 지정합니다(`0`은 절전 끄기). `--timeout`을 직접 지정하면 열린 연결이 없는 시간을 기준으로 종료합니다. `--print-units`는 소켓으로 시작할 systemd 유닛을 출력합니다. `--buildkit`은 Linux에서 BuildKit 빌드 경로를 활성화합니다. `system dial-stdio`는 표준 입출력을 Docker API 소켓에 연결합니다.

```sh
podbag system docker status
podbag system docker use
docker ps
podbag system docker restore
```

`system docker use`는 `docker`용 컨텍스트를 Podbag으로 바꿉니다. `restore`로 이전 컨텍스트를 복원합니다. `DOCKER_HOST`를 설정한 셸에서는 그 주소가 우선합니다. 스크립트에서 한 명령의 연결만 바꾸려면 `docker --host <소켓>`을 사용합니다.

파일 복사에는 `docker cp`를 씁니다. 아카이브, Compose, Docker CLI 빌드와 buildx는 사용하려는 기능에 맞는 API 경로와 드라이버를 확인하세요. [Docker 호환 범위](/docs/reference/#docker-api) · [Compose 정보](/docs/reference/#docker-compose) · [buildx 방법](/docs/reference/#buildx)

## 엔진 전환 및 마이그레이션 {#engines}

| 명령 | 동작 |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | 엔진 선택지와 로컬 엔드포인트를 나열합니다. 현재 선택을 확인하거나 GUI와 TUI의 선택을 바꿉니다. |
| `engine list`, `engine inspect`, `engine events` | 엔진의 리소스 목록, 상세 정보, 이벤트를 JSON으로 봅니다. `--target docker`처럼 한 명령에만 엔진을 지정할 수 있습니다. |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | 컨테이너를 시작·중지·재시작·일시 정지·재개합니다. 이름을 바꾸거나 리소스를 제거합니다. 일괄 정리에는 `--force` 확인이 필요합니다. |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | 볼륨을 만들고 컨테이너에서 명령을 실행합니다. 로그, 사용량, 프로세스를 확인합니다. |
| `engine pull`, `engine search` | 선택한 엔진에서 이미지를 받거나 검색합니다. `pull --registry`는 지정한 레지스트리 프리셋으로 이름을 완성합니다. |
| `import list`, `import images` | 원본 엔진의 태그가 있는 이미지를 보거나 선택한 이미지를 복사합니다. |
| `migrate` | `--from`과 `--to`로 엔진을 지정합니다. 이미지, 볼륨, 중지한 컨테이너를 복사합니다. |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## 코딩 작업 샌드박스 {#sandbox}

`sandbox`는 전용 쓰기 작업 공간이 있는 컨테이너에서 명령을 실행합니다. 작업 공간은 폴더의 복사본이나 로컬 Git 저장소의 커밋입니다. 작업마다 샌드박스를 하나씩 만듭니다. `--network`를 추가하지 않으면 샌드박스에는 네트워크가 없습니다. 모든 권한(capability)을 제거합니다. 기본 제한은 CPU 1개, 메모리 1 GiB, 프로세스 256개입니다.

| 명령 | 동작 |
|---|---|
| `sandbox create` | `--workspace`로 폴더를 새 샌드박스의 `/workspace`에 복사합니다. 또는 `--repo`와 `--ref`(기본값 `HEAD`)로 커밋에서 시작합니다. `--name`과 `--image`를 지정합니다. 제한은 `--cpus`, `--memory`, `--pids-limit`으로 바꿉니다. |
| `sandbox branches`, `sandbox list` | 저장소의 현재 브랜치와 로컬 브랜치를 보거나, 샌드박스와 고정된 리비전을 봅니다. 스크립트에서는 `--json`을 붙입니다. |
| `sandbox exec` | 작업 공간에서 명령을 실행합니다. Podbag은 그 명령의 종료 코드를 돌려줍니다. 표준 입력을 전달하려면 `--interactive`를 사용합니다. |
| `sandbox stop`, `sandbox start` | 파일을 유지한 채 샌드박스를 중지하거나 다시 시작합니다. |
| `sandbox patch` | Git 샌드박스에서 추가, 수정, 삭제한 내용을 Git 패치로 표준 출력에 씁니다. |
| `sandbox export`, `sandbox rm` | 작업 공간을 tar 아카이브로 표준 출력에 씁니다. 또는 샌드박스를 제거합니다. 원본 폴더나 저장소는 바뀌지 않습니다. |
| `sandbox mcp` | stdio MCP로 코딩 에이전트에 샌드박스 도구를 제공합니다. 작업 공간 하나는 `--sandbox <이름>`, 저장소에서 작업 공간을 만들게 하려면 `--repo <경로>`를 씁니다. `--check`로 대상을 먼저 검사합니다. |

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox stop agent-tests
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

체크아웃을 바꾸지 않고 브랜치에서 작업하려면 저장소에서 시작합니다.

```sh
podbag sandbox branches --repo .
podbag sandbox create --name agent-git --image node:22 --repo . --ref main
podbag sandbox exec agent-git -- npm test
podbag sandbox patch agent-git > agent-git.patch
podbag sandbox rm agent-git
git apply --check agent-git.patch
```

같은 커밋에서 만든 샌드박스는 동일한 파일을 한 번만 저장합니다. 엔진에는 Git이 필요하며 macOS에서는 Podbag VM이 제공합니다. 폴더 복사본에는 숨김 파일도 들어가므로 비밀 정보는 폴더 밖에 둡니다. [샌드박스 정보](/docs/reference/#coding-task-sandboxes) · [Git 샌드박스와 MCP](/docs/reference/#sandboxes-from-git-commits)

## Swarm {#swarm}

| 명령 | 동작 |
|---|---|
| `swarm init`, `swarm join`, `swarm join-token`, `swarm leave` | 매니저를 만들거나 Docker Engine 또는 Podbag 매니저에 참여합니다. 워커나 매니저 토큰을 보거나 Swarm에서 나갑니다. 매니저는 `leave --force`가 필요합니다. |
| `swarm unlock`, `swarm unlock-key`, `swarm ca`, `swarm update` | 재시작한 매니저의 잠금을 풉니다. 키와 CA를 보거나 교체합니다. 클러스터 설정을 바꿉니다. |
| `service`, `node`, `stack`, `secret`, `config` | 서비스와 그 작업, 노드, 스택, 시크릿, 구성을 관리합니다. 옵션은 `--help`를 붙여 확인합니다. |
| `swarm worker-add` | 신뢰하는 SSH 키와 호스트 키가 있는 Linux 워커를 등록합니다. |

```sh
podbag swarm init
podbag service create --name web --replicas 1 nginx:alpine
podbag service scale web=3
podbag service ls
podbag swarm leave --force
```

호스트 사이의 서비스 네트워크와 인그레스 라우팅 메시에는 root로 실행하는 Linux 노드가 필요합니다. [Swarm 모드](/docs/reference/#swarm-mode)

## Kubernetes, Terraform, 실습, 화면 설정 {#tools}

| 명령 | 동작 |
|---|---|
| `kube status`, `kube create`, `kube reset`, `kube delete` | Desktop과 TUI도 사용하는 로컬 Kind 클러스터를 관리합니다. `create --nodes`로 노드 수를 정합니다. `create --runtime podbag`을 쓰면 Podbag이 파드를 실행합니다(실험 기능). 재설정과 삭제는 클러스터의 워크로드와 데이터를 지웁니다. |
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | `kubectl`로 컨텍스트와 리소스를 조회합니다. 독립 파드, 서비스, 디플로이먼트, 파일시스템 PVC를 복사합니다. `--context`, `--namespace`, `-A`는 해당 조회 명령에서 범위를 고릅니다. |
| `terraform init`, `terraform validate`, `terraform plan` | 현재 폴더나 `--project`로 지정한 폴더에서 Terraform을 실행합니다. `--aws-version`(기본값 `5.0.0`)은 공유하는 읽기 전용 로컬 미러의 AWS 프로바이더 버전을 고릅니다. 프로젝트의 기본 프로바이더 설치 방식을 쓰려면 `--aws-version ''`를 지정합니다. |
| `cri serve` | Linux에서 root로 실행해 kubelet용 CRI Unix 소켓을 제공합니다. 소켓, CNI 설정과 실행 파일 경로, cgroup 드라이버, RuntimeClass 핸들러를 지정할 수 있습니다. |
| `lab list`, `lab install`, `lab start`, `lab remove` | 트레이닝 목록을 동기화하거나 로컬 모듈을 설치합니다. 별도 실습 환경을 열거나 모듈과 진도를 제거합니다. `start --tui`로 지원 모듈의 TUI 트랙을 엽니다. |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | 볼륨과 HTTP 실습을 설치하고 결과를 확인합니다. `run --input`으로 JSON 파일 또는 표준 입력을 읽습니다. `session`은 줄 단위 JSON 작업을 받습니다. |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | 대시보드 설정을 읽고 언어, 테마, TUI 사이드바를 바꿉니다. |
| `settings startup status`, `settings startup enable`, `settings startup disable` | 로그인할 때 Desktop을 여는지 확인하거나 변경합니다. |
| `settings registry list`, `settings registry show`, `settings registry host` | 레지스트리 프리셋 및 계정을 확인합니다. 호스트를 지정할 수 있는 프리셋의 주소를 바꿉니다. |
| `tui` | 터미널 대시보드를 엽니다. `--engine`, `--settings`, `--no-mouse`를 사용할 수 있습니다. |

[로컬 클러스터](/docs/reference/#local-development-cluster) · [Kubernetes](/docs/reference/#kubernetes) · [Terraform](/docs/reference/#terraform-projects) · [TUI 단축키](/ko/docs/tui/#keys)

## 진단, 저장소, 업데이트, VM {#system}

| 명령 | 동작 |
|---|---|
| `info` | 엔진 버전, 상태별 컨테이너 수, 이미지 수, 저장 공간, 시스템 리소스를 봅니다. `info --json`은 Docker 호환 보고서를 출력합니다. |
| `check`, `check-image` | 호스트 실행 요건과 이미지 안 프로그램의 CPU 및 C 라이브러리 호환성을 확인합니다. Linux에서 AppArmor 프로필을 출력하려면 `check --apparmor-profile`을 실행합니다. |
| `completions` | `bash`, `zsh`, `fish`, `powershell` 같은 셸의 Tab 자동 완성 규칙을 출력합니다. |
| `system df`, `system prune`, `system verify` | 디스크 사용량을 봅니다. 미사용 이미지를 정리하거나 파일 해시를 검사합니다. `verify --fix`는 손상된 파일을 사용하는 미사용 이미지를 제거합니다. 그 뒤 이미지를 다시 받습니다. |
| `system compression`, `system compress`, `system decompress` | 자동 압축 정책을 읽거나 끄고 켭니다. 미사용 이미지를 압축하거나 미리 해제합니다. `compression --after`로 유휴 기간을 지정합니다. |
| `system config show`, `system config check`, `system config apply` | `config.toml`을 JSON으로 읽습니다. 표준 입력의 설정을 검사하거나 편집 내용을 검증해 저장합니다. |
| `system registry-proxy`, `system network-settings` | 레지스트리 프록시, 기본 브리지, 내장 DNS 설정을 읽거나 바꿉니다. |
| `upgrade` | 같은 릴리스로 CLI와 설치된 Podbag Desktop을 함께 업데이트합니다. 업데이트가 필요한 구성 요소만 내려받습니다. `--check`는 새 버전만 확인하며 스크립트에서는 `--json`을 붙입니다. `--version`으로 설치할 버전을 고릅니다. |
| `vm start`, `vm stop`, `vm restart`, `vm status` | macOS와 Windows에서 Linux 환경을 제어합니다. `status --json`은 기계가 읽을 수 있는 상태를 출력합니다. Windows의 Podbag WSL 배포판은 60초 동안 유휴 상태면 절전하고, 다음 엔진 명령이 다시 시작합니다. |
| `vm logs`, `vm resources`, `vm set` (macOS) | VM 콘솔을 읽고 CPU, 메모리, 유휴 종료 시간, 공유 경로를 확인하거나 설정합니다. |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | 동기화 공유를 조회, 추가, 즉시 동기화 또는 제거합니다. |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | VM 디스크를 확인하고 늘리거나 이동합니다. |
| `vm rm` (Windows) | Podbag의 WSL 배포판과 그 안의 데이터를 삭제합니다. |

[압축과 저장 방식](/docs/reference/#images) · [macOS VM](/docs/reference/#macos) · [Windows WSL](/docs/reference/#windows-experimental) · [업데이트](/docs/reference/#update-podbag)
