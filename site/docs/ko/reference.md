Podbag 0.5.0의 엔진 설정과 호환 범위를 정리합니다. API별 지원 항목과 전체 예제는 [영어 원문](https://podbag.dev/docs/reference/)에서 확인합니다.

## 명령 찾기 {#commands}

[CLI 가이드](/docs/cli/)에는 공개 명령과 주요 옵션이 있습니다. 설치한 버전의 인수는 `podbag <명령> --help`로 확인합니다. macOS와 Windows의 VM 명령은 `podbag vm --help`에 표시됩니다.

## 코딩 작업 샌드박스 {#coding-task-sandboxes}

`podbag sandbox create --name <이름> --image <이미지> --workspace <폴더>`는 폴더를 새 컨테이너의 `/workspace`로 복사합니다. 작업마다 샌드박스를 하나씩 만듭니다. `podbag sandbox exec <이름> -- <명령>`은 그 안에서 명령을 실행하고 종료 코드를 돌려줍니다. `--network`를 추가하지 않으면 샌드박스에는 네트워크가 없습니다. 기본으로 모든 권한(capability)을 제거하고 CPU 1개, 메모리 1 GiB, 프로세스 256개를 받습니다. 복사본에는 숨김 파일도 들어가므로 비밀 정보는 폴더 밖에 둡니다. `sandbox stop`은 파일을 유지합니다. `sandbox export`는 파일을 tar 아카이브로 씁니다. `sandbox rm`은 샌드박스를 제거합니다. 원본 폴더는 바뀌지 않습니다.

## 컨테이너 실행 방식 {#how-containers-run}

첫 컨테이너를 실행하면 사용자별 keeper가 로그와 종료를 관리합니다. 마지막 컨테이너가 끝난 뒤 기본 10초 후 keeper도 끝납니다. 컨테이너는 Linux 네임스페이스로 격리됩니다. 일반 사용자로 실행할 때는 사용자 네임스페이스도 필요합니다.

`--restart`에는 `no`, `always`, `unless-stopped`, `on-failure[:최대횟수]`를 지정할 수 있습니다. 상태 검사는 `--health-cmd`와 간격, 시간 제한, 재시도 옵션으로 설정합니다. `--no-healthcheck`는 이미지의 기본 검사도 끕니다. 종료 정책과 상태 검사는 별개입니다.

로컬 로그는 `podbag logs`로 확인합니다. `--log-driver=syslog`나 `--log-driver=journald`로 새 로그를 전달해도 로컬 사본은 유지됩니다. 수신지는 엔진이 실행되는 호스트 또는 VM에서 접근할 수 있어야 합니다.

## 이미지 저장과 압축 {#images}

같은 내용의 파일은 한 번 저장해 여러 이미지가 공유합니다. 지원되는 root Linux 엔진에서는 EROFS와 composefs로 이미지 파일을 노출합니다. 다른 경우에는 하드 링크 트리를 사용할 수 있습니다. `podbag system verify`로 저장 파일의 해시를 검사합니다.

자동 압축은 기본으로 꺼져 있습니다. `podbag system compression idle --after 7d`로 켭니다. 컨테이너가 참조하는 이미지는 압축 대상에서 제외합니다. `podbag system compress`로 압축하고 `podbag system decompress <이미지>`로 다음 실행 전에 풀 수 있습니다. 압축 이미지에서 처음 컨테이너를 만들 때는 압축 해제 시간이 추가됩니다.

## 레지스트리 {#registries}

`podbag login <호스트>`와 `podbag logout <호스트>`는 Docker CLI와 레지스트리 자격 증명을 공유합니다. 비밀번호나 토큰을 입력할 때는 `--password-stdin`을 쓸 수 있습니다. 다운로드는 `pull`을 사용합니다. 업로드하려면 목표 레지스트리가 포함된 이름으로 `tag`를 지정한 뒤 `push`를 실행합니다.

### 레지스트리 프록시 {#registry-proxies}

Linux 또는 macOS의 로컬 Podbag 엔진에서 **설정 → 레지스트리 프록시**를 엽니다. 엔진 환경을 사용하거나, 직접 연결하거나, HTTP(S) 프록시를 지정합니다. 주소에는 자격 증명을 넣지 않습니다. macOS에서는 VM에서 프록시에 접근할 수 있어야 합니다. 컨테이너 내부의 응용 프로그램과 BuildKit에는 별도의 프록시 설정을 적용합니다.

## 이미지 빌드 {#builds}

`podbag build -t app:1 .`은 현재 폴더의 Dockerfile을 빌드합니다. `.dockerignore`로 입력 파일을 제외합니다. `--target`으로 단계를 선택하고 `--no-cache`로 캐시를 건너뜁니다. Linux에서 `--buildkit`을 더하면 멀티플랫폼, OCI 또는 로컬 출력, 빌드 비밀, SSH 전달과 외부 캐시를 사용할 수 있습니다. `commit`은 컨테이너 변경을 이미지에 담고 `export`는 컨테이너 파일을 tar로 저장합니다.

## 진단 {#checks}

`podbag info`는 엔진 버전, 상태별 컨테이너 수, 이미지 수, 저장 공간, 시스템 리소스를 보여 줍니다. `podbag info --json`은 같은 보고서를 Docker API의 `GET /info` 형식으로 출력합니다. `podbag check`는 현재 시스템이 컨테이너를 실행할 수 있는지 확인합니다. `podbag check-image <이미지>`는 CPU나 C 라이브러리가 맞지 않는 프로그램을 찾습니다. 파일 손상이 확인되면 사용하는 컨테이너를 먼저 확인합니다. `system verify --fix`로 손상 파일을 쓰는 미사용 이미지를 제거한 다음 다시 받거나 불러옵니다.

## 볼륨과 드라이버 {#volumes}

`-v 이름:/경로`는 이름 있는 볼륨을, `-v ./폴더:/경로:ro`는 읽기 전용 호스트 폴더를 연결합니다. `-v /경로`는 익명 볼륨을 만들고 `--tmpfs`는 메모리 파일시스템을 연결합니다. 빈 로컬 볼륨에 이미지 파일을 복사하는 동작은 `nocopy`로 끕니다. 중지된 컨테이너가 참조하는 볼륨도 삭제할 수 없습니다.

root Linux에서 커널 NFS 클라이언트를 사용할 수 있으면 `volume create --opt type=nfs`로 NFS 볼륨을 만들 수 있습니다. 신뢰하는 Docker v1 볼륨 드라이버를 Unix 소켓으로 구성하고 `volume create --driver`로 선택할 수도 있습니다.

## 리소스 제한과 보안 {#limits-and-security}

`--memory`, `--cpus`, `--pids-limit`은 Linux cgroup으로 제한을 적용합니다. 일반 사용자 모드에서는 systemd 사용자 세션의 cgroup 위임이 필요합니다. `--read-only`, `--cap-drop`, `--security-opt no-new-privileges`로 권한을 줄일 수 있습니다. `--privileged`는 격리를 완화하므로 필요한 컨테이너에만 사용합니다. 장치와 GPU 기능에는 Linux root 권한과 호환 드라이버가 필요합니다. `--device-cgroup-rule 'c 189:* rmw'`는 유형과 번호로 장치를 허용합니다. 나중에 연결하는 USB 장치가 한 예입니다. 이 옵션은 root로 실행하는 Linux 엔진이 필요합니다.

## 실행 중인 컨테이너 확인과 변경 {#watch-and-change-containers}

`stats`에서 CPU, 메모리, 네트워크, 디스크를 보고 `top`에서 프로세스를 봅니다. `pause`와 `unpause`는 프로세스를 정지하거나 재개합니다. `rename`으로 이름을 바꿀 수 있습니다. `update`는 지원하는 리소스 제한과 재시작 정책을 바꿉니다.

## 네트워크 {#networks}

기본 브리지, `host`, `none`, 이름 있는 브리지를 선택할 수 있습니다. 같은 브리지의 피어는 이름과 별칭으로 찾을 수 있습니다. `-p`로 TCP 또는 UDP 포트를 게시합니다. 내 컴퓨터에서만 열려면 호스트 IP를 `127.0.0.1`로 지정합니다. `--add-host`, `--dns`, `--dns-search`로 이름 해석을 설정할 수 있습니다. `host-gateway`는 호스트 게이트웨이를 가리킵니다.

### 데스크톱 네트워크 설정 {#desktop-network-settings}

로컬 Podbag의 **설정 → 네트워크**에서 기본 IPv4 및 IPv6 서브넷과 내장 DNS를 정합니다. 새 서브넷 설정은 기본 브리지가 처음 만들어질 때 적용합니다. 기존 네트워크의 주소는 그대로 유지됩니다. DNS 필터는 A 또는 AAAA 질의를 걸러 냅니다. 설정은 해당 컨테이너의 다음 시작부터 적용됩니다. 명시적으로 지정한 DNS 서버는 내장 DNS를 거치지 않습니다.

## Docker Engine API와 Compose {#docker-api}

`podbag system service`는 Unix 소켓에서 Docker Engine API 1.47을 제공합니다. 1.24 이상의 클라이언트와 호환되는 경로를 지원합니다. 연결이 없으면 기본 60초 후 서비스만 종료됩니다. `--timeout 0`은 유휴 종료를 끕니다. `podbag system docker use`로 Docker 컨텍스트를 바꾸고 `podbag system docker restore`로 복원합니다. `DOCKER_HOST`가 우선합니다. Windows의 WSL 엔진에는 Windows Docker CLI가 소켓으로 연결할 수 없습니다.

Linux와 macOS에서 `podbag compose`는 Docker 컨텍스트를 바꾸지 않고 Podbag 소켓으로 Docker Compose를 실행합니다. 먼저 Docker CLI와 Compose 플러그인을 설치합니다. `up`, `down`, `ps`, `logs`, `exec`, `run`, `build`가 동작하며 프로젝트의 네트워크, 볼륨, 상태 검사, 재시작 정책도 적용됩니다. 파일 복사는 `docker cp`를 사용합니다. Docker 플러그인, 호스트 PID 모드, 포트 범위는 제한됩니다. 배포 전 실제 Compose 파일의 기능을 확인합니다.

### buildx {#buildx}

`docker-container` 드라이버로 BuildKit을 실행하고 `--load`로 결과를 로컬 엔진에 넣을 수 있습니다. Linux에서 관리형 BuildKit을 쓸 때는 `podbag system service --buildkit`로 서비스 경로를 엽니다. 빌드 방식에 따라 지원하는 캐시, 출력과 플랫폼이 달라집니다.

## GUI와 TUI에서 엔진 선택 {#tui-and-gui}

GUI와 TUI는 Docker API 클라이언트입니다. Podbag, Docker, Podman, Kiri, Docker 컨텍스트, 사용자 지정 소켓에 연결합니다. `DOCKER_HOST`, 현재 컨텍스트와 엔진의 상태에 따라 연결이 달라질 수 있습니다. 작업에 앞서 대상 엔진을 확인합니다. [GUI 가이드](/docs/gui/) · [TUI 가이드](/docs/tui/)

### 엔진과 Kubernetes 클러스터 사이의 마이그레이션 {#migrate-between-engines-or-kubernetes-clusters}

엔진 사이에 태그가 있는 이미지, 로컬 볼륨, 중지된 컨테이너를 복사합니다. 대상에 같은 이름이 있으면 복사가 차단될 수 있습니다. 클러스터 간에는 독립 Pod, Service, Deployment와 파일시스템 PVC를 지원합니다. OpenShift Route의 주소는 대상 클러스터에서 다시 만들어야 합니다. 완료 화면에서 대상 검증 결과를 확인합니다.

### 로컬 개발 클러스터 {#local-development-cluster}

Desktop 패키지에는 Kind가 들어 있습니다. 호스트에 `kubectl`을 설치하고, macOS에서는 Docker CLI도 설치합니다. Desktop에서 **쿠버네티스**를 열고 **클러스터 추가**를 선택합니다. TUI에서는 `F6`을 누릅니다. CLI에서는 `podbag kube create`를 실행합니다. Kubernetes 버전과 노드 수를 고릅니다. API는 루프백에서 열리고 Podbag이 전용 kubeconfig를 관리합니다. macOS에서는 Podbag VM이 기본 엔진입니다. **파드 런타임**의 기본값은 containerd입니다. **Podbag (실험 기능)** 런타임은 `podbag cri serve`로 파드를 실행합니다. macOS에서는 Podbag VM이, Linux에서는 root로 실행하는 Podbag 엔진이 필요합니다. 클러스터를 만들 때마다 시스템 이미지를 약 560 MB 내려받습니다. 재설정 또는 제거는 해당 클러스터의 데이터를 지웁니다.

### 이미지 보안 검사 {#image-security-analysis}

Trivy를 설치한 뒤 **이미지 → 보안 → 이미지 검사**를 엽니다. Desktop은 현재 엔진에서 선택한 이미지의 아카이브를 만들어 로컬 Trivy에 전달합니다. 처음 검사하거나 취약점 데이터베이스가 만료됐을 때 네트워크가 필요합니다. 검사를 마치면 임시 아카이브와 보고서를 제거합니다.

### 데스크톱 확장 {#desktop-extensions}

확장 메뉴에서 UTF-8 JSON 매니페스트를 설치합니다. 버전 1은 `apiVersion`, 고유한 `id`, `name`, `version`, `description`, `content`를 사용합니다. 본문에는 제목, 텍스트, 목록, 코드 블록을 넣을 수 있습니다. 리소스 개수를 표시하는 `engineSummary`에는 별도 허가가 필요합니다. 확장의 작업을 검토한 뒤 활성화합니다.

### 로컬 모델 {#local-models}

Ollama를 설치합니다. 모델 화면에서 러너를 시작하고 모델을 받습니다. 러너는 로컬 주소에서 동작합니다. 텍스트 생성 폼에 프롬프트를 입력합니다. 모델 언로드는 실행 메모리를 비웁니다. 러너를 중지하면 작업도 멈춥니다.

## Swarm 모드 {#swarm-mode}

`podbag swarm init`은 매니저를 만듭니다. `podbag service create`와 `podbag service scale`은 복제본을 컨테이너로 실행합니다. Podbag 노드와 Docker Engine 노드가 같은 Swarm에 매니저나 워커로 참여할 수 있습니다. 워커가 멈추면 그 작업은 다른 노드에서 시작됩니다. 나머지는 `podbag node`, `podbag stack`, `podbag secret`, `podbag config`로 관리합니다. 호스트 사이의 서비스 네트워크와 인그레스 라우팅 메시에는 root로 실행하는 Linux 노드가 필요합니다. `podbag swarm worker-add`로 SSH를 통해 Linux 워커를 등록할 수도 있습니다.

## Kubernetes 노드 런타임 {#kubernetes}

root Linux에서 `podbag cri serve`를 실행하고 kubelet을 CRI Unix 소켓에 연결합니다. CNI 플러그인이 파드 네트워크를 구성합니다. 파드와 컨테이너 수명 주기, `kubectl logs`, `exec`, `attach -it`, 상태 검사와 통계를 지원합니다. `hostUsers: false`인 파드는 Linux 6.15 이상에서 자체 사용자 네임스페이스를 받습니다. seccomp, AppArmor, SELinux 프로필, `Bidirectional` 마운트, 이미지 볼륨, runc나 crun 같은 RuntimeClass 핸들러, CRIU 체크포인트도 동작합니다. 일부 파드의 체크포인트와 OCI 체크포인트 이미지는 지원하지 않습니다.

## macOS의 Linux VM {#macos}

Apple silicon에서는 `linux/arm64`, Intel에서는 `linux/amd64` 이미지가 필요합니다. `podbag vm start`, `stop`, `restart`, `status`로 제어합니다. `vm set`에서 CPU, 메모리, 유휴 시간과 공유 폴더를 정합니다. 변경은 다음 부팅부터 적용할 수 있습니다. `vm storage`에서 디스크를 확인하고 `grow`로 늘리거나 `move`로 이동합니다. 마지막 컨테이너가 끝나고 60초가 지나면 VM의 전원이 꺼집니다. 그러면 Podbag Desktop과 TUI에 **수면 모드**가 표시됩니다. 다음 컨테이너 명령이 VM을 다시 시작합니다. Docker Desktop처럼 이벤트만 지켜보는 앱은 VM을 켜 두지 않습니다.

### 동기화 공유 {#synchronized-shares}

VM과 공유한 호스트 폴더 아래에 프로젝트를 둡니다. **동기화 공유** 또는 `podbag vm sync add`로 프로젝트를 추가한 뒤 `podbag-sync-<이름>` 볼륨을 연결합니다. 파일이 양쪽에서 다르게 바뀌면 충돌이 표시됩니다. 교체되거나 삭제된 일반 파일은 대상의 `.podbag-sync-recovery/`에서 찾을 수 있습니다.

## Windows의 WSL 2 {#windows-experimental}

실험 기능입니다. Podbag은 자체 WSL 2 배포판에서 Linux 엔진을 실행합니다. Windows 경로는 WSL 경로로 변환됩니다. 이미지와 볼륨은 배포판 안에 있습니다. CPU와 메모리는 Windows의 `.wslconfig`에서 WSL 전체에 적용합니다. `podbag vm rm`을 실행하면 Podbag 배포판과 그 안의 데이터를 삭제합니다.

## 업데이트 {#update-podbag}

`podbag upgrade --check`로 새 릴리스를 확인합니다. `podbag upgrade`는 다운로드를 릴리스 체크섬과 대조합니다. 릴리스 패키지로 설치한 Desktop은 설정에서 업데이트합니다. macOS에서는 실행 중인 VM이 종료되거나 재시작된 뒤 새 엔진을 사용합니다.

## Linux 요구사항 {#requirements-on-linux}

Linux 5.12 이상과 cgroup v2가 필요합니다. root composefs에는 Linux 6.5 이상과 EROFS가 필요합니다. 일반 사용자 모드에서는 `uidmap`의 `newuidmap`과 `newgidmap`, 하위 UID와 GID 범위를 확인합니다. 일반 사용자 브리지에는 `passt`의 `pasta`가 필요합니다.

## AppArmor {#apparmor}

Ubuntu 24.04 이상에서 AppArmor가 일반 사용자의 네임스페이스 생성을 제한할 수 있습니다. 배포판의 설정을 확인한 뒤 `podbag check --apparmor-profile`로 실행 파일에 맞는 프로필을 생성합니다. 공식 설치 스크립트는 필요한 환경에서 프로필을 적용합니다. 실행 파일 경로가 바뀌면 프로필도 확인합니다.
