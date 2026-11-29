---
title: "Podbag 트레이닝 · 브라우저에서 웹 서버 열기"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "웹 서버는 컨테이너 안의 포트에서 요청을 받습니다."
image: gui-ports-ko.png
image_alt: "브라우저에서 웹 서버 열기"
outline: "실습 순서"
draft: false
---

웹 서버는 컨테이너 안의 포트에서 요청을 받습니다. 포트를 연결하면 내 컴퓨터의 브라우저에서 접속할 수 있습니다. 이 실습의 주소는 내 컴퓨터에서만 열립니다.

**예상 시간** 10분

![브라우저가 127.0.0.1:18080을 열면 실습 환경에 있는 웹 서버 lab-web의 8080 포트로 연결됩니다](architecture-ko-light.svg)

## 초보자 코스

[첫 컨테이너 실행하기](../container-basics/) → **브라우저에서 웹 서버 열기** → [컨테이너를 바꿔도 파일 남기기](../volume-persistence/) → [웹 서비스 교체하고 정리하기](../web-service-lifecycle/)

## 실습 시작하기

Podbag Desktop과 CLI 0.4.0 이상이 필요합니다.

Podbag Desktop에서 **Training**을 열고 **브라우저에서 웹 서버 열기**를 선택합니다. 새 모듈은 **새로 고침**을 누르면 나타납니다. 표시된 시작 명령을 터미널에서 실행합니다.

```sh
podbag lab start web-basics
```

`training $` 프롬프트가 나타나면 다음 단계로 이동합니다. 실습 환경에는 별도의 이미지 저장소가 있고, 처음에는 비어 있습니다.

![실습 시작하기](start-ko.png)

Podbag Desktop 대신 TUI에서 실습하려면 `--tui`를 붙입니다.

```sh
podbag lab start web-basics --tui
```

TUI에서는 `:` 키로 명령 단계용 Training 셸을 열고, `exit`를 입력해 TUI로 돌아오며, `q` 키로 실습을 끝냅니다.

기본 포트가 사용 중이면 Training에 표시된 포트를 사용합니다. 실행 명령과 접속 주소에 같은 포트가 표시됩니다.

## 이미지 내려받기

컨테이너는 이미지로 실행합니다. 이미지에는 프로그램과 파일이 들어 있습니다. 실습 환경의 이미지 저장소는 비어 있으므로, 웹 서버를 실행하기 전에 이미지를 내려받습니다.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Podbag Desktop에서:** **실습 컨테이너 → docker.io/library/busybox:1.37.0 받기**를 누릅니다.
- **TUI에서:** **이미지** 탭을 열고 `p` 키를 누른 뒤 `docker.io/library/busybox:1.37.0` 입력 후 `Enter` 키를 누릅니다.

`docker.io`는 Docker Hub입니다. Podbag은 `docker.io/library/busybox:1.37.0` 이미지가 저장됐는지 확인합니다.

![실습 컨테이너 위쪽의 docker.io/library/busybox:1.37.0 받기 버튼](gui-pull-ko.png)

## 웹 서버 실행하기

현재 단계의 명령을 복사합니다. BusyBox가 `/www/index.html` 파일을 제공합니다. 앞 단계에서 내려받은 이미지를 사용하므로 다시 내려받지 않습니다.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18080:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Podbag Training" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

![웹 서버 실행하기](runWeb-ko.png)

## Desktop에서 포트 확인하기

**실습 컨테이너 → lab-web → 포트 보기**를 누릅니다. 기본 연결은 `127.0.0.1:18080 → 8080/tcp`입니다. 앞 숫자는 컴퓨터의 포트입니다. 뒤 숫자는 컨테이너의 포트입니다.

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 포트 보기**를 누릅니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `Enter` 키를 누릅니다.

터미널에서는 `podbag ps`의 PORTS 열에서 같은 연결 `127.0.0.1:18080->8080/tcp`를 볼 수 있습니다. 이 단계는 Desktop이나 TUI에서 완료합니다.

![Desktop에서 포트 확인하기](ports-ko.png)

![Desktop에서 포트 확인하기](gui-ports-ko.png)

## 브라우저에서 페이지 열기

**브라우저에서 열기**를 누릅니다. 페이지에 **Podbag Training**이 표시됩니다. Desktop이 로컬 주소의 HTTP 200 응답과 본문을 확인합니다.

- **Podbag Desktop에서:** **브라우저에서 열기**를 누릅니다.
- **TUI에서:** 브라우저에서 `http://127.0.0.1:18080/` 주소를 엽니다. 페이지가 보이면 `o` 키를 누릅니다.

![브라우저에서 페이지 열기](browser-ko.png)

![브라우저에서 페이지 열기](web-browser-en.png)

## 웹 서버 중지하기

`stop`은 실행 중인 컨테이너를 멈춥니다. 컨테이너는 삭제되지 않고 `exited` 상태로 남습니다. 명령을 실행하거나 Desktop 또는 TUI에서 중지합니다.

```sh
podbag stop lab-web
```

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 중지**를 누릅니다. 중지 버튼은 `lab-web` 행 오른쪽 끝의 □ 아이콘입니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `x` 키를 누릅니다.

Podbag은 `lab-web`이 중지됐는지 확인합니다.

![웹 서버 중지하기 단계에 Desktop 경로와 podbag stop lab-web 명령이 표시됩니다](stop-ko.png)

![실습 컨테이너에서 lab-web 행 오른쪽 끝에 있는 중지 버튼](gui-stop-ko.png)

## 중지한 컨테이너 삭제하기

같은 터미널에서 삭제 명령을 실행합니다. `lab-web`이 목록에서 사라지면 다음 단계로 넘어갑니다.

```sh
podbag rm lab-web
```

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 삭제**를 누르고 확인합니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `d` 키, `y` 키를 차례로 누릅니다.

![중지한 컨테이너 삭제하기](remove-ko.png)

## 실습 종료하기

현재 단계에 종료 명령이 표시되면 입력합니다. 임시 실습 환경을 정리한 뒤 Training에 완료로 표시됩니다.

```sh
exit
```

![실습 종료하기](finish-ko.png)

![모든 단계가 완료된 Training 화면](complete-ko.png)

[다음 모듈 · 컨테이너를 바꿔도 파일 남기기](../volume-persistence/)
