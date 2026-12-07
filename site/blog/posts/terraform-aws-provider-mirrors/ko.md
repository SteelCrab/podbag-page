---
title: "Terraform 미러 세 개에서 AWS 프로바이더 한 벌을 쓰는 방법"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "프로젝트 세 개가 일반 미러를 쓰면 디스크를 985.77 MiB 사용했습니다. 각 미러의 경로를 유지하고 같은 파일을 하드 링크로 연결하자 328.64 MiB를 사용했습니다."
image: architecture.png
image_alt: "AWS 클라우드 안의 서울·도쿄 VPC와 클라우드 밖의 Terraform 실행기 및 프로바이더 볼륨."
draft: false
---

PODBAG은 컨테이너 이미지의 파일을 개별적으로 관리합니다. 여러 이미지에 내용이 같은 파일이 있으면 한 번만 저장합니다. Terraform을 운용할 때도 이 방식을 활용할 수 있겠다고 생각했습니다.

서울과 도쿄에 각각 배포하더라도 실행 플랫폼과 AWS 프로바이더 버전이 같다면, 두 프로젝트가 받는 프로바이더 파일은 같습니다. 프로젝트마다 미러 경로는 따로 두고 같은 파일을 가리키게 하면 어떨까요? 디스크에는 한 벌만 저장하고, 운영체제도 RAM에 올린 파일을 다시 쓸 수 있을 겁니다. 이 가설을 확인하려고 세 프로젝트에서 디스크 사용량, 파일 캐시, Terraform 실행 메모리를 따로 측정했습니다.

## 프로바이더 파일은 어디에 있습니까?

개발 서울, 운영 서울, 운영 도쿄는 각각 독립된 Terraform 루트입니다. 각 루트는 VPC 하나와 인바운드·아웃바운드 규칙이 비어 있는 앱 보안 그룹 하나를 만듭니다. AWS 밖의 실행기는 공식 Terraform 이미지 하나를 사용합니다. 등록 스크립트는 잠금 파일로 패키지를 검증하고 파일의 해시를 계산합니다. 같은 내용의 파일을 프로젝트별 미러에 하드 링크로 연결합니다. 각 프로젝트는 볼륨을 읽기 전용으로 연결합니다.

![AWS 클라우드 안의 서울·도쿄 VPC와 클라우드 밖의 Terraform 실행기 및 프로바이더 볼륨.](architecture.svg)

## 디스크, 파일 캐시, 실행 메모리

Apple M5에서 Docker와 PODBAG에 각각 5 vCPU와 6 GiB의 Linux ARM64 VM을 할당했습니다. Terraform 1.10.0과 AWS 프로바이더 5.0.0을 사용했습니다. Linux 실험 파일의 캐시만 비우고 루트 세 개를 차례로 초기화했습니다. 같은 inode의 상주 페이지는 한 번만 셌습니다. 일반 미러는 328.56 → 657.12 → 985.69 MiB로 늘었습니다. 하드 링크 방식은 328.56 MiB를 유지했습니다.

| Linux 미러 | 디스크 · MiB | 파일 캐시 · MiB | plan 최대 RSS · MiB |
| --- | ---: | ---: | ---: |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:401.11}} |
| PODBAG | {{n:985.77}} | {{n:985.69}} | {{n:434.85}} |
| PODBAG · hard links | {{n:328.64}} | {{n:328.56}} | {{n:432.81}} |

RSS는 루트별로 Terraform과 자식 프로세스가 사용한 메모리의 최고 관측값을 구한 뒤 중앙값을 낸 수치입니다. RSS와 파일 캐시는 일부 겹칩니다. 하드 링크를 사용해도 plan에는 약 433 MiB가 필요했습니다. 전용 경로가 필요 없으면 공용 Terraform 미러 하나로도 파일을 한 벌만 저장할 수 있습니다. 같은 종류의 파일시스템을 쓰는 Docker 볼륨에도 하드 링크를 적용할 수 있습니다.

macOS 호스트 Terraform은 미러 세 개에 1,166.39 MiB를 사용했고 plan 최대 RSS의 중앙값은 399.97 MiB였습니다. 호스트는 파일을 복사한 직후 이미 캐시가 채워져 있었습니다. AWS CLI에는 Terraform 프로바이더가 필요하지 않습니다. AWS CLI 설치 용량은 199.64 MiB였고, VPC 조회 후 설치 파일 중 31.94 MiB가 RAM에 남았습니다. 이 읽기 전용 명령의 최대 RSS 중앙값은 127.48 MiB였습니다.

## 실제 AWS 생성과 삭제

각 방식은 세 루트에서 각각 VPC 하나와 앱 보안 그룹 하나를 생성한 뒤 삭제했습니다. 아래 값은 루트별 1회, 총 3회 측정의 합입니다. Terraform은 init·plan·apply·destroy를 포함합니다. AWS CLI는 직접 생성·삭제한 명령 시간입니다. 별도 검증 조회와 다운로드 시간은 제외했습니다.

| 방식 | 생성 · 초 | 삭제 · 초 | 전체 · 초 |
| --- | ---: | ---: | ---: |
| AWS CLI | {{n:10.23}} | {{n:5.73}} | {{n:15.96}} |
| Terraform CLI | {{n:13.46}} | {{n:13.94}} | {{n:39.24}} |
| Docker | {{n:13.20}} | {{n:13.34}} | {{n:32.20}} |
| PODBAG | {{n:12.75}} | {{n:12.62}} | {{n:29.76}} |
| PODBAG · hard links | {{n:14.05}} | {{n:13.65}} | {{n:32.41}} |

실험용 VPC 15개와 앱 보안 그룹 15개를 모두 삭제했습니다. 서울과 도쿄에서 해당 VPC ID에 연결된 라우팅 테이블, 네트워크 ACL, 보안 그룹, 네트워크 인터페이스의 잔여 개수도 각각 0개였습니다.

## 예제 실행

오프라인 검증부터 실행합니다. 팀 배포 예제는 루트별 S3 상태 키, S3 잠금, KMS 암호화, 계정 ID 검사, 단기 역할 자격 증명을 사용합니다. 실제 생성·삭제 실험은 로컬 상태로 측정했습니다. S3 백엔드 성능은 별도입니다.

```sh
cd dev/bench/terraform-aws
export TF_MIRROR_VOLUME=tf-aws-example
./prepare.sh "$TF_MIRROR_VOLUME"
podbag run --rm --network none -v "$PWD:/lab:ro" -v "$TF_MIRROR_VOLUME:/store:ro" \
  --entrypoint /bin/sh docker.io/hashicorp/terraform:1.10.0 /lab/tests/offline.sh
```

[예제와 실행 방법](https://github.com/SteelCrab/podbag/tree/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws) · [원본 측정값](https://github.com/SteelCrab/podbag/blob/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws/measurements.json) · [AWS 보안 지침](https://docs.aws.amazon.com/prescriptive-guidance/latest/terraform-aws-provider-best-practices/security.html) · [AWS 아키텍처 아이콘](https://aws.amazon.com/architecture/icons/)
