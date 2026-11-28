---
title: "Podbag 0.4.0 릴리스"
date: 2026-11-29
author: team
categories: [announcements]
tags: [release, desktop, training, images, networking]
summary: "Podbag Desktop이 이제 GPU로 창을 직접 그리고, 입력 폼으로 컨테이너를 실행합니다. Training 모듈은 podbag.dev에서 받고, 쓰지 않는 이미지는 압축할 수 있습니다."
image: card-ko.png
image_alt: "Podbag 0.4.0 릴리스"
draft: false
---

Podbag 0.4.0이 나왔습니다. Podbag Desktop의 화면을 새로 만들었고, Training 모듈은 27개가 됐습니다. 엔진에는 이미지 압축, 네트워크와 DNS 옵션, 관리형 BuildKit이 추가됐습니다.

## 새 Podbag Desktop

Podbag Desktop은 이제 GPU로 화면을 직접 그립니다. Metal, Direct3D 12, Vulkan, OpenGL 중 하나를 씁니다. 더 이상 WebView에 웹 페이지를 띄우지 않습니다. 바꾼 이유는 [GPUI와 Tauri로 만든 같은 화면](/blog/gpui-tauri-desktop-ui/)과 [Desktop을 두 번 포팅한 글](/blog/rust-ui-layer-vs-gpui/)에 있습니다.

- 페이지, 대화 상자, 트레이 항목, 설정은 그대로입니다. 7개 언어도 그대로 지원합니다.
- 설정, 로그인 시 실행, 앱 질문에 대한 답은 0.3.x에서 그대로 이어집니다.
- **Linux.** 앱에 WebKitGTK와 libxdo가 더 이상 필요 없습니다. 창은 Mesa나 GPU 드라이버가 그립니다.
- **Windows.** 설치 프로그램이 더 이상 WebView2를 내려받지 않습니다. 설치된 0.3.x를 그 자리에서 바꿉니다. 폴더, 바로 가기, 로그인 시 실행은 그대로입니다.
- **macOS.** 창에 표준 제목 표시줄이 있습니다. 창을 옮기려면 도구 모음이 아니라 제목 표시줄을 끕니다.
- 화면 읽기 프로그램은 아직 창을 읽지 못합니다.

## Desktop에서 컨테이너 실행

**컨테이너** 페이지에서 **컨테이너 실행**을 선택합니다. **이미지** 페이지에서 이미지를 바로 실행할 수도 있습니다. 폼에는 이미지, 이름, 포트, 환경 변수, 볼륨, 명령, 재시작 정책, 자동 삭제 옵션을 넣습니다. 이미지가 없으면 Desktop이 받아 옵니다. 컨테이너가 시작되면 로그를 엽니다. [Desktop에서 컨테이너 관리하기](/blog/gui-containers/)

![Podbag Desktop 0.4.0의 컨테이너 실행 폼. nginx:alpine, 포트 8080→80, 읽기 전용 볼륨을 넣은 모습](desktop-run-ko.png "폼으로 컨테이너를 실행합니다.")

Desktop에 더해진 기능:

- **설정**을 이름으로 검색합니다.
- 엔진 옵션, 네트워크와 DNS 기본값, 레지스트리 프록시, 작업 알림, Buildx 빌더를 설정합니다.
- macOS에서는 공유 폴더, 동기화 공유, VM 디스크를 설정합니다.
- 나만 쓰는 로컬 Kind 클러스터를 만들고, OpenShift Route를 봅니다.
- 이미지 보안을 분석하고, 로컬 모델을 실행하고, 선언형 확장 기능을 설치합니다.

## podbag.dev에서 받는 Training

Training 모듈은 이제 [podbag.dev의 카탈로그](/training/)에서 받습니다. 새 모듈은 podbag을 새로 설치하지 않아도 나타납니다. Desktop은 시작할 때, **Training**을 열 때, **새로 고침**을 선택할 때 카탈로그를 새로 받습니다. `podbag lab list`도 카탈로그를 새로 받습니다.

- 모듈은 27개입니다. 컨테이너, 이미지, 볼륨, 네트워크, 빌드, 레지스트리, Compose 등을 다룹니다.
- 각 단계를 Podbag Desktop이나 TUI에서 할 수 있습니다. 각 안내서에 두 방법이 모두 있습니다. TUI로 하려면 `podbag lab start <id> --tui`를 실행합니다.
- 모듈은 데이터 파일입니다. podbag은 카탈로그의 SHA-256으로 파일을 확인합니다. 모듈 파일의 명령은 절대 실행하지 않습니다.
- 오프라인이어도 설치한 모듈은 남습니다. 끝낸 모듈은 업데이트 뒤에도 끝난 상태로 남습니다.

![Podbag Desktop 0.4.0의 Training 모듈. 단계마다 Desktop에서 할 곳과 명령이 나옵니다](desktop-training-ko.png "단계를 Desktop에서 하거나 명령으로 합니다.")

## 쓰지 않는 이미지 압축

podbag은 컨테이너가 쓰지 않는 이미지를 파일 단위로 zstd 압축할 수 있습니다. 기본값은 꺼짐입니다. 저희 테스트에서 저장소가 725 MB에서 337 MB로 줄었습니다. [동작 방식과 비용](/blog/idle-image-compression/)

- `podbag system compression idle`로 켭니다. 그러면 7일 동안 쓰지 않은 이미지를 압축합니다.
- `podbag system compress`는 바로 압축합니다. `podbag system decompress`는 압축을 풉니다.
- 압축된 이미지를 쓰는 컨테이너는 먼저 압축을 풉니다. 그 첫 시작만 느립니다. python은 30 ms 대신 1.4초가 걸렸습니다.
- Podbag Desktop은 업데이트 뒤에 한 번 묻습니다. **설정**에도 스위치가 있습니다.

## 네트워크와 DNS

- 실행 중인 컨테이너에 네트워크를 연결하고 끊습니다. 브리지 네트워크에서 고정 주소를 정합니다. 컨테이너는 내장 DNS 서비스로 서로의 이름을 찾습니다.
- `podbag run`과 `podbag create`는 Docker처럼 `--add-host NAME:IP`, `--dns`, `--dns-search`, `--dns-option`을 받습니다. `host-gateway`는 호스트를 뜻합니다. Compose의 `extra_hosts`와 `dns`도 이제 적용됩니다.
- macOS에서는 `-p 5353:53/udp` 같은 UDP 포트도 TCP 포트처럼 localhost에서 응답합니다.

## 빌드와 런타임

- `podbag build`와 `docker build`는 레지스트리마다 내 로그인 정보로 비공개 베이스 이미지를 받습니다.
- 네이티브 Linux에서는 `podbag build --buildkit`으로 관리형 BuildKit을 켭니다. 빌드 시크릿, SSH 에이전트, 캐시 마운트, 외부 캐시, 멀티 플랫폼 내보내기를 지원합니다.
- 새 이미지 명령: `podbag image history`, `podbag image import`.
- Linux 장치, DRM이나 NVIDIA GPU, 읽기 전용 루트 파일 시스템을 씁니다.
- rootful Linux 엔진에서는 NFS와 로컬 Unix 소켓 볼륨 드라이버를 씁니다. 컨테이너 로그를 syslog나 journald로 보냅니다.
- 등록한 SSH 워커에서 Swarm 서비스 복제본을 실행합니다.

[Podbag 0.4.0 다운로드](https://github.com/SteelCrab/podbag/releases/tag/v0.4.0)

## CLI만 설치

Linux와 macOS에서는 Desktop 없이 CLI만 사용할 수 있습니다. 설치 스크립트는 Intel Mac을 포함해 CPU에 맞는 빌드를 고릅니다. 다운로드한 파일의 SHA-256 체크섬도 확인합니다.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.4.0 sh
podbag --version
```

이 CLI를 나중에 업데이트하려면 `podbag upgrade`를 실행합니다.

[전체 변경 기록](https://github.com/SteelCrab/podbag/blob/v0.4.0/CHANGELOG.md#v040-2026-11-28)
