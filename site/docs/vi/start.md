Hướng dẫn này dùng Podbag 0.6.1. Hãy bắt đầu bằng cách chạy và dừng một container.

## Chọn cách sử dụng {#choose}

| Giao diện | Nơi sử dụng | Công việc phù hợp |
|---|---|---|
| [Ứng dụng (GUI)](/docs/gui/) | Cửa sổ Podbag | Quản lý container bằng nút và biểu mẫu. |
| [Dòng lệnh (CLI)](/docs/cli/) | Terminal của hệ thống | Chạy lệnh và tự động hóa công việc lặp lại. |
| [Giao diện terminal (TUI)](/docs/tui/) | `podbag tui` | Chạy và quản lý container bằng bàn phím hoặc chuột. |

**Image** chứa các tệp cần để chạy ứng dụng. **Container** là môi trường được tạo từ image. **Volume** giữ lại tệp sau khi xóa container. **Mạng** cho phép các container giao tiếp.

## Cài đặt Podbag {#install}

- Trên **Linux**, tải gói dành cho bản phân phối của bạn từ [trang cài đặt](/#install): `.deb` cho Debian và Ubuntu, `.rpm` cho Fedora hoặc `.pkg.tar.zst` cho Arch Linux. Cài gói Arch bằng `sudo pacman -U <tệp>`. Trên NixOS, thêm flake của kho Podbag theo hướng dẫn trong [NixOS](/docs/reference/#nixos). Engine cần Linux 5.12 trở lên và cgroup v2. Sau khi cài, chạy `podbag check` để kiểm tra máy.
- Trên **macOS**, Podbag chỉ hỗ trợ Apple silicon. Tải DMG rồi chuyển ứng dụng vào Applications. Trên máy Mac Intel, dùng CLI hoặc Desktop của [Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0). Nếu lần mở đầu bị chặn, chọn **Open Anyway** cho Podbag trong **System Settings → Privacy & Security**. Container chạy trong máy ảo Linux.
- Hỗ trợ **Windows** đang thử nghiệm. Chạy `wsl --install` trong PowerShell với quyền quản trị rồi khởi động lại Windows. Tải MSI hoặc tệp thực thi đúng với CPU. Nếu đổi tên tệp thành `podbag.exe`, chạy `.\podbag.exe --version` từ thư mục đó.

Để chỉ cài CLI trên Linux hoặc macOS, chạy các lệnh dưới đây. Nếu đã cài ứng dụng, có thể thêm `podbag` qua **Cài đặt → Lệnh terminal**.

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

Script cài đặt cũng thiết lập tự hoàn thành bằng phím Tab cho Bash, Zsh và Fish. Các gói Desktop cho Linux và **Cài đặt → Lệnh terminal** trên macOS cũng làm việc này. Với shell khác, chạy `podbag completions --help`.

## Chạy container đầu tiên {#first-container}

Trong **GUI**, mở **Container → Chạy một container**. Nhập image `nginx:alpine` và tên `podbag-web`. Ánh xạ cổng `8080` của máy vào cổng `80` của container. Chạy container, kiểm tra cổng trong phần chi tiết và mở [localhost:8080](http://localhost:8080/) trong trình duyệt. Dừng rồi xóa container khi làm xong.

Trong **CLI**, chạy các lệnh sau. Cổng của ví dụ này chỉ truy cập được từ máy của bạn.

```sh
podbag run -d --name podbag-web -p 127.0.0.1:8080:80 nginx:alpine
podbag ps
curl -I http://localhost:8080/
podbag logs podbag-web
```

Sau khi kiểm tra trang và nhật ký, dừng rồi xóa container mẫu.

```sh
podbag stop podbag-web
podbag rm podbag-web
```

Trong **TUI**, mở `podbag tui` rồi nhấn `R` để mở **Chạy container**. Nhập image `nginx:alpine` và tên `podbag-web`. Trong **Cổng**, nhập cổng máy `8080` và cổng container `80`. Container mới mở ở phần nhật ký. Nhấn `Esc`, chọn `podbag-web` rồi nhấn `Enter` để xem chi tiết. Nhấn `x` để dừng và `d` để xóa container. Nhấn `?` để xem phím tắt.

## Xem cùng tài nguyên trong các giao diện {#engine}

Kiểm tra engine đang dùng ở đầu GUI hoặc TUI. `podbag ps` truy vấn engine Podbag. Nếu ứng dụng kết nối với Docker hoặc engine khác, ứng dụng hiển thị tài nguyên của engine đó. Dùng `podbag engine status` để kiểm tra. Chạy `podbag info` để xem phiên bản, số container, số image và dung lượng lưu trữ của engine Podbag.

Lệnh `docker` có đích kết nối riêng. Dùng `podbag system docker status` để kiểm tra. Xem cách đổi và khôi phục đích trong [hướng dẫn CLI](/docs/cli/#docker). `podbag compose` chạy dự án Compose với Podbag mà không đổi đích này. Nếu không có plugin Docker Compose, lệnh này dùng các lệnh Compose tích hợp của Podbag.

## Các bước tiếp theo {#next}

- Nếu cổng trên máy đang được dùng, chọn cổng khác rồi mở địa chỉ mới.
- Nếu container thoát ngay, xem trạng thái bằng `podbag ps -a` và đầu ra bằng `podbag logs <tên>`.
- Làm bài [Kiến thức cơ bản về container](/blog/container-basics/). Training chạy trong không gian thực hành riêng.
