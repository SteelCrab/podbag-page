---
title: "Podbag 트레이닝 · 로그로 웹 서버 장애 해결하기"
date: 2026-11-25
author: team
categories: [how-to]
tags: [cli, containers, desktop, logs, training]
summary: "시작 실패 로그에서 빠진 설정을 찾고, 복구한 웹 서버의 응답을 확인합니다."
image: logs-step-ko.png
image_alt: "Training에 시작 실패 로그 확인 명령이 표시된 화면"
outline: "실습 순서"
draft: false
---

웹 서버는 필수 설정을 확인하는 도중에 종료될 수 있습니다. 이번 트레이닝에서는 로그로 빠진 설정을 찾습니다. 설정을 추가한 뒤 브라우저에서 복구를 확인합니다.

**예상 시간** 10~15분. [웹 서비스 교체하고 정리하기](/ko/blog/web-service-lifecycle/)를 마친 뒤 진행합니다.

![첫 번째 lab-web은 SITE_TITLE이 없어 종료되고 로그가 이유를 알려 줍니다. 설정을 받은 두 번째 lab-web이 127.0.0.1:18082로 페이지를 보여 줍니다](architecture-ko-light.svg)

## 실습 시작

Podbag Desktop과 CLI 0.4.0 이상이 필요합니다.

Podbag Desktop에서 **Training**을 열고 **로그로 웹 서버 장애 해결하기**를 선택합니다. 새 모듈은 **새로 고침**을 누르면 나타납니다. 표시된 시작 명령을 터미널에서 실행합니다.

```sh
podbag lab start web-service-recovery
```

`training $` 프롬프트가 나타나면 다음 단계로 이동합니다. 실습 환경에는 별도의 이미지 저장소가 있고, 처음에는 비어 있습니다.

![Training의 복구 단계 목록과 시작 명령](start-ko.png)

Podbag Desktop 대신 TUI에서 실습하려면 `--tui`를 붙입니다.

```sh
podbag lab start web-service-recovery --tui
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

## 설정 없이 실행하고 종료 상태 확인

Training에서 명령을 복사합니다. 서버가 백그라운드에서 시작해 `SITE_TITLE` 환경 변수를 확인합니다. 이 명령에는 해당 설정이 빠져 있어 시작 스크립트가 종료 코드 `1`을 반환합니다.

```sh
podbag run -d --name lab-web --network none docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

Desktop에서 **실습 컨테이너 → lab-web**을 엽니다. 상세 화면에서 `Exited (1)`을 확인합니다. 컨테이너 상세를 열면 Training에서 로그 읽기 단계가 진행 중으로 표시됩니다.

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web**을 엽니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `Enter` 키를 누릅니다.

터미널에서는 `podbag ps -a`의 STATUS 열에서 `Exited (1)`을 볼 수 있습니다. 이 단계는 Desktop이나 TUI에서 완료합니다.

![실습 컨테이너 상세 화면에서 lab-web이 코드 1로 종료된 상태](failed-ko.png)

## 시작 실패 로그 읽기

같은 터미널로 돌아가 로그를 읽습니다. `SITE_TITLE is required`는 서버에 필요한 설정이 무엇인지 알려 줍니다.

```sh
podbag logs lab-web
```

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 로그**를 누릅니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `l` 키를 누릅니다.

![종료 상태를 확인한 뒤 Training에 표시된 로그 명령](logs-step-ko.png)

![터미널에 SITE_TITLE is required가 표시된 로그](terminal-logs-en.png)

## 환경 변수를 추가해 서버 다시 실행

종료된 컨테이너를 삭제해 같은 이름을 다시 사용합니다. Training의 다음 명령으로 서버를 실행합니다. `-e`는 새 컨테이너 안에 `SITE_TITLE`을 설정합니다. 기본 포트 `18082`가 사용 중이면 Training에 표시된 포트로 실행합니다.

```sh
podbag rm lab-web
```

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 삭제**를 누르고 확인합니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `d` 키, `y` 키를 차례로 누릅니다.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18082:8080 -e 'SITE_TITLE=Recovered Podbag site' docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## 브라우저에서 복구 확인

**실습 컨테이너 → lab-web → 포트 보기**로 이동합니다. **브라우저에서 열기**를 누르면 **Recovered Podbag site**가 표시됩니다. Podbag은 HTTP 200과 설정한 제목을 확인합니다.

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 포트 보기**를 누릅니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `Enter` 키를 누릅니다.
- **Podbag Desktop에서:** **브라우저에서 열기**를 누릅니다.
- **TUI에서:** 브라우저에서 `http://127.0.0.1:18082/` 주소를 엽니다. 페이지가 보이면 `o` 키를 누릅니다.

터미널에서는 `podbag ps`의 PORTS 열에서 같은 연결 `127.0.0.1:18082->8080/tcp`를 볼 수 있습니다. 이 단계는 Desktop이나 TUI에서 완료합니다.

![복구한 컨테이너의 로컬 주소와 브라우저에서 열기 버튼](ports-ko.png)

![브라우저에 Recovered Podbag site가 표시된 화면](page-en.png)

## 실습 리소스 정리

`podbag stop lab-web` 명령이나 Desktop 또는 TUI로 `lab-web` 컨테이너를 중지합니다. 같은 터미널에서 컨테이너를 삭제하고 실습을 종료합니다.

- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 중지**를 누릅니다. 중지 버튼은 `lab-web` 행 오른쪽 끝의 □ 아이콘입니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `x` 키를 누릅니다.
- **Podbag Desktop에서:** **실습 컨테이너 → lab-web → 삭제**를 누르고 확인합니다.
- **TUI에서:** **컨테이너**에서 `lab-web` 선택 후 `d` 키, `y` 키를 차례로 누릅니다.

```sh
podbag stop lab-web
podbag rm lab-web
exit
```

임시 실습 환경이 정리되면 Training에서 **수업 완료**를 확인합니다.

![복구 트레이닝이 완료된 화면](complete-ko.png)

[다음 트레이닝 · 이름으로 컨테이너 두 개 연결하기](/ko/blog/container-network/)
