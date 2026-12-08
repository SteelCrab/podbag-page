---
title: "Git 브랜치 10개에서 같은 파일은 한 번만 저장하기"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [git, sandboxes, storage]
summary: "브랜치마다 300 MiB인 프로젝트에서 추가 디스크가 3,001.71 MiB에서 442.20 MiB로 줄었습니다. 첫 준비에는 13.11초가 더 걸렸습니다."
image: benchmark.png
image_alt: "Docker 워크트리와 PODBAG의 디스크, 파일 메모리, 준비 시간"
draft: false
---

PODBAG은 컨테이너 이미지에서 같은 파일을 찾아 한 번만 저장합니다. 브랜치 A에서 검색 기능을 고치는 동안 브랜치 B에서 테스트를 고친다면 어떨까요? 서로의 수정은 분리하면서 두 작업이 읽는 공통 파일을 디스크와 메모리에서 공유할 수 있는지 측정했습니다.

## 브랜치가 달라도 같은 파일을 읽는 방법 {#architecture}

Docker에서는 Git 워크트리를 브랜치마다 만들고 컨테이너에 하나씩 연결했습니다. PODBAG에서는 각 브랜치의 커밋을 읽기 전용 스냅샷으로 고정했습니다. 파일 내용과 Git 모드가 같으면 같은 파일을 참조합니다. 수정한 파일은 각 샌드박스에 따로 남습니다.

![워크트리 10개와 파일을 공유하는 Git 스냅샷 10개의 구조](architecture.png)

## 브랜치 10개의 실측값 {#results}

브랜치마다 300 MiB 중 285 MiB가 같고 15 MiB가 달랐습니다. 워크트리 10개에는 파일 데이터 3,000 MiB가 필요했습니다. PODBAG에는 공통 285 MiB와 브랜치별 150 MiB를 합해 435 MiB가 필요했습니다.

| 측정 항목 | Docker + Git worktree | PODBAG |
| --- | ---: | ---: |
| 추가 디스크 · 메타데이터 포함 (MiB) | {{n:3001.71}} | {{n:442.20}} |
| 읽은 파일의 메모리 · PSS (MiB) | {{n:3000.0}} | {{n:434.8}} |
| 첫 준비 (초) | {{n:4.83}} | {{n:17.94}} |
| 같은 브랜치 다시 준비 (초) | {{n:6.79}} | {{n:0.05}} |

추가 디스크는 85.3%, 작업 10개가 읽은 파일의 메모리는 85.5% 줄었습니다. PSS는 공유 메모리 페이지를 읽는 작업 수에 따라 나누어 계산합니다. 여기서는 추적 파일에 해당하는 페이지만 합산했습니다.

같은 Linux ARM64 VM(4 vCPU, 6 GiB, ext4)에 원본 저장소와 실행 이미지를 미리 준비했습니다. Docker 29.5.2와 PODBAG 0.5.2 기반 기능 브랜치에서 첫 준비와 재준비를 한 번씩 측정했습니다. 재준비 전에는 워크트리와 샌드박스를 삭제하고 PODBAG 스냅샷 캐시는 보존했습니다.

![Docker 워크트리와 PODBAG의 디스크, 파일 메모리, 준비 시간](benchmark.png)

별도 8 MiB 프로젝트에서 모델 작업 10개의 토큰 합계는 두 방식 모두 입력 903개, 출력 163개였습니다. 이 실험에서 줄어든 자원은 파일 저장 공간과 파일을 읽는 메모리였습니다.

## 브랜치를 선택하고 변경을 패치로 꺼내기 {#workflow}

Desktop의 Git sandboxes에서 Browse로 저장소를 열고 브랜치 이름을 검색합니다. 터미널에서는 저장소 안에서 `podbag tui`를 실행한 뒤 W를 누릅니다. 화면 예시에서 Desktop은 데모 데이터를 사용했고 TUI와 CLI는 Linux 엔진에서 실행했습니다.

![Desktop 샌드박스 목록](desktop.png)

![Desktop 브랜치 검색](desktop-branches.png)

![TUI 브랜치 선택](tui.png)

CLI에서는 현재 커밋으로 샌드박스를 열 수 있습니다. 작업을 마치면 패치를 원래 커밋에서 검사합니다. 이번 측정에서 내보낸 패치 20개가 모두 이 검사를 통과했습니다.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

![CLI 샌드박스 작업](cli.png)

[측정 원자료 (JSON)](measurements.json) · [기능 구현 PR](https://github.com/SteelCrab/podbag/pull/320)
