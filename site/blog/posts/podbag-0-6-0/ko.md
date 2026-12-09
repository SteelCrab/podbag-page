---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "Git 브랜치마다 독립된 샌드박스를 만들고, AWS 프로바이더 파일을 공유하며 Terraform을 실행합니다. Windows와 Linux 엔진은 유휴 상태에서 수면 모드로 전환됩니다."
image: card-ko.png
image_alt: "Podbag 0.6.0"
draft: false
---

여러 코딩 에이전트가 같은 Git 작업 트리를 동시에 수정하면 서로의 변경 사항이 충돌할 수 있습니다. Podbag 0.6.0에 Git 스냅샷 샌드박스, Terraform 작업 기능, Windows와 Linux의 엔진 수면 모드가 추가됐습니다.

## Git 스냅샷으로 브랜치별 작업 공간 만들기 {#git-sandboxes}

로컬 브랜치나 커밋에서 샌드박스를 만들 수 있습니다. 내용과 Git 파일 모드가 동일한 추적 파일은 스냅샷 간에 저장 공간을 공유하며, 각 작업 공간의 변경 사항은 독립적으로 유지됩니다.

Desktop에서 **Git 샌드박스**를 열고 **새 샌드박스**를 선택해 저장소와 브랜치 또는 커밋을 지정합니다. TUI에서는 `W`를 누릅니다. 선택한 작업 공간에서 MCP 설정을 복사해 코딩 에이전트를 연결할 수도 있습니다.

![Podbag Desktop의 Git 샌드박스 화면과 선택한 브랜치](/images/git-sandboxes/desktop.png "예제 작업 공간을 사용한 개발 미리보기 화면입니다.")

Git 저장소에서 현재 커밋으로 작업 공간을 만들고 파일을 수정한 뒤 변경 사항을 패치로 내보낼 수 있습니다.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

패치는 원래의 기준 커밋에서 검사하고 적용합니다. 패치 내보내기를 위해 저장소를 유지해 주세요. 스냅샷에는 선택한 커밋의 추적 파일이 들어갑니다. 커밋하지 않은 작업이나 서브모듈에는 `--workspace`로 디렉터리 샌드박스를 사용할 수 있습니다.

Linux ARM64에서 기능 개발 빌드로 브랜치 10개를 각각 300 MiB로 구성해 측정한 결과, 스냅샷의 추가 디스크 사용량은 {{n:442.20}} MiB였습니다. 저장 공간, 메모리, 작업 공간 생성 시간은 [10개 브랜치 벤치마크](/blog/git-sandbox-worktree-benchmark/)에서 확인할 수 있습니다.

## AWS 미러를 공유하는 Terraform {#terraform}

Podbag은 엔진에서 Terraform 1.10.0을 실행합니다. AWS 프로바이더 버전이 같은 프로젝트는 로컬 미러에서 검증된 파일을 재사용할 수 있습니다. Terraform 화면에는 프로젝트 파일의 전체 크기와 미러의 실제 디스크 사용량이 표시됩니다.

![Podbag Desktop의 Terraform 명령과 미러 디스크 사용량](terraform-mirror.png "예제 미러 데이터를 사용한 개발 미리보기 화면입니다.")

Terraform 프로젝트 폴더에서 다음 명령을 실행하거나 Desktop의 **Terraform**을 엽니다. Podbag TUI에서는 `T`를 누릅니다.

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[Terraform 프로바이더 미러 벤치마크](/blog/terraform-aws-provider-mirrors/)를 확인해 보세요.

## 수면 모드와 Windows TUI {#platforms}

- Windows의 WSL 기반 엔진과 필요할 때 시작되는 Linux 서비스가 유휴 상태에서 수면 모드로 전환되고 다음 컨테이너 명령에 자동으로 깨어납니다. 실행 중인 워크로드가 있으면 엔진은 계속 동작합니다.
- Windows Console Host에 맞는 아이콘, 테두리, 키 안내 문자를 TUI에 표시합니다.

## 업데이트와 다운로드 {#downloads}

0.5.0 이후 두 릴리스에서도 업데이트 기능이 개선됐습니다.

- 0.5.1부터 `podbag upgrade`로 CLI와 설치된 Desktop의 버전을 함께 확인하고 업데이트할 수 있습니다.
- 0.5.2에서 x86-64와 ARM64용 [NixOS flake 지원](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos)이 추가됐고, Desktop은 새 버전이 있을 때 업데이트 컨트롤을 표시합니다.

기존 설치를 업데이트할 때는 다음 명령을 사용합니다.

```sh
podbag upgrade
podbag --version
```

Linux CLI는 빌드별 파일명이 구분되어 있습니다. glibc 바이너리는 Debian 12에서 빌드되고, musl 바이너리는 정적으로 링크됩니다.

| Linux 빌드 | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| 정적 musl | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

두 빌드 모두 [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS)로 검증할 수 있습니다. [crates.io](https://crates.io/crates/podbag/0.6.0)에서도 `cargo install podbag --version 0.6.0 --locked`로 CLI를 설치할 수 있습니다.

[Podbag 0.6.0 다운로드](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [전체 변경 기록](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)
