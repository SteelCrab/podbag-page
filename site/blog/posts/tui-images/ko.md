---
title: "Podbag TUI · 이미지 받기와 정리하기"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, images, registry]
summary: "Docker Hub에서 이미지를 찾아 레지스트리에서 받습니다. 이미지를 실행하고 안을 살펴봅니다. 필요 없는 이미지를 삭제합니다."
image: tui-pull-ko.png
image_alt: "nginx를 검색한 Docker Hub 결과가 보이는 podbag tui의 이미지 받기 창"
outline: "이 글의 순서"
draft: false
---

`2`를 누르면 이미지 목록이 열립니다. 이미지마다 태그가 붙은 이름, 크기, 만든 때가 나옵니다. 상세 정보에는 ID, 태그, 이 이미지를 쓰는 컨테이너, 크기가 나옵니다.

**예상 시간** 5분.

![nginx:alpine 이미지를 선택하고 버튼, 태그, 크기가 보이는 podbag tui의 이미지 목록](tui-images-ko.png)

목록 위의 버튼은 이미지 작업입니다. **이미지 받기**, **컨테이너 실행**, **이미지 상세**, **이미지 검사**, **Docker에서 가져오기**가 있습니다. 키를 누르거나 버튼을 누릅니다.

podbag은 어떤 컨테이너도 쓰지 않는 이미지를 압축할 수 있습니다. 이때 크기에 이미지가 얼마나 작아졌는지 나옵니다. 예: `3MB (−63%)`.

## 이미지 받기

1. `p`를 누릅니다. **이미지 받기** 창이 열립니다. 어느 목록에서나 `Ctrl+Shift+P`를 눌러도 열립니다.
2. 이름을 입력합니다. 예: `nginx`. Docker Hub에서는 두 글자부터 검색 결과가 나옵니다.
3. `↑` `↓`로 결과를 고르고 `Enter`를 누릅니다. TUI가 태그를 묻습니다. 비워 두면 `latest`입니다.

![nginx를 검색한 Docker Hub 결과가 보이는 podbag tui의 이미지 받기 창](tui-pull-ko.png)

`nginx:alpine`처럼 태그까지 입력하고 `Enter`를 눌러도 됩니다. 메시지 줄에 진행 상황이 나오고, 끝나면 `Pulled nginx:alpine`이 나옵니다.

## 다른 레지스트리에서 받기

- `Tab`과 `Shift+Tab`으로 받을 곳을 바꿉니다: Docker Hub, GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry, 다른 레지스트리.
- `F2`를 누르면 레지스트리 목록이 열립니다. 입력해서 걸러 볼 수 있습니다.
- Amazon ECR 주소처럼 호스트가 필요한 레지스트리는 창에 호스트 줄이 나옵니다.
- `F3`으로 레지스트리에 로그인합니다. 작업 메뉴(`a`)에도 **로그인**이 있습니다. 받기 전에 레지스트리를 골라 로그인합니다.

검색은 Docker Hub에서만 됩니다. 다른 레지스트리는 이미지 이름을 직접 입력합니다.

## 실행하기, 안 살펴보기, 검사하기

- `R`은 선택한 이미지로 **컨테이너 실행**을 엽니다. 양식은 [컨테이너 다루기](../tui-containers/)에 나옵니다.
- `I`는 **이미지 상세**를 엽니다. 이미지의 태그와 다이제스트가 나옵니다. podbag에서는 파일과 레이어도 나옵니다. 파일에는 그 파일을 쓴 레이어가 나옵니다. 레이어에는 그 레이어가 추가하거나 바꾼 파일이 나옵니다.
- `S`는 Trivy로 이미지를 검사합니다. 먼저 Trivy를 설치합니다. TUI는 패키지와 심각도별 발견 항목을 보여줍니다.

## 이미지 삭제하기

- `d`는 선택한 이미지를 삭제합니다. TUI가 먼저 묻습니다.
- `c`는 정리입니다. 어떤 컨테이너도 쓰지 않는 이미지를 삭제합니다. 먼저 묻습니다.

## Docker에서 이미지 가져오기

엔진이 podbag이면 `M`을 누릅니다. 작업 메뉴(`a`)에도 **Docker에서 가져오기**가 있습니다. Docker의 이미지 목록이 나옵니다. `Space`로 이미지를 고르고 `Enter`를 누릅니다. 목록을 확인하면 TUI가 podbag으로 복사합니다.

## 다음 글

[볼륨과 네트워크 다루기](../tui-volumes-networks/).
