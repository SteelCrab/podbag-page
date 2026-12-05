Hướng dẫn này mô tả các lệnh công khai của Podbag 0.5.0 theo công việc. Thêm `podbag` trước lệnh trong bảng. Thay chỗ giữ chỗ như `<tên>` bằng giá trị thực. Xem trợ giúp của bản đã cài để biết đủ đối số và tùy chọn.

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## Chạy và quản lý container {#containers}

| Lệnh | Thao tác |
|---|---|
| `run`, `create` | Chạy container mới hoặc tạo container ở trạng thái chưa chạy. |
| `start`, `stop`, `restart` | Khởi động, dừng hoặc khởi động lại container. `start -a` kết nối đầu ra. `stop -t` và `restart -t` đặt thời gian chờ. |
| `ps`, `inspect`, `logs` | Xem danh sách, cấu hình JSON hoặc đầu ra. `ps -a` gồm container đã dừng. `ps -q` chỉ in ID. `logs -f` theo dõi dòng mới. |
| `exec` | Chạy lệnh trong container đang chạy. Dùng `-it` để mở shell tương tác. `-u`, `-w` và `-e` đặt người dùng, thư mục làm việc và biến môi trường. |
| `stats`, `top` | Xem mức dùng CPU, bộ nhớ, mạng, đĩa hoặc danh sách tiến trình. `stats --no-stream` xuất một lần. |
| `pause`, `unpause`, `rename` | Tạm dừng hoặc tiếp tục tiến trình, hay đổi tên container. |
| `update` | Đổi CPU, bộ nhớ, swap, giới hạn tiến trình, trọng số I/O khối hoặc chính sách khởi động lại. |
| `kill`, `rm` | Gửi tín hiệu với `kill -s <signal>` hoặc xóa container với `rm`. `rm -v` xóa cả volume vô danh gắn vào container. |

Đặt tùy chọn `run` và `create` trước tên image.

| Công việc | Tùy chọn |
|---|---|
| Tên và chế độ chạy | `--name`, `-d`, `-i`, `-t`, `--rm`, `--rootfs`. |
| Môi trường lệnh | `--entrypoint`, `-e`, `-w`, `-u`, `--hostname`. |
| Tệp | Dùng `-v` để gắn volume hoặc đường dẫn máy. Dùng `--tmpfs` cho hệ thống tệp trong bộ nhớ và `--read-only` cho hệ thống tệp gốc chỉ đọc. |
| Tài nguyên và quyền | `-m`, `--cpus`, `--pids-limit`, `--cap-add`, `--cap-drop`, `--security-opt`, `--privileged`, `--device`, `--device-cgroup-rule`, `--gpus`. Kiểm tra quyền root trên Linux và trình điều khiển khi dùng thiết bị hoặc GPU. |
| Mạng | `-p`, `--network`, `--network-alias`, `--ip`, `--ip6`, `--add-host`, `--dns`, `--dns-search`, `--dns-option`. |
| Khởi động lại và kiểm tra tình trạng | `--restart`, `--health-cmd`, `--health-interval`, `--health-timeout`, `--health-retries`, `--health-start-period`, `--health-start-interval`, `--no-healthcheck`. |
| Nhật ký | Dùng `--log-driver` để chọn `json-file`, `syslog` hay `journald`. Dùng `--log-opt` để đặt tùy chọn và tag. |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[Khởi động lại và kiểm tra tình trạng](/docs/reference/#how-containers-run) · [Giới hạn tài nguyên và bảo mật](/docs/reference/#limits-and-security)

## Image, registry và bản dựng {#images}

| Lệnh | Thao tác |
|---|---|
| `search`, `pull`, `images`, `rmi` | Tìm và tải image. Liệt kê hoặc xóa image cục bộ. |
| `login`, `logout`, `tag`, `push` | Đăng nhập hoặc đăng xuất khỏi registry, đặt tên và tag hoặc tải lên. Nhập mật khẩu khi được hỏi hoặc dùng `--password-stdin`. |
| `save`, `load` | Lưu và khôi phục image và lớp. Chọn tệp với `save -o` hoặc `load -i`. |
| `image import`, `image history` | Nhập tar của hệ thống tệp gốc hoặc xem lịch sử image. Dùng `history --no-trunc` để xem ID và lệnh đầy đủ. |
| `build` | Dựng image từ Dockerfile. Có thể dùng `-t`, `-f`, `--build-arg`, `--target`, `--no-cache`, `--pull`, `--label`, `--network` và `--quiet`. |
| `commit`, `diff`, `export` | Lưu thay đổi thành image, liệt kê tệp đã đổi hoặc xuất hệ thống tệp. Dùng `export -o` để tạo tar. Các volume đã gắn nằm ngoài tar. |

Chạy lệnh trong thư mục có Dockerfile. Nếu cần xuất cục bộ hoặc OCI, nhiều nền tảng, bí mật khi dựng, chuyển tiếp SSH hoặc cache ngoài, xem các cờ của `build --buildkit` trên Linux.

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[Dựng image và BuildKit](/docs/reference/#builds) · [Registry](/docs/reference/#registries)

## Volume và mạng {#storage}

- Dùng `volume create`, `volume ls`, `volume inspect` và `volume rm` để tạo, liệt kê, xem hoặc xóa volume. Dùng `create --driver` và `--opt` cho NFS hoặc trình điều khiển đã cấu hình.
- Dùng `network create`, `network ls`, `network inspect` và `network rm` để quản lý bridge. Đặt `--subnet`, `--ipv6`, `--subnet6` và `--label` nếu cần.
- Dùng `network connect` và `network disconnect` để kết nối hoặc ngắt container khỏi bridge phụ. Có thể đặt bí danh hoặc IP cố định. Lặp `run --network` để kết nối nhiều mạng khi tạo.
- Dùng `-v podbag-data:/data` để gắn volume có tên hoặc `-v ./src:/work:ro` để gắn thư mục chỉ đọc. Dùng `-p 127.0.0.1:8080:80/tcp` để mở cổng TCP chỉ cho máy này. Dùng `/udp` cho UDP.

[Trình điều khiển volume](/docs/reference/#volumes) · [Mạng và DNS](/docs/reference/#networks)

## Docker CLI, Compose và buildx {#docker}

Trên Linux và macOS, `compose` chạy Docker Compose với socket của Podbag. Lệnh này không đổi context của `docker`. Hãy cài Docker CLI và plugin Compose trước. Trên Linux, chạy `podbag system service --timeout 0` trong một terminal khác hoặc bật socket systemd của nó. Trên macOS, VM Podbag cung cấp socket.

```sh
# Chạy Compose trong dự án có compose.yaml.
podbag compose up -d
podbag compose ps
podbag compose down
```

`system service` phục vụ Docker Engine API trên Unix socket. Dùng `--socket` và `--timeout` để đặt đường dẫn và thời gian chờ. Dùng `--print-units` để xuất đơn vị systemd kích hoạt theo socket. Trên Linux, `--buildkit` bật BuildKit. `system dial-stdio` nối đầu vào và đầu ra chuẩn với socket.

```sh
podbag system docker status
podbag system docker use
docker ps
podbag system docker restore
```

`system docker use` đổi context của `docker` sang Podbag. Dùng `restore` để quay lại context trước. Nếu shell có `DOCKER_HOST`, địa chỉ đó được ưu tiên. Dùng `docker --host <socket>` để chọn đích cho một lệnh.

Dùng `docker cp` để sao chép tệp. Kiểm tra hỗ trợ API và yêu cầu trình điều khiển cho kho lưu trữ, Compose, Docker CLI và buildx. [Tương thích Docker](/docs/reference/#docker-api) · [Thiết lập buildx](/docs/reference/#buildx)

## Đổi engine và di chuyển {#engines}

| Lệnh | Thao tác |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | Liệt kê engine và điểm kết nối cục bộ. Xem hoặc đổi engine dùng chung cho GUI và TUI. |
| `engine list`, `engine inspect`, `engine events` | Xem danh sách, chi tiết và sự kiện dưới dạng JSON. Dùng cờ như `--target docker` để chọn đích cho một lệnh. |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | Khởi động, dừng, khởi động lại, tạm dừng hoặc tiếp tục container. Đổi tên hay xóa tài nguyên. Dọn hàng loạt cần `--force`. |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | Tạo volume, chạy lệnh trong container hoặc xem nhật ký, mức sử dụng và tiến trình. |
| `engine pull`, `engine search` | Tải hoặc tìm image với engine đã chọn. Dùng `pull --registry` để bổ sung tên ngắn bằng registry định sẵn. |
| `import list`, `import images` | Liệt kê image có tag trên engine nguồn hoặc sao chép tag đã chọn. |
| `migrate` | Dùng `--from` và `--to` để đặt engine nguồn và đích. Sao chép image, volume hoặc container đã dừng. |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## Sandbox cho tác vụ lập trình {#sandbox}

`sandbox` chạy lệnh trong một container có bản sao riêng của thư mục làm việc. Tạo một sandbox cho mỗi tác vụ. Sandbox không có mạng trừ khi bạn thêm `--network`. Sandbox bỏ mọi capability. Giới hạn mặc định là một CPU, 1 GiB bộ nhớ và 256 tiến trình.

| Lệnh | Thao tác |
|---|---|
| `sandbox create` | Sao chép một thư mục vào `/workspace` của sandbox mới. Đặt `--name`, `--image` và `--workspace`. Đổi giới hạn bằng `--cpus`, `--memory` và `--pids-limit`. |
| `sandbox exec` | Chạy lệnh trong thư mục làm việc. Podbag trả về mã thoát của lệnh. Dùng `--interactive` để chuyển đầu vào chuẩn. |
| `sandbox stop`, `sandbox start` | Dừng sandbox và giữ tệp, hoặc khởi động lại. |
| `sandbox export`, `sandbox rm` | Ghi thư mục làm việc dưới dạng tar ra đầu ra chuẩn, hoặc xóa sandbox. Thư mục nguồn không thay đổi. |

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox stop agent-tests
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

Bản sao thư mục làm việc gồm cả tệp ẩn. Hãy để bí mật bên ngoài thư mục. [Chi tiết sandbox](/docs/reference/#coding-task-sandboxes)

## Swarm {#swarm}

| Lệnh | Thao tác |
|---|---|
| `swarm init`, `swarm join`, `swarm join-token`, `swarm leave` | Tạo manager, tham gia manager Docker Engine hoặc Podbag, hiện token cho worker hoặc manager, hoặc rời đi. Manager cần `leave --force`. |
| `swarm unlock`, `swarm unlock-key`, `swarm ca`, `swarm update` | Mở khóa manager đã khởi động lại, xem hoặc xoay vòng khóa và CA, hoặc cập nhật cài đặt cụm. |
| `service`, `node`, `stack`, `secret`, `config` | Quản lý dịch vụ và tác vụ của chúng, nút, stack, secret và config. Thêm `--help` để xem tùy chọn. |
| `swarm worker-add` | Đăng ký nút Linux bằng khóa SSH và khóa máy đáng tin cậy. |

```sh
podbag swarm init
podbag service create --name web --replicas 1 nginx:alpine
podbag service scale web=3
podbag service ls
podbag swarm leave --force
```

Mạng dịch vụ giữa các máy và ingress routing mesh cần nút Linux chạy bằng root. [Chế độ Swarm](/docs/reference/#swarm-mode)

## Kubernetes, Training và cài đặt {#tools}

| Lệnh | Thao tác |
|---|---|
| `kube status`, `kube create`, `kube reset`, `kube delete` | Quản lý cụm Kind cục bộ mà Desktop và TUI cũng dùng. `create --nodes` đặt số nút. `create --runtime podbag` để Podbag chạy pod (thử nghiệm). Đặt lại và xóa sẽ xóa ứng dụng và dữ liệu của cụm. |
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | Dùng `kubectl` để truy vấn context và tài nguyên. Sao chép Pod độc lập, Service, Deployment và PVC kiểu hệ thống tệp. Dùng `--context`, `--namespace` hoặc `-A` với truy vấn phù hợp để chọn phạm vi. |
| `cri serve` | Mở Unix socket CRI cho kubelet với quyền root trên Linux. Chọn đường dẫn socket, thiết lập và tệp CNI, trình điều khiển cgroup hoặc handler RuntimeClass. |
| `lab list`, `lab install`, `lab start`, `lab remove` | Đồng bộ Training, cài mô-đun cục bộ, bắt đầu bài trong không gian riêng hoặc xóa mô-đun và tiến độ. Dùng `start --tui` cho mô-đun có hỗ trợ TUI. |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | Cài, kiểm tra, chạy, tự động hóa hay xóa bài volume và HTTP. `run --input` đọc tệp JSON hoặc đầu vào chuẩn. `session` đọc mỗi dòng một thao tác JSON. |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | Xem cài đặt hoặc đổi ngôn ngữ, giao diện và thanh bên TUI. |
| `settings startup status`, `settings startup enable`, `settings startup disable` | Xem hoặc đổi chế độ mở Desktop lúc đăng nhập. |
| `settings registry list`, `settings registry show`, `settings registry host` | Liệt kê registry định sẵn và tài khoản, hoặc đổi máy chủ của registry có thể cấu hình. |
| `tui` | Mở bảng điều khiển terminal. Có thể dùng `--engine`, `--settings` hoặc `--no-mouse`. |

[Cụm cục bộ](/docs/reference/#local-development-cluster) · [Kubernetes](/docs/reference/#kubernetes) · [Phím tắt TUI](/docs/tui/#keys)

## Chẩn đoán, lưu trữ, cập nhật và VM {#system}

| Lệnh | Thao tác |
|---|---|
| `info` | Hiện phiên bản engine, số container theo trạng thái, số image, lưu trữ và tài nguyên hệ thống. `info --json` in báo cáo tương thích Docker. |
| `check`, `check-image` | Kiểm tra điều kiện của máy hoặc mức tương thích CPU và thư viện C của chương trình trong image. Trên Linux, dùng `check --apparmor-profile` để in hồ sơ. |
| `completions` | In quy tắc tự hoàn thành bằng phím Tab cho một shell, như `bash`, `zsh`, `fish` hoặc `powershell`. |
| `system df`, `system prune`, `system verify` | Xem mức dùng đĩa, xóa image không dùng hoặc kiểm tra hàm băm. `verify --fix` xóa image không dùng chứa tệp lỗi. Kéo lại hoặc nạp lại các image đó. |
| `system compression`, `system compress`, `system decompress` | Xem hoặc đổi nén tự động, nén image không dùng hoặc giải nén trước khi chạy. Đặt thời gian chờ bằng `compression --after`. |
| `system config show`, `system config check`, `system config apply` | Đọc `config.toml` dạng JSON, kiểm tra cấu hình từ đầu vào chuẩn hoặc lưu thay đổi đã xác thực. |
| `system registry-proxy`, `system network-settings` | Xem hoặc cập nhật proxy registry, bridge mặc định và DNS tích hợp. |
| `upgrade` | Cập nhật CLI từ bản phát hành. Dùng `--check` để kiểm tra hoặc `--version` để chọn phiên bản. |
| `vm start`, `vm stop`, `vm restart`, `vm status` | Điều khiển môi trường Linux trên macOS và Windows. Dùng `status --json` để lấy dữ liệu máy đọc được. |
| `vm logs`, `vm resources`, `vm set` (macOS) | Đọc nhật ký console hoặc xem và đặt CPU, bộ nhớ, tắt khi nhàn rỗi và đường dẫn chia sẻ. |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | Liệt kê, thêm, đồng bộ ngay hoặc xóa chia sẻ đồng bộ. |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | Xem, mở rộng hoặc di chuyển đĩa của VM. |
| `vm rm` (Windows) | Xóa bản phân phối WSL của Podbag và dữ liệu trong đó. |

[Lưu trữ và nén](/docs/reference/#images) · [VM macOS](/docs/reference/#macos) · [WSL trên Windows](/docs/reference/#windows-experimental) · [Cập nhật](/docs/reference/#update-podbag)
