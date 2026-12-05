Trang này tóm tắt cấu hình và phạm vi tương thích của engine Podbag 0.5.0. Xem bảng API đầy đủ và ví dụ bổ sung trong [bản tham khảo tiếng Anh](https://podbag.dev/docs/reference/).

## Tra cứu lệnh {#commands}

[Hướng dẫn CLI](/docs/cli/) liệt kê các lệnh công khai và tùy chọn chính. Dùng `podbag <lệnh> --help` để xem đối số của phiên bản đã cài. Dùng `podbag vm --help` để xem lệnh máy ảo.

## Sandbox cho tác vụ lập trình {#coding-task-sandboxes}

`podbag sandbox create --name <name> --image <image> --workspace <dir>` sao chép một thư mục vào `/workspace` của container mới. Tạo một sandbox cho mỗi tác vụ. `podbag sandbox exec <name> -- <command>` chạy lệnh trong đó và trả về mã thoát. Sandbox không có mạng trừ khi bạn thêm `--network`. Theo mặc định, sandbox bỏ mọi capability và có một CPU, 1 GiB bộ nhớ và 256 tiến trình. Bản sao gồm cả tệp ẩn, nên hãy để bí mật bên ngoài thư mục. `sandbox stop` giữ lại tệp, `sandbox export` ghi tệp thành tar và `sandbox rm` xóa sandbox. Thư mục nguồn không thay đổi.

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

`podbag system service` phục vụ API 1.47 trên Unix socket và hỗ trợ máy khách từ 1.24. Dịch vụ tự đóng sau 60 giây không có kết nối theo mặc định. `--timeout 0` tắt thời gian chờ này. Dùng `system docker use` để đổi context và `system docker restore` để khôi phục. `DOCKER_HOST` có ưu tiên cao hơn. Docker CLI trên Windows chưa kết nối được qua socket với engine WSL của Podbag.

Trên Linux và macOS, `podbag compose` chạy Docker Compose với socket của Podbag mà không đổi Docker context. Hãy cài Docker CLI và plugin Compose trước. `up`, `down`, `ps`, `logs`, `exec`, `run` và `build` hoạt động, cùng với mạng, volume, kiểm tra tình trạng và chính sách khởi động lại của dự án. Dùng `docker cp` để sao chép tệp. Docker plugin, chế độ PID của máy chủ và dải cổng có giới hạn. Kiểm tra các tính năng mà tệp Compose thật của bạn dùng trước khi triển khai.

### buildx {#buildx}

Dùng trình điều khiển `docker-container` để chạy BuildKit. Dùng `--load` để nạp kết quả vào engine cục bộ. Trên Linux, chạy `podbag system service --buildkit` để bật BuildKit được quản lý. Nền tảng, đầu ra và cache phụ thuộc cách dựng.

## Engine trong GUI và TUI {#tui-and-gui}

Cả hai là máy khách Docker API. Có thể kết nối Podbag, Docker, Podman, Kiri, Docker context hoặc socket tùy chỉnh. Kiểm tra đích trước khi thay đổi tài nguyên. [Hướng dẫn GUI](/docs/gui/) · [Hướng dẫn TUI](/docs/tui/)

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

Dùng image `linux/arm64` trên Apple silicon và `linux/amd64` trên Intel. Quản lý VM bằng `podbag vm start`, `stop`, `restart` và `status`. Dùng `vm set` để đặt CPU, bộ nhớ, thời gian chờ và thư mục chia sẻ. Dùng `vm storage` để xem đĩa, `grow` để mở rộng và `move` để di chuyển. VM tắt 60 giây sau khi container cuối cùng dừng. Khi đó Podbag Desktop và TUI hiển thị **Chế độ ngủ**, và lệnh container tiếp theo sẽ bật lại VM. Ứng dụng chỉ theo dõi sự kiện, như Docker Desktop, không giữ VM chạy.

### Thư mục đồng bộ {#synchronized-shares}

Đặt dự án trong thư mục đã chia sẻ với VM. Thêm từ Cài đặt hoặc bằng `podbag vm sync add`, rồi gắn volume `podbag-sync-<name>`. Nếu hai bên chỉnh cùng tệp theo cách khác nhau, hệ thống báo xung đột. Tệp thường bị thay thế hoặc xóa được giữ trong `.podbag-sync-recovery/` ở đích.

## WSL 2 trên Windows {#windows-experimental}

Hỗ trợ đang thử nghiệm. Engine Linux chạy trong bản phân phối WSL 2 riêng. Đường dẫn Windows được đổi thành đường dẫn WSL. Image và volume nằm trong bản phân phối. Cấu hình CPU và bộ nhớ cho toàn bộ WSL trong `.wslconfig`. `podbag vm rm` xóa bản phân phối Podbag cùng dữ liệu.

## Cập nhật {#update-podbag}

Dùng `podbag upgrade --check` để kiểm tra bản phát hành. `podbag upgrade` đối chiếu checksum tải về. Nếu cài Desktop từ gói phát hành, có thể cập nhật trong Cài đặt. Trên macOS, VM đang chạy sẽ dùng engine mới sau lần khởi động kế tiếp.

## Điều kiện chạy trên Linux {#requirements-on-linux}

Cần Linux 5.12 trở lên và cgroup v2. Composefs chạy với root cần Linux 6.5 trở lên và EROFS. Ở chế độ không root, kiểm tra `newuidmap` và `newgidmap` trong `uidmap` cùng dải UID và GID phụ. Bridge không root cần `pasta` trong `passt`.

## AppArmor {#apparmor}

AppArmor trên Ubuntu 24.04 trở lên có thể hạn chế người dùng tạo namespace. Dùng `podbag check --apparmor-profile` để tạo hồ sơ theo đường dẫn tệp thực thi. Trình cài đặt chính thức áp dụng hồ sơ khi cần. Kiểm tra hồ sơ nếu tệp thực thi được di chuyển.
