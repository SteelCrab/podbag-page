이 가이드는 Podbag 0.4.0을 기준으로 합니다. 새로 시작한다면 컨테이너 하나를 실행하고 중지하는 것부터 해 보세요.

## 사용 방법 고르기 {#choose}

| 방법 | 쓰는 곳 | 잘 맞는 작업 |
|---|---|---|
| [데스크톱 앱 (GUI)](/ko/docs/gui/) | Podbag 창 | 버튼과 입력 폼으로 컨테이너를 관리합니다. |
| [명령줄 (CLI)](/ko/docs/cli/) | 시스템 터미널 | 명령을 실행하거나 스크립트로 작업을 반복합니다. |
| [터미널 화면 (TUI)](/ko/docs/tui/) | `podbag tui` | 터미널에서 목록을 보고 키보드나 마우스로 관리합니다. |

**이미지**는 앱을 실행하는 데 필요한 파일을 담습니다. **컨테이너**는 이미지를 바탕으로 만든 실행 환경입니다. **볼륨**은 컨테이너를 삭제한 뒤에도 파일을 보관합니다. **네트워크**는 컨테이너가 서로 통신할 경로입니다.

## 설치하기 {#install}

- **Linux**에서는 [설치 페이지](/ko/#install)에서 배포판에 맞는 앱 패키지를 받습니다. 엔진에는 Linux 5.12 이상과 cgroup v2가 필요합니다. 설치한 뒤 `podbag check`로 실행 요건을 확인합니다.
- **macOS**에서는 Apple silicon 또는 Intel에 맞는 DMG를 받습니다. 앱을 응용 프로그램 폴더로 옮깁니다. macOS가 첫 실행을 막으면 시스템 설정의 **개인정보 보호 및 보안**에서 `podbag`의 **그래도 열기**를 선택합니다. 앱은 Linux 가상 머신에서 컨테이너를 실행합니다.
- **Windows** 지원은 실험 단계입니다. 관리자 PowerShell에서 `wsl --install`을 실행하고 재시작합니다. CPU에 맞는 MSI를 설치하거나 릴리스의 실행 파일을 받습니다. 실행 파일 이름을 `podbag.exe`로 바꿨다면 그 폴더에서 `.\podbag.exe --version`을 실행합니다.

Linux와 macOS에서 CLI만 설치하려면 다음 명령을 실행합니다. 앱을 설치했다면 **설정 → 터미널 명령**에서도 `podbag`을 추가할 수 있습니다.

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

## 첫 컨테이너 실행하기 {#first-container}

**GUI**에서는 **컨테이너 → 컨테이너 실행**을 엽니다. 이미지에 `nginx:alpine`, 이름에 `podbag-web`, 포트에 호스트 `8080`과 컨테이너 `80`을 입력합니다. 실행한 뒤 컨테이너를 열고 포트를 확인합니다. 브라우저에서 [localhost:8080](http://localhost:8080/)을 엽니다. 실습이 끝나면 해당 컨테이너를 중지하고 삭제합니다.

**CLI**에서는 다음 명령을 실행합니다. 이 예시는 웹 서버를 내 컴퓨터에서만 열 수 있게 합니다.

```sh
podbag run -d --name podbag-web -p 127.0.0.1:8080:80 nginx:alpine
podbag ps
curl -I http://localhost:8080/
podbag logs podbag-web
```

페이지와 로그를 확인한 뒤 예제 컨테이너를 중지하고 삭제합니다.

```sh
podbag stop podbag-web
podbag rm podbag-web
```

**TUI**에서는 CLI 예제의 첫 줄을 실행한 뒤 `podbag tui`를 엽니다. `1`을 눌러 컨테이너 목록으로 이동합니다. `podbag-web`을 선택하고 `Enter`로 상세 정보, `l`로 로그를 봅니다. `x`로 중지하고 `d`로 삭제합니다. `?`는 키 목록을 엽니다.

## 같은 리소스가 보이게 하기 {#engine}

GUI와 TUI 상단에서 선택된 엔진을 확인합니다. `podbag ps`는 Podbag 엔진을 조회합니다. 앱이 Docker나 다른 엔진에 연결되어 있다면 해당 엔진의 리소스가 표시됩니다. `podbag engine status`로 앱이 선택한 엔진을 확인합니다.

`docker` 명령에는 별도의 연결 대상이 있습니다. `podbag system docker status`로 확인합니다. [명령줄 가이드](/ko/docs/cli/#docker)에서 연결과 복원 방법을 확인하세요.

## 다음 단계 {#next}

- 실행할 포트가 이미 사용 중이면 호스트 포트를 바꾸고 새 주소를 엽니다.
- 컨테이너가 바로 종료되면 `podbag ps -a`에서 종료 상태를 보고 `podbag logs <이름>`을 실행합니다.
- 처음부터 연습하려면 [컨테이너 기초](/ko/blog/container-basics/)를 시작합니다. 트레이닝은 개인 리소스와 분리된 실습 환경을 사용합니다.
