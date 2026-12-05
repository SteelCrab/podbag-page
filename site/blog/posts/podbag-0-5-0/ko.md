---
title: "Podbag 0.5.0"
date: 2026-12-05
author: team
categories: [announcements]
tags: [release, kubernetes, compose, tui, desktop]
summary: "podbag 명령으로 Compose와 Swarm을 실행합니다. Desktop, CLI, TUI에서 로컬 Kubernetes 클러스터를 만들고, 코딩 작업마다 샌드박스를 따로 씁니다."
image: card-ko.png
image_alt: "Podbag 0.5.0"
draft: false
---

Podbag 0.5.0이 나왔습니다. 이제 `podbag` 명령으로 Compose와 Swarm을 실행합니다. Desktop에서 로컬 Kubernetes 클러스터를 만들고, 터미널 대시보드로 Desktop의 작업을 할 수 있습니다. Desktop은 이미지 레이어마다 바뀐 파일을 보여 줍니다. Kubernetes 런타임에도 새 기능이 많이 더해졌습니다.

## podbag 명령으로 Compose와 Swarm 실행

- `podbag compose`는 Linux와 macOS에서 Podbag으로 Docker Compose를 실행합니다. `docker` 컨텍스트는 바뀌지 않습니다. 먼저 Docker CLI와 Compose 플러그인을 설치합니다.
- `podbag swarm init`은 Swarm 매니저를 만듭니다. `podbag service create`와 `podbag service scale`은 복제본을 컨테이너로 실행합니다. `node`, `stack`, `secret`, `config`도 동작합니다.
- Podbag 노드와 Docker Engine 노드가 같은 Swarm에서 매니저나 워커가 될 수 있습니다. 워커가 멈추면 그 작업은 다른 노드에서 시작됩니다.

```sh
podbag compose up -d
podbag swarm init
podbag service create --name web --replicas 3 nginx:alpine
```

[Compose와 Swarm 명령](/docs/cli/#swarm)

## Desktop, CLI, TUI에서 로컬 Kubernetes

이제 **쿠버네티스** 페이지를 열면 클러스터 목록이 보입니다. 로컬 클러스터와 kubeconfig의 컨텍스트가 표시됩니다. 클러스터마다 **연결됨** 또는 **연결 안 됨**이 표시됩니다. **클러스터 추가**를 선택하면 로컬 Kind 클러스터를 만듭니다. Desktop 패키지에는 Kind가 들어 있습니다. macOS에서는 클러스터가 Podbag VM에서 실행됩니다.

![Podbag Desktop 0.5.0의 쿠버네티스 페이지. 클러스터 목록에 클러스터마다 상태가 있고, 클러스터 추가 버튼이 있습니다](desktop-clusters-ko.png "모든 클러스터와 그 상태를 한 페이지에서 봅니다.")

- CLI에서는 `podbag kube status`, `create`, `reset`, `delete`를 사용합니다. TUI에서는 `F6`을 누릅니다. 세 방법 모두 같은 클러스터를 관리합니다.
- 대화 상자를 닫아도 클러스터 만들기는 계속됩니다. 결과를 보려면 대화 상자를 다시 엽니다.
- 실험 기능: 파드 런타임으로 **Podbag**을 고르거나 `podbag kube create --runtime podbag`을 실행합니다. 그러면 기본 Kind 노드에서 containerd 대신 `podbag cri serve`가 파드를 실행합니다.

## 코딩 작업마다 샌드박스

`podbag sandbox`는 폴더를 새 컨테이너로 복사합니다. 코딩 에이전트는 내 파일에 접근하지 않고 그 안에서 테스트를 실행할 수 있습니다. 샌드박스에는 기본으로 네트워크가 없습니다. CPU 1개, 메모리 1 GiB, 프로세스 256개를 받습니다.

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

[샌드박스 동작 방식](/docs/reference/#coding-task-sandboxes)

## 레이어마다 파일 보기

Desktop의 **이미지**에는 이미지가 한 번씩만 표시됩니다. 이름과 태그는 나란히 나옵니다. 이미지를 열면 새 탭 두 개가 있습니다.

- **파일**: 파일을 선택하면 크기, 그 파일을 공유하는 이미지, 그 파일을 추가한 레이어가 표시됩니다.
- **레이어**: 레이어를 선택하면 그 레이어가 추가하거나 수정한 파일이 표시됩니다.

![Podbag Desktop 0.5.0에서 이미지의 레이어 탭. 선택한 레이어와 그 레이어가 추가하거나 수정한 파일이 보입니다](desktop-layers-ko.png "레이어마다 추가하거나 수정한 파일을 봅니다.")

## 터미널 대시보드로 Desktop의 작업을

`podbag tui`의 화면이 새로 바뀌었습니다. 넓은 터미널에서는 목록 옆에 리소스 개수와 선택한 항목의 상세 정보가 표시됩니다.

- `R`을 누르면 컨테이너를 실행합니다. 이미지 목록에서 `I`는 이미지의 태그, 파일, 레이어를 보여 줍니다. `S`는 Trivy로 이미지를 검사합니다.
- `F10`, `F11`, `F12`는 모델, 확장 기능, 빌더를 엽니다. `V`는 Podbag VM을 시작하거나 중지합니다.
- `F8`로 트레이닝 카탈로그를 보고 검색합니다. 대시보드 버튼과 메뉴에서 마우스 클릭이 동작합니다.

![podbag tui 0.5.0의 이미지 목록. 선택한 이미지의 작업, 태그, 크기가 보입니다](tui-images-ko.png "선택한 이미지 옆에 작업이 있습니다.")

## Kubernetes 런타임

`podbag cri serve`에 부족했던 기능이 대부분 더해졌습니다.

- `kubectl attach -it`와 `kubectl run -it`, WebSocket을 통한 exec와 attach.
- `hostUsers: false`인 파드는 Linux 6.15 이상에서 자체 사용자 네임스페이스를 씁니다.
- seccomp `Localhost` 프로필, AppArmor, SELinux.
- `Bidirectional` 마운트와 이미지 볼륨.
- runc나 crun 같은 RuntimeClass 핸들러.
- CRIU 체크포인트와 그 체크포인트에서 복원하기.

## 런타임과 macOS

- `--device-cgroup-rule`은 유형과 번호로 장치를 허용합니다. NVIDIA CDI 파일도 동작합니다.
- `podbag info`는 엔진과 그 컨테이너, 이미지를 보여 줍니다. `podbag completions`는 셸의 Tab 자동 완성을 만듭니다. 설치 스크립트는 Bash, Zsh, Fish에 이를 설정합니다.
- macOS에서 Docker Desktop처럼 이벤트만 지켜보는 앱은 더 이상 VM을 켜 두지 않습니다. 유휴 VM에는 **수면 모드**가 표시됩니다. 다음 컨테이너 명령이 VM을 시작합니다.
- macOS에서 VM은 Mac이 쓰지 않는 네트워크를 고릅니다. VM의 기본값은 Mac의 CPU와 메모리에 맞춰집니다.
- Desktop과 TUI가 러시아어를 지원합니다. 이 사이트도 러시아어를 지원합니다.

## 0.4.1에서도 바뀐 점

0.4.1은 11월 30일에 글 없이 나왔습니다.

- 모듈 제목, 단계 이름, 명령으로 **Training**을 검색합니다.
- 실습 세션이 진행되는 동안 사이드바의 **Training** 옆에 **진행 중**이 표시됩니다. 모듈 카드에는 현재 단계가 표시됩니다.
- **실습 컨테이너**와 **실습 볼륨**이 사이드바의 **Training** 아래로 옮겨졌습니다.

[Podbag 0.5.0 다운로드](https://github.com/SteelCrab/podbag/releases/tag/v0.5.0)

## CLI만 설치

Linux와 macOS에서는 Desktop 없이 CLI만 사용할 수 있습니다. 설치 스크립트는 CPU에 맞는 빌드를 고릅니다. 다운로드한 파일의 SHA-256 체크섬도 확인합니다.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.5.0 sh
podbag --version
```

이 CLI를 나중에 업데이트하려면 `podbag upgrade`를 실행합니다.

[전체 변경 기록](https://github.com/SteelCrab/podbag/blob/v0.5.0/CHANGELOG.md#v050-2026-12-04)
