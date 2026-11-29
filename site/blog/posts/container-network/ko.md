---
title: "Podbag 트레이닝 · 이름으로 컨테이너 두 개 연결하기"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, desktop, networks, training]
summary: "컨테이너 두 개를 한 네트워크에 연결하고, 이름으로 서버에 접속합니다. 포트는 필요한 컨테이너만 공개합니다."
image: call-step-ko.png
image_alt: "Training에 이름으로 api 서버를 호출하는 명령이 표시된 화면"
outline: "실습 순서"
draft: false
---

같은 네트워크에 있는 컨테이너는 이름으로 서로 접속할 수 있습니다. 이번 트레이닝에서는 포트를 공개하지 않은 서버를 실행합니다. 다른 컨테이너가 이름으로 이 서버를 호출합니다. 웹 서버는 이 서버의 페이지를 브라우저에 보여 줍니다.

**예상 시간** 10~15분. [로그로 웹 서버 장애 해결하기](/ko/blog/web-service-recovery/)를 마친 뒤 진행합니다.

![lab-net 네트워크에서 일회용 컨테이너와 web 서버가 이름으로 api에 접속합니다. 포트는 web만 127.0.0.1:18083으로 공개합니다](architecture-ko-light.svg)

## 실습 시작

Podbag Desktop과 CLI 0.4.0 이상이 필요합니다.

Podbag Desktop에서 **Training**을 열고 **이름으로 컨테이너 두 개 연결하기**를 선택합니다. 새 모듈은 **새로 고침**을 누르면 나타납니다. 표시된 시작 명령을 터미널에서 실행합니다.

```sh
podbag lab start container-network
```

`training $` 프롬프트가 나타나면 다음 단계로 이동합니다. 실습 환경에는 별도의 이미지 저장소가 있고, 처음에는 비어 있습니다.

![Training의 네트워크 단계 목록과 시작 명령](start-ko.png)

Podbag Desktop 대신 TUI에서 실습하려면 `--tui`를 붙입니다.

```sh
podbag lab start container-network --tui
```

TUI에서는 `:` 키로 명령 단계용 Training 셸을 열고, `exit`를 입력해 TUI로 돌아오며, `q` 키로 실습을 끝냅니다.

## 이미지 내려받기

실습 환경은 빈 이미지 저장소로 시작합니다. 이 모듈의 컨테이너는 `docker.io/library/busybox:1.37.0` 이미지로 실행하므로, 먼저 이미지를 내려받습니다.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Podbag Desktop에서:** **실습 컨테이너 → docker.io/library/busybox:1.37.0 받기**를 누릅니다.
- **TUI에서:** **이미지** 탭을 열고 `p` 키를 누른 뒤 `docker.io/library/busybox:1.37.0` 입력 후 `Enter` 키를 누릅니다.

Podbag은 이미지가 저장됐는지 확인합니다.

![실습 컨테이너 위쪽의 docker.io/library/busybox:1.37.0 받기 버튼](gui-pull-ko.png)

## 네트워크 만들고 api 서버 실행

각 명령은 Training에서 복사합니다. 먼저 `lab-net`이라는 네트워크를 만듭니다.

```sh
podbag network create lab-net
```

이 네트워크에 `api`라는 작은 서버를 실행합니다. 이 서버는 `8080` 포트에서 `Hello from api`라는 글자를 보여 줍니다. 나중에 실행할 `web`과 달리, 이 명령은 `-p 127.0.0.1:…` 옵션으로 포트를 공개하지 않습니다. 그래서 내 컴퓨터에서는 이 서버에 바로 접속할 수 없습니다.

```sh
podbag run -d --name api --network lab-net docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Hello from api" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## 이름으로 서버 호출

같은 네트워크에 한 번만 쓰는 컨테이너를 실행합니다. 이 컨테이너는 `http://api:8080/`에 접속합니다. Podbag은 `lab-net`에 있는 컨테이너의 이름을 서로에게 알려 줍니다. 그래서 `api`라는 이름으로 서버를 찾을 수 있습니다. `--rm` 옵션은 명령이 끝나면 이 컨테이너를 삭제합니다.

```sh
podbag run --rm --network lab-net docker.io/library/busybox:1.37.0 wget -qO- http://api:8080/
```

![Training에서 이름으로 api를 호출하는 단계가 진행 중인 화면](call-step-ko.png)

터미널에 `api`의 페이지 내용이 나옵니다. Podbag이 이 출력을 확인합니다.

![터미널에 Hello from api가 출력된 화면](terminal-call-en.png)

## api를 쓰는 웹 서버 공개

`lab-net`에 두 번째 서버 `web`을 실행합니다. 이 서버는 시작할 때 `api`의 페이지를 받아 복사본을 보여 줍니다. 포트는 `web`만 공개합니다. 기본 포트 `18083`이 이미 사용 중이면 Training에 표시된 포트를 사용합니다.

```sh
podbag run -d --name web --network lab-net -p 127.0.0.1:18083:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && wget -qO /www/index.html http://api:8080/ && exec httpd -f -p 8080 -h /www'
```

**실습 컨테이너 → web → 포트 보기**를 누릅니다. **브라우저에서 열기**를 누릅니다. 페이지에 **Hello from api**가 표시됩니다. Podbag은 HTTP 200 응답과 이 글자를 확인합니다.

- **Podbag Desktop에서:** **실습 컨테이너 → web → 포트 보기**를 누릅니다.
- **TUI에서:** **컨테이너**에서 `web` 선택 후 `Enter` 키를 누릅니다.
- **Podbag Desktop에서:** **브라우저에서 열기**를 누릅니다.
- **TUI에서:** 브라우저에서 `http://127.0.0.1:18083/` 주소를 엽니다. 페이지가 보이면 `o` 키를 누릅니다.

터미널에서는 `podbag ps`의 PORTS 열에서 같은 연결 `127.0.0.1:18083->8080/tcp`를 볼 수 있습니다. 이 단계는 Desktop이나 TUI에서 완료합니다.

![web 서버 상세 화면의 로컬 주소와 브라우저 열기 버튼](ports-ko.png)

![Hello from api가 표시된 웹 페이지](page-en.png)

## 실습 리소스 정리

`podbag stop web` 명령이나 Desktop 또는 TUI로 `web` 컨테이너를 중지합니다. 같은 터미널에서 컨테이너 두 개와 네트워크를 삭제합니다. `api`는 아직 실행 중이므로 `-f` 옵션으로 중지한 뒤 삭제합니다. 네트워크는 사용하는 컨테이너가 없을 때 삭제할 수 있습니다.

- **Podbag Desktop에서:** **실습 컨테이너 → web → 중지**를 누릅니다. 중지 버튼은 `web` 행 오른쪽 끝의 □ 아이콘입니다.
- **TUI에서:** **컨테이너**에서 `web` 선택 후 `x` 키를 누릅니다.
- **Podbag Desktop에서:** **실습 컨테이너 → web → 삭제**를 누르고 확인합니다.
- **TUI에서:** **컨테이너**에서 `web` 선택 후 `d` 키, `y` 키를 차례로 누릅니다.
- **Podbag Desktop에서:** **실습 컨테이너 → api → 삭제**를 누르고 확인합니다.
- **TUI에서:** **컨테이너**에서 `api` 선택 후 `d` 키, `y` 키를 차례로 누릅니다.
- **Podbag Desktop에서:** **실습 컨테이너 → 네트워크 lab-net 삭제**를 누르고 확인합니다.
- **TUI에서:** **네트워크**에서 `lab-net` 선택 후 `d` 키, `y` 키를 차례로 누릅니다.

```sh
podbag stop web
podbag rm web
podbag rm -f api
podbag network rm lab-net
exit
```

임시 실습 환경이 정리되면 Training에서 **수업 완료**를 확인합니다.

![네트워크 트레이닝이 완료된 화면](complete-ko.png)
