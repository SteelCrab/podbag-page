Hướng dẫn này dùng Podbag 0.4.0. Hãy bắt đầu bằng cách chạy và dừng một container.

## Chọn cách sử dụng {#choose}

| Giao diện | Nơi sử dụng | Công việc phù hợp |
|---|---|---|
| [Ứng dụng (GUI)](/docs/gui/) | Cửa sổ Podbag | Quản lý container bằng nút và biểu mẫu. |
| [Dòng lệnh (CLI)](/docs/cli/) | Terminal của hệ thống | Chạy lệnh và tự động hóa công việc lặp lại. |
| [Giao diện terminal (TUI)](/docs/tui/) | `podbag tui` | Xem và quản lý tài nguyên bằng bàn phím hoặc chuột. |

**Image** chứa các tệp cần để chạy ứng dụng. **Container** là môi trường được tạo từ image. **Volume** giữ lại tệp sau khi xóa container. **Mạng** cho phép các container giao tiếp.

## Cài đặt Podbag {#install}

- Trên **Linux**, tải gói dành cho bản phân phối của bạn từ [trang cài đặt](/#install). Engine cần Linux 5.12 trở lên và cgroup v2. Sau khi cài, chạy `podbag check` để kiểm tra máy.
- Trên **macOS**, tải DMG cho Apple silicon hoặc Intel. Chuyển ứng dụng vào Applications. Nếu lần mở đầu bị chặn, chọn **Open Anyway** cho Podbag trong **System Settings → Privacy & Security**. Container chạy trong máy ảo Linux.
- Hỗ trợ **Windows** đang thử nghiệm. Chạy `wsl --install` trong PowerShell với quyền quản trị rồi khởi động lại Windows. Tải MSI hoặc tệp thực thi đúng với CPU. Nếu đổi tên tệp thành `podbag.exe`, chạy `.\podbag.exe --version` từ thư mục đó.

Để chỉ cài CLI trên Linux hoặc macOS, chạy các lệnh dưới đây. Nếu đã cài ứng dụng, có thể thêm `podbag` qua **Cài đặt → Lệnh terminal**.

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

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

Để dùng **TUI**, chạy dòng đầu tiên của ví dụ CLI rồi mở `podbag tui`. Nhấn `1` để mở danh sách container và chọn `podbag-web`. Nhấn `Enter` để xem chi tiết, `l` để xem nhật ký, `x` để dừng, `d` để xóa và `?` để xem phím tắt.

## Xem cùng tài nguyên trong các giao diện {#engine}

Kiểm tra engine đang dùng ở đầu GUI hoặc TUI. `podbag ps` truy vấn engine Podbag. Nếu ứng dụng kết nối với Docker hoặc engine khác, ứng dụng hiển thị tài nguyên của engine đó. Dùng `podbag engine status` để kiểm tra.

Lệnh `docker` có đích kết nối riêng. Dùng `podbag system docker status` để kiểm tra. Xem cách đổi và khôi phục đích trong [hướng dẫn CLI](/docs/cli/#docker).

## Các bước tiếp theo {#next}

- Nếu cổng trên máy đang được dùng, chọn cổng khác rồi mở địa chỉ mới.
- Nếu container thoát ngay, xem trạng thái bằng `podbag ps -a` và đầu ra bằng `podbag logs <tên>`.
- Làm bài [Kiến thức cơ bản về container](/blog/container-basics/). Training chạy trong không gian thực hành riêng.
