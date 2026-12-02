---
title: "containerd 없는 Kind: Podbag으로 파드 30개를 444 MiB에"
date: 2026-12-02
author: steelcrab
categories: [engineering, benchmarks]
tags: [kind, kubernetes, k3s, cri, containerd]
summary: "Kind 클러스터의 파드를 노드의 containerd 대신 Podbag이 실행하게 했습니다. 파드 30개가 있는 노드의 메모리가 749 MiB에서 444 MiB로 줄었습니다. 그다음 Kubernetes 적합성 시험, 파드 1,000개, 8시간의 장애 시험을 했습니다."
image: card-ko.png
image_alt: "containerd 없는 Kind: Podbag으로 파드 30개를 444 MiB에"
draft: false
---

Kind 노드는 컨테이너입니다. 그 안에서 containerd가 파드를 실행합니다. Podbag에는 자체 CRI 서버인 `podbag cri serve`가 있습니다. CRI는 kubelet이 파드를 시작할 때 쓰는 인터페이스입니다. 그래서 한 가지를 물었습니다. Kind 노드의 파드를 Podbag이 실행하면 어떻게 될까요?

먼저 메모리를 측정했습니다. 그다음 이 결과를 믿을 수 있는지 시험했습니다. 이 선택은 지금 podbag main 브랜치에 실험 설정으로 들어 있고, 다음 릴리스에 포함됩니다.

## 노드에서 바뀌는 것

- **containerd를 쓸 때**: kubelet이 containerd를 호출합니다. 파드마다 shim 프로세스와 pause 프로세스가 생기고, 그다음 애플리케이션이 실행됩니다.
- **Podbag을 쓸 때**: kubelet이 `podbag cri serve`를 호출합니다. 파드마다 애플리케이션만 실행됩니다. 작은 프로세스 하나가 노드의 모든 컨테이너를 지켜봅니다.

그래서 파드 하나가 늘 때 containerd 노드에는 프로세스가 3개 늘고, Podbag 노드에는 1개 늡니다.

## Kind 클러스터의 메모리

노트북의 Linux VM · Ubuntu 26.04 · ARM64 · CPU 4개 · 3.8 GiB · kind v0.33.0 · `kindest/node` v1.35.8 · podbag 0.4.1 · 파드: `sleep`을 실행하는 `busybox:1.36`

두 열 모두 Podbag이 Kind 노드를 실행했습니다. 노드 안의 런타임만 바꿨습니다. 클러스터를 만들고 파드를 10개씩 늘렸습니다. 각 값은 시스템이 클러스터 때문에 쓰는 메모리이고, 3회 측정의 중앙값입니다.

| 클러스터 | 노드 안에 containerd | 노드 안에 Podbag |
|---|---:|---:|
| 노드 1개, 파드 없음 | {{n:492.8}} MiB | {{n:386.8}} MiB |
| 노드 1개, 파드 30개 | {{n:748.7}} MiB | {{n:444.2}} MiB |
| 노드 3개, 파드 없음 | {{n:711.4}} MiB | {{n:526.9}} MiB |
| 노드 3개, 파드 30개 | {{n:970.8}} MiB | {{n:584.6}} MiB |
| 파드 1개가 늘 때 | {{n:8.5}} MiB | {{n:1.9}} MiB |
| 워커 노드 1개가 늘 때 | {{n:109}} MiB | {{n:70}} MiB |

노드 1개에 파드 30개가 있을 때 클러스터의 메모리가 {{n:304.5}} MiB 적었습니다. 차이의 대부분은 파드에서 나옵니다. 파드 하나의 비용이 {{n:8.5}} MiB에서 {{n:1.9}} MiB로 줄었습니다.

## 믿을 수 있을까?

숫자가 작은 것만으로는 부족합니다. 런타임은 정확해야 하고, 몇 시간이 지나도 정확해야 합니다. 그래서 AWS에 노드 4개짜리 k3s 클러스터 두 개를 만들었습니다. 하나는 k3s의 containerd로 파드를 실행했습니다. 다른 하나는 `podbag cri serve`로 실행했습니다. 장비와 k3s 버전은 같았습니다.

m7i-flex.large 8대 · x86_64 · 2 vCPU · 8 GiB · Ubuntu 26.04.1 LTS · Linux 7.0.0-1018-aws · k3s v1.37.2+k3s1 · containerd 2.3.7-k3s1 · Podbag: 2026-12-01의 main 브랜치 빌드, 모두 [18aeb37](https://github.com/SteelCrab/podbag/commit/18aeb37cfd7baf673e0ffea88fff52e0ffa0dcbf)에 포함

### 적합성 시험과 실제 애플리케이션

- **Kubernetes 적합성 시험**: Podbag은 462개 가운데 461개를 통과했습니다. 실패한 1개는 API 서버를 확인하는 시험이고, containerd 클러스터에서도 실패했습니다.
- **CRI 검증** (critest v1.37.0): 117개가 통과했고 실패는 없었습니다.
- **실제 애플리케이션**: 13개 확인 항목을 모두 통과했습니다. 웹 롤아웃, Redis, 파드를 다시 시작해도 데이터가 남는 볼륨을 쓰는 PostgreSQL, ConfigMap, Secret, Service DNS, 파드 20개짜리 Job, 로그, CronJob, port-forward를 확인했습니다. 부하를 주면서 한 롤링 업데이트에서는 요청 532개 가운데 0개가 실패했습니다.

### 파드 300개, 그다음 {{n:1000}}개

노드 4개에 파드 300개를 시작하고 지웠습니다. 그다음 Job 하나가 짧은 파드 {{n:1000}}개를 한 번에 25개씩 실행했습니다. 아래 표의 "런타임"은 노드 하나에 있는 컨테이너 런타임의 프로세스들입니다. PSS는 프로세스가 쓰는 메모리이고, 함께 쓰는 페이지는 한 번만 셉니다.

| 측정 | containerd | Podbag |
|---|---:|---:|
| 파드 300개 준비 | {{n:21}} s | {{n:15}} s |
| 파드 300개 삭제 | {{n:15}} s | {{n:14}} s |
| 짧은 파드 {{n:1000}}개 완료 | {{n:138}} s | {{n:105}} s |
| 노드당 런타임 프로세스, 파드 0 → 75개 | 3–9 → 153–159 | 2 → 2 |
| 노드당 런타임 메모리(PSS), 파드 0 → 75개 | 135–149 → 575–596 MiB | {{n:6.8}}–{{n:9.7}} → {{n:6.8}}–{{n:9.7}} MiB |
| 노드당 런타임이 연 파일, 파드 0 → 75개 | 61–181 → {{n:3012}}–{{n:3126}} | 22–37 → 402–407 |

두 클러스터 모두 파드 {{n:1000}}개가 전부 성공했습니다. 시험이 끝난 뒤 Podbag은 아무것도 남기지 않았습니다. cgroup, 마운트, 네트워크 네임스페이스, 연 파일이 시험 전과 같았습니다.

### 장애가 있는 8시간

각 클러스터는 8시간 동안 Service를 통해 HTTP 요청을 처리하고 PostgreSQL에 행을 썼습니다. 스크립트가 5분마다 노드 하나에 장애를 냈고, 모두 93번이었습니다. 웹 서버 프로세스 종료(23), 런타임 종료(16), kubelet 재시작(16), 컨테이너를 지켜보는 프로세스 종료(16), 노드를 서버에서 30초 동안 차단(15), 노드 재부팅(7)입니다.

| 측정 | containerd | Podbag |
|---|---:|---:|
| 보낸 요청 | {{n:133440}} | {{n:132857}} |
| 실패한 요청 | {{n:0.27}}% | {{n:0.26}}% |
| 실패한 데이터베이스 쓰기 | {{n:2831}}개 가운데 27개 | {{n:2832}}개 가운데 19개 |
| 노드당 런타임 메모리(PSS) | 132–193 MiB | {{n:7}}–{{n:9.5}} MiB |
| 노드당 런타임이 연 파일 | 60–181 | 27–32 |

끝났을 때 노드 4개가 모두 준비 상태였고 모든 파드가 실행 중이었습니다. 응답을 받은 데이터베이스 쓰기는 모두 테이블에 있었습니다. Podbag의 메모리와 연 파일은 8시간 동안 늘지 않았습니다.

## 사용하는 방법

이 선택은 실험 기능이고, 기본값은 그대로 containerd입니다.

```sh
podbag kube create --runtime podbag
kubectl get nodes -o wide      # CONTAINER-RUNTIME에 podbag://이 나옵니다
```

- Podbag Desktop과 TUI에서는 로컬 클러스터를 만들 때 **파드 런타임**에서 **Podbag (실험 기능)**을 선택합니다.
- macOS에서는 Podbag VM이 필요하고, Linux에서는 root로 실행하는 Podbag 엔진이 필요합니다.
- 노드는 Kind의 기본 노드 이미지를 그대로 씁니다. Podbag이 각 노드에 작은 파일 4개를 마운트하므로, 노드 이미지를 만들지 않습니다.
- 초기화(reset)를 해도 선택은 유지됩니다.

[GitHub의 변경 내용](https://github.com/SteelCrab/podbag/pull/252) · [Kind](https://kind.sigs.k8s.io/) · [k3s](https://k3s.io/) · [critest](https://github.com/kubernetes-sigs/cri-tools) · [Kubernetes 적합성](https://github.com/cncf/k8s-conformance)
