---
title: "두 번 배포한 같은 JAR, 디스크에는 몇 번 저장될까요?"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [Spring PetClinic, Docker, Podman, Podbag]
summary: "Spring PetClinic의 마이크로서비스 8개를 두 번 배포했습니다. 1분 42초 영상에서 같은 Java 라이브러리를 Docker, Podman, Podbag이 어떻게 저장하는지 살펴봅니다."
image: /images/petclinic-intro-ko.jpg
image_alt: "Spring PetClinic 비교 영상 재생 · 영어 음성, 한국어 자막"
---

고객 서비스와 방문 서비스는 모두 `spring-core-6.2.1.jar`를 읽습니다. 두 번째 배포를 위해 이미지를 다시 빌드했습니다. 이미지 레이어는 바뀌었지만 라이브러리의 내용은 같았습니다. 디스크에는 이 파일이 몇 개 남을까요?

[![Spring PetClinic 비교 영상 재생 · 영어 음성, 한국어 자막](/images/petclinic-intro-ko.jpg)](/media/petclinic-intro-ko.mp4)

## 디스크 사용량이 달라진 이유

이 Linux 테스트에서 두 릴리스를 저장하는 데 Docker는 2,970 MiB, Podman은 1,783 MiB를 썼습니다. composefs를 사용한 Podbag은 903 MiB를 썼습니다. Podbag은 서로 다른 레이어에도 내용이 같은 파일을 한 번만 저장했습니다. 두 서비스가 JAR의 같은 부분을 읽을 때는 Linux가 메모리에 올린 페이지도 함께 쓸 수 있었습니다.

0:43에는 디스크 사용량을 비교합니다. 0:58에는 컨테이너 100개를 실행한 상태에서 엔진 프로세스가 쓴 메모리를 보여줍니다. 1:10부터는 두 서비스가 같은 JAR를 읽는 경로를 따라갑니다.

[벤치마크 환경과 측정 결과 보기](https://github.com/SteelCrab/podbag/blob/931804aa3e911cce12b0328d7c26d29c7f854f84/docs/benchmarks-msa.md#results)
