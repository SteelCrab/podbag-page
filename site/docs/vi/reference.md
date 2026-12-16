Trang này tóm tắt cấu hình và phạm vi tương thích của engine Podbag 0.6.1. Xem bảng API đầy đủ và ví dụ bổ sung trong [bản tham khảo tiếng Anh](https://podbag.dev/docs/reference/).

## Tra cứu lệnh {#commands}

[Hướng dẫn CLI](/docs/cli/) liệt kê các lệnh công khai và tùy chọn chính. Dùng `podbag <lệnh> --help` để xem đối số của phiên bản đã cài. Dùng `podbag vm --help` để xem lệnh máy ảo.

## Sandbox cho tác vụ lập trình {#coding-task-sandboxes}

`podbag sandbox create --name <name> --image <image>` tạo container mới có không gian làm việc riêng, ghi được trong `/workspace`: bản sao của một thư mục (`--workspace <dir>`) hoặc một commit của kho Git cục bộ (`--repo`). Tạo một sandbox cho mỗi tác vụ. `podbag sandbox exec <name> -- <command>` chạy lệnh trong đó và trả về mã thoát. Sandbox không có mạng trừ khi bạn thêm `--network`. Theo mặc định, sandbox bỏ mọi capability và có một CPU, 1 GiB bộ nhớ và 256 tiến trình. Bản sao gồm cả tệp ẩn, nên hãy để bí mật bên ngoài thư mục. `sandbox stop` giữ lại tệp, `sandbox export` ghi tệp thành tar và `sandbox rm` xóa sandbox. Thư mục nguồn không thay đổi.

### Sandbox từ commit Git {#sandboxes-from-git-commits}

`podbag sandbox create --name <name> --image <image> --repo <repository> --ref <ref>` tạo sandbox từ cây đã commit của một kho Git cục bộ. Tham chiếu mặc định là `HEAD`. `podbag sandbox branches --repo .` liệt kê các nhánh. `podbag sandbox list` liệt kê sandbox và revision đã ghim. Các tệp giống nhau có cùng chế độ Git dùng chung bộ nhớ lưu trữ giữa các snapshot. Mỗi sandbox giữ thay đổi riêng. Snapshot chứa tệp được Git theo dõi, bit thực thi và liên kết tượng trưng. Submodule và đường dẫn không phải UTF-8 cần sandbox thư mục (`--workspace`). `podbag sandbox patch <name>` ghi các phần thêm, sửa và xóa thành bản vá Git kèm ID của commit gốc. Áp dụng bản vá lên đúng commit gốc đó. Engine cần Git trong `PATH`; trên macOS, VM Podbag cung cấp Git. Trong Desktop, mở **Sandbox Git**. Trong TUI, nhấn `W` khi dùng engine cục bộ.

Để kết nối tác nhân lập trình qua MCP, chọn **Sao chép cấu hình MCP** trong Desktop. Hoặc chạy `podbag sandbox mcp --sandbox <name>` cho một không gian làm việc, hay `podbag sandbox mcp --repo <path>` để tác nhân cũng có thể liệt kê nhánh và tạo không gian làm việc. `--check` kiểm tra đích trước khi bạn khởi động máy khách. Tác nhân truyền lệnh dưới dạng mảng `argv`. Mỗi lần chạy trả về mã thoát cùng tối đa 64 KiB stdout và 64 KiB stderr. Không gian làm việc mới dùng `python:3.13-alpine` nếu không có `--image`, và không có mạng.

## Cách container chạy {#how-containers-run}

Khi container đầu tiên chạy, tiến trình keeper của người dùng quản lý nhật ký và việc thoát. Mặc định keeper đóng sau 10 giây kể từ khi container cuối dừng. Namespace Linux cách ly container. Chế độ không có quyền root còn dùng namespace người dùng.

Dùng `--restart` với `no`, `always`, `unless-stopped` hoặc `on-failure[:max]`. Dùng `--health-cmd` và các tùy chọn khoảng cách, thời gian chờ và thử lại để kiểm tra tình trạng. `--no-healthcheck` cũng tắt kiểm tra có sẵn trong image. Kiểm tra tình trạng và chính sách khởi động lại hoạt động riêng.

`podbag logs` đọc nhật ký cục bộ. `--log-driver=syslog` hoặc `--log-driver=journald` còn chuyển tiếp dòng mới. Máy hoặc VM chạy engine phải kết nối được với đích.

## Lưu trữ và nén image {#images}

Các image dùng chung tệp có nội dung giống nhau. Khi có quyền root trên Linux và kernel phù hợp, engine dùng EROFS và composefs để truy cập tệp. Hệ thống khác có thể dùng cây liên kết cứng. Dùng `podbag system verify` để kiểm tra hàm băm của tệp đã lưu.

Nén tự động mặc định tắt. Bật bằng `podbag system compression idle --after 7d`. Image được container tham chiếu nằm ngoài phạm vi nén. Dùng `system compress` để nén hoặc `system decompress <image>` để giải nén trước khi dùng. Lần đầu tạo container từ image đã nén cần thêm thời gian giải nén.

## Registry {#registries}

`podbag login <host>` và `logout` dùng chung thông tin xác thực với Docker CLI. Có thể truyền mật khẩu hoặc token với `--password-stdin`. Dùng `pull` để tải. Khi tải lên, đặt tên có chứa registry đích với `tag` rồi dùng `push`.

### Proxy registry {#registry-proxies}

Chọn engine Podbag cục bộ trên Linux hoặc macOS và mở cấu hình proxy registry. Có thể dùng môi trường của engine, kết nối trực tiếp hoặc chỉ định proxy HTTP(S). URL proxy chỉ chứa địa chỉ. VM trên macOS phải truy cập được proxy. Ứng dụng trong container và BuildKit dùng cấu hình proxy riêng.

## Dựng image {#builds}

`podbag build -t app:1 .` dùng Dockerfile ở thư mục hiện tại. Dùng `.dockerignore` để loại tệp, `--target` để chọn giai đoạn và `--no-cache` để bỏ qua cache. Trên Linux, `--buildkit` hỗ trợ nhiều nền tảng, đầu ra cục bộ hoặc OCI, bí mật khi dựng, chuyển tiếp SSH và cache ngoài. `commit` ghi thay đổi thành image. `export` lưu tệp trong container thành tar.

## Chẩn đoán {#checks}

`podbag info` hiện phiên bản engine, số container theo trạng thái, số image, lưu trữ và tài nguyên hệ thống. `podbag info --json` in cùng báo cáo như `GET /info` của Docker API. `podbag check` kiểm tra máy có thể chạy container. `podbag check-image <image>` kiểm tra mức tương thích CPU và thư viện C của chương trình. Khi tệp lưu trữ bị hỏng, `system verify --fix` xóa image không dùng có tham chiếu tệp đó. Sau đó tải hoặc nạp lại image.

## Volume và trình điều khiển {#volumes}

`-v name:/dir` gắn volume có tên, `-v /dir` tạo volume vô danh, còn `-v ./src:/dir:ro` gắn thư mục chỉ đọc. `--tmpfs` dùng hệ thống tệp trong bộ nhớ. Dùng `nocopy` để bỏ sao chép tệp của image vào volume cục bộ trống trong lần gắn đầu. Container đã dừng vẫn có thể giữ tham chiếu và ngăn việc xóa volume.

Với quyền root và máy khách NFS trong kernel, `volume create --opt type=nfs` tạo volume NFS. Có thể cấu hình trình điều khiển Docker v1 tin cậy qua Unix socket rồi chọn bằng `volume create --driver`.

## Giới hạn tài nguyên và bảo mật {#limits-and-security}

`--memory`, `--cpus` và `--pids-limit` dùng cgroup Linux. Ở chế độ không root, cần ủy quyền cgroup từ phiên người dùng systemd. `--read-only`, `--cap-drop` và `--security-opt no-new-privileges` giúp giới hạn quyền. `--privileged` giảm cách ly. Chỉ dùng cho container cần chế độ này. Thiết bị và GPU cần quyền root trên Linux cùng trình điều khiển phù hợp. `--device-cgroup-rule 'c 189:* rmw'` cho phép thiết bị theo loại và số, ví dụ thiết bị USB cắm vào sau. Tùy chọn này cần engine Linux chạy bằng root.

## Theo dõi và thay đổi container đang chạy {#watch-and-change-containers}

Dùng `stats` để xem CPU, bộ nhớ, mạng, đĩa và `top` để xem tiến trình. `pause` và `unpause` tạm dừng hoặc tiếp tục. Dùng `rename` để đổi tên và `update` để chỉnh giới hạn được hỗ trợ hoặc chính sách khởi động lại.

## Mạng {#networks}

Chọn bridge mặc định, `host`, `none` hoặc bridge có tên. Container trong cùng bridge tìm nhau bằng tên hoặc bí danh. Dùng `-p` để mở cổng TCP hoặc UDP. Đặt IP của máy là `127.0.0.1` để chỉ mở cổng trên máy. Dùng `--add-host`, `--dns` và `--dns-search` để cấu hình phân giải tên. `host-gateway` trỏ vào cổng mạng của máy chủ.

### Cài đặt mạng Desktop {#desktop-network-settings}

Chọn Podbag cục bộ và mở **Cài đặt → Mạng**. Đặt subnet IPv4, IPv6 mặc định và DNS tích hợp. Subnet áp dụng khi bridge mặc định được tạo lần đầu. Bộ lọc DNS có thể lọc truy vấn A hoặc AAAA. Container nhận cấu hình mới khi khởi động lại. Máy chủ DNS đặt rõ ràng sẽ bỏ qua DNS tích hợp.

## Docker Engine API và Compose {#docker-api}

`podbag system service` phục vụ API 1.47 trên Unix socket và hỗ trợ máy khách từ 1.24. Theo mặc định, dịch vụ Linux ngủ sau 60 giây không có việc của engine. Container đang chạy và lệnh đang thực hiện giữ dịch vụ thức, và lệnh Podbag tiếp theo sẽ đánh thức nó. Đặt `PODBAG_ENGINE_IDLE` theo giây trước khi dịch vụ khởi động (`0` tắt chế độ ngủ). Nếu đặt rõ `--timeout`, giá trị này tính thời gian không có kết nối nào đang mở. Dùng `system docker use` để đổi context và `system docker restore` để khôi phục. `DOCKER_HOST` có ưu tiên cao hơn. Docker CLI trên Windows chưa kết nối được qua socket với engine WSL của Podbag.

### Compose {#docker-compose}

Trên Linux và macOS, Podbag tự dựng và chạy dự án Compose. Nếu `docker compose version` thành công, `podbag compose` tiếp tục dùng plugin đó. Nếu không, lệnh này dùng các lệnh tích hợp. Cả hai đều dùng socket của Podbag và không đổi Docker context. `PODBAG_COMPOSE_PROVIDER=native` buộc dùng lệnh tích hợp. Giá trị `docker` yêu cầu plugin, và `up` ở chế độ attached cần plugin này. Hãy dùng cùng một trình cung cấp trong suốt vòng đời của dự án, vì mỗi trình cung cấp quản lý tài nguyên riêng. Các lệnh tích hợp gồm `version`, `config`, `build`, `up`, `down`, `ps`, `logs`, `exec` và `run`. Các lệnh này khởi động dịch vụ Linux hoặc VM macOS khi cần. Chúng gộp nhiều tệp `-f` và tệp ghi đè, mở rộng biến từ shell và `.env`, và hỗ trợ `env_file`, `--env-file`, profile, build context cục bộ và từ xa (tệp nén HTTP(S) và URL Git), mạng và volume của dự án, kiểm tra tình trạng, chính sách khởi động lại và điều kiện `depends_on`. `up -d --build` dựng lại trước. `config -q` kiểm tra mà không in bí mật. Dùng `docker cp` để sao chép tệp. Docker plugin, chế độ PID của máy chủ và dải cổng có giới hạn. Kiểm tra các tính năng mà tệp Compose thật của bạn dùng trước khi triển khai.

### buildx {#buildx}

Dùng trình điều khiển `docker-container` để chạy BuildKit. Dùng `--load` để nạp kết quả vào engine cục bộ. Trên Linux, chạy `podbag system service --buildkit` để bật BuildKit được quản lý. Nền tảng, đầu ra và cache phụ thuộc cách dựng.

## Engine trong GUI và TUI {#tui-and-gui}

Cả hai là máy khách Docker API. Có thể kết nối Podbag, Docker, Podman, Kiri, Docker context hoặc socket tùy chỉnh. Kiểm tra đích trước khi thay đổi tài nguyên. [Hướng dẫn GUI](/docs/gui/) · [Hướng dẫn TUI](/docs/tui/)

### Dự án Terraform {#terraform-projects}

`podbag terraform init --aws-version 5.0.0`, `podbag terraform validate` và `podbag terraform plan` chạy Terraform trong thư mục hiện tại hoặc thư mục đặt bằng `--project`. Mỗi dự án nhận một bản sao trình cung cấp AWS chỉ đọc, và các dự án dùng lại những tệp đã xác minh. CLI, TUI (`T` hoặc **Thao tác → Terraform**) và Desktop (**Terraform**) dùng chung một bản sao cục bộ. Sau `init`, hai thanh so sánh tổng kích thước tệp của dự án với dung lượng đĩa đã cấp phát cho bản sao. Dùng `--aws-version ''`, hoặc xóa phiên bản trong TUI hay Desktop, để dùng cách cài trình cung cấp thông thường của dự án.

### Di chuyển giữa engine hoặc cụm Kubernetes {#migrate-between-engines-or-kubernetes-clusters}

Có thể sao chép image có tag, volume cục bộ và container đã dừng giữa các engine. Kiểm tra tên trùng ở đích. Giữa các cụm, có thể sao chép Pod độc lập, Service, Deployment và PVC có hệ thống tệp. Tạo lại Route của OpenShift ở đích. Kiểm tra kết quả xác minh sau khi sao chép.

### Cụm phát triển cục bộ {#local-development-cluster}

Các gói Desktop có sẵn Kind. Cài `kubectl` trên máy, và cài Docker CLI trên macOS. Trong Desktop, mở **Kubernetes** rồi chọn **Thêm cụm**. Trong TUI, nhấn `F6`. Trong CLI, chạy `podbag kube create`. Chọn phiên bản Kubernetes và số nút. API lắng nghe trên loopback và Podbag giữ kubeconfig riêng. Trên macOS, VM Podbag là engine mặc định. Trong **Runtime của pod**, containerd là mặc định. **Podbag (thử nghiệm)** chạy pod bằng `podbag cri serve`. Tùy chọn này cần VM Podbag trên macOS hoặc engine Podbag chạy bằng root trên Linux, và mỗi lần tạo sẽ tải khoảng 560 MB image hệ thống. Đặt lại hoặc xóa cụm sẽ xóa dữ liệu.

### Phân tích bảo mật image {#image-security-analysis}

Cài Trivy rồi mở **Bảo mật → Quét ảnh**. Desktop xuất image đã chọn thành tệp tạm cho Trivy cục bộ. Lần quét đầu và lúc cập nhật cơ sở dữ liệu cần mạng. Ứng dụng xóa tệp tạm sau khi hoàn tất.

### Tiện ích mở rộng Desktop {#desktop-extensions}

Cài tệp kê khai JSON mã hóa UTF-8. Phiên bản 1 dùng `apiVersion`, `id`, `name`, `version`, `description` và `content`. Có thể hiện tiêu đề, văn bản, danh sách và mã. Phần `engineSummary` cần quyền riêng để đếm tài nguyên.

### Mô hình cục bộ {#local-models}

Cài Ollama và khởi động trình chạy trong **Mô hình**. Tải mô hình rồi nhập lời nhắc. Trình chạy lắng nghe trên loopback. Dỡ mô hình để giải phóng bộ nhớ. Dừng trình chạy sẽ kết thúc việc đang làm.

## Chế độ Swarm {#swarm-mode}

`podbag swarm init` tạo một nút quản lý. `podbag service create` và `podbag service scale` chạy các bản sao dưới dạng container. Nút Podbag và Docker Engine có thể tham gia cùng một Swarm với vai trò nút quản lý hoặc worker. Khi một worker dừng, tác vụ của nó khởi động trên các nút khác. `podbag node`, `podbag stack`, `podbag secret` và `podbag config` quản lý phần còn lại. Mạng dịch vụ giữa các máy và ingress routing mesh cần nút Linux chạy bằng root. `podbag swarm worker-add` vẫn đăng ký worker Linux qua SSH.

## Runtime nút Kubernetes {#kubernetes}

Chạy `podbag cri serve` với quyền root trên Linux và nối kubelet tới Unix socket CRI. CNI tạo mạng cho Pod. Hỗ trợ vòng đời Pod và container, `kubectl logs`, `exec`, `attach -it`, kiểm tra tình trạng và thống kê. Pod có `hostUsers: false` có namespace người dùng riêng trên Linux 6.15 trở lên. Hồ sơ seccomp, AppArmor và SELinux, mount `Bidirectional`, image volume, handler RuntimeClass như runc hoặc crun, và checkpoint CRIU cũng hoạt động. Chưa hỗ trợ checkpoint của một số pod và image checkpoint OCI.

## Máy ảo Linux trên macOS {#macos}

Podbag chỉ hỗ trợ macOS trên Apple silicon. Podbag chạy container trong VM Linux arm64 và tải image `linux/arm64`. VM không có Rosetta. Trên máy Mac Intel, dùng Podbag 0.6.0. Quản lý VM bằng `podbag vm start`, `stop`, `restart` và `status`. Dùng `vm set` để đặt CPU, bộ nhớ, thời gian chờ và thư mục chia sẻ. Dùng `vm storage` để xem đĩa, `grow` để mở rộng và `move` để di chuyển. VM tắt 60 giây sau khi container cuối cùng dừng. Khi đó Podbag Desktop và TUI hiển thị **Chế độ ngủ**, và lệnh container tiếp theo sẽ bật lại VM. Ứng dụng chỉ theo dõi sự kiện, như Docker Desktop, không giữ VM chạy.

### Thư mục đồng bộ {#synchronized-shares}

Đặt dự án trong thư mục đã chia sẻ với VM. Thêm từ Cài đặt hoặc bằng `podbag vm sync add`, rồi gắn volume `podbag-sync-<name>`. Nếu hai bên chỉnh cùng tệp theo cách khác nhau, hệ thống báo xung đột. Tệp thường bị thay thế hoặc xóa được giữ trong `.podbag-sync-recovery/` ở đích.

## WSL 2 trên Windows {#windows-experimental}

Hỗ trợ đang thử nghiệm. Engine Linux chạy trong bản phân phối WSL 2 riêng. Đường dẫn Windows được đổi thành đường dẫn WSL. Image và volume nằm trong bản phân phối. Cấu hình CPU và bộ nhớ cho toàn bộ WSL trong `.wslconfig`. Sau 60 giây không có lệnh Podbag, bản phân phối `podbag` chuyển sang chế độ chờ khi đã xong việc. Lệnh engine tiếp theo sẽ khởi động lại nó. Đặt `PODBAG_VM_IDLE` theo giây (`0` tắt chế độ ngủ). Các bản phân phối WSL khác vẫn tiếp tục chạy. `podbag vm rm` xóa bản phân phối Podbag cùng dữ liệu.

## Cập nhật {#update-podbag}

`podbag upgrade --check` tìm bản phát hành mới. `podbag upgrade` cập nhật CLI và gói phát hành Podbag Desktop đã cài (nếu có) từ cùng một bản phát hành. Lệnh này chỉ tải các phần cần cập nhật và đối chiếu chúng với `SHA256SUMS` của bản phát hành. Bản cài chỉ có CLI vẫn chỉ có CLI. CLI đi kèm Desktop được cập nhật cùng gói của nó. `--check --json` cũng báo phiên bản Desktop. Nếu cập nhật Desktop thất bại sau khi CLI đã được cập nhật, hãy chạy lại cùng lệnh. Nếu cài Desktop từ gói phát hành, có thể cập nhật trong Cài đặt. Trên macOS, VM đang chạy sẽ dùng engine mới sau lần khởi động kế tiếp. Trên Arch Linux, cài gói Desktop mới bằng `pacman -U`.

## NixOS {#nixos}

Trên x86-64 hoặc ARM64, thêm Podbag vào flake hệ thống:

```nix
inputs.podbag.url = "github:SteelCrab/podbag";
```

Thêm `podbag` vào đối số của `outputs`. Thêm module và cài đặt vào `modules` trong cấu hình `nixpkgs.lib.nixosSystem`:

```nix
modules = [
  podbag.nixosModules.default
  {
    programs.podbag.enable = true;
    programs.podbag.desktop.enable = true; # Tùy chọn
  }
];
```

Áp dụng bằng `sudo nixos-rebuild switch --flake .#HOSTNAME`. Module cài CLI, tự hoàn thành bằng phím Tab cho shell, công cụ mạng cho chế độ không root và, nếu muốn, Podbag Desktop. Để cập nhật, chạy `nix flake update podbag` rồi dựng lại hệ thống. `nix run github:SteelCrab/podbag -- --version` chạy riêng CLI.

## Điều kiện chạy trên Linux {#requirements-on-linux}

Cần Linux 5.12 trở lên và cgroup v2. Composefs chạy với root cần Linux 6.5 trở lên và EROFS. Ở chế độ không root, kiểm tra `newuidmap` và `newgidmap` trong `uidmap` cùng dải UID và GID phụ. Bridge không root cần `pasta` trong `passt`.

## AppArmor {#apparmor}

AppArmor trên Ubuntu 24.04 trở lên có thể hạn chế người dùng tạo namespace. Dùng `podbag check --apparmor-profile` để tạo hồ sơ theo đường dẫn tệp thực thi. Trình cài đặt chính thức áp dụng hồ sơ khi cần. Kiểm tra hồ sơ nếu tệp thực thi được di chuyển.
