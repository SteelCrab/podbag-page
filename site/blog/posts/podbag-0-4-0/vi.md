---
title: "Phát hành Podbag 0.4.0"
date: 2026-11-29
author: team
categories: [announcements]
tags: [release, desktop, training, images, networking]
summary: "Podbag Desktop giờ tự vẽ cửa sổ bằng GPU và chạy container từ một biểu mẫu. Các mô-đun Training đến từ podbag.dev, và podbag có thể nén các image bạn không dùng."
image: card-vi.png
image_alt: "Phát hành Podbag 0.4.0"
draft: false
---

Podbag 0.4.0 đã ra mắt. Podbag Desktop có giao diện mới, Training có 27 mô-đun, và engine có thêm tính năng nén image, các tùy chọn mạng và DNS, và BuildKit được quản lý.

## Podbag Desktop mới

Podbag Desktop giờ tự vẽ giao diện bằng GPU: Metal, Direct3D 12, Vulkan hoặc OpenGL. Ứng dụng không còn hiển thị trang web trong WebView. Để biết lý do, hãy đọc [một màn hình làm bằng GPUI và Tauri](/blog/gpui-tauri-desktop-ui/) và [chuyển Desktop hai lần](/blog/rust-ui-layer-vs-gpui/).

- Các trang, hộp thoại, biểu tượng khay và cài đặt vẫn như cũ, với cùng 7 ngôn ngữ.
- Cài đặt, tùy chọn mở khi đăng nhập và câu trả lời của bạn cho các câu hỏi của ứng dụng được giữ lại từ 0.3.x.
- **Linux.** Ứng dụng không còn cần WebKitGTK hay libxdo. Mesa hoặc driver GPU của bạn vẽ cửa sổ.
- **Windows.** Trình cài đặt không còn tải WebView2. Nó thay bản 0.3.x ngay tại chỗ, giữ nguyên thư mục, lối tắt và tùy chọn mở khi đăng nhập.
- **macOS.** Cửa sổ có thanh tiêu đề chuẩn. Để di chuyển cửa sổ, hãy kéo thanh tiêu đề, không kéo thanh công cụ.
- Trình đọc màn hình chưa đọc được cửa sổ.

## Chạy container từ Desktop

Chọn **Chạy container** trên trang **Container**, hoặc chạy một image từ trang **Image**. Biểu mẫu nhận image, tên, cổng, biến môi trường, volume, lệnh, chính sách khởi động lại và tùy chọn tự xóa. Desktop kéo image nếu còn thiếu và mở log của container sau khi nó khởi động. [Quản lý container trong Desktop](/blog/gui-containers/)

![Biểu mẫu Chạy container trong Podbag Desktop 0.4.0, với nginx:alpine, cổng 8080 sang 80 và một volume chỉ đọc](desktop-run-vi.png "Chạy container từ một biểu mẫu.")

Desktop cũng có thêm:

- Tìm trong **Cài đặt** theo tên.
- Cấu hình tùy chọn engine, giá trị mặc định của mạng và DNS, proxy registry, thông báo tác vụ và builder Buildx.
- Trên macOS, cấu hình thư mục chia sẻ, thư mục đồng bộ và ổ đĩa của VM.
- Tạo một cụm Kind cục bộ riêng, và xem các OpenShift Route.
- Phân tích bảo mật image, chạy mô hình cục bộ và cài tiện ích mở rộng dạng khai báo.

## Training từ podbag.dev

Các mô-đun Training giờ đến từ [danh mục trên podbag.dev](/training/). Mô-đun mới xuất hiện mà không cần podbag mới. Desktop làm mới danh mục khi khởi động, khi bạn mở **Training** và khi bạn chọn **Làm mới**. `podbag lab list` cũng làm mới danh mục.

- Có 27 mô-đun: container, image, volume, mạng, build, registry, Compose và nhiều nội dung khác.
- Làm từng bước trong Podbag Desktop hoặc trong TUI. Mỗi hướng dẫn có cả hai cách. Để dùng TUI, chạy `podbag lab start <id> --tui`.
- Mô-đun là một tệp dữ liệu. podbag kiểm tra tệp bằng SHA-256 của danh mục và không bao giờ chạy lệnh từ tệp đó.
- Khi không có mạng, các mô-đun đã cài vẫn còn. Mô-đun đã hoàn thành vẫn ở trạng thái hoàn thành sau khi cập nhật.

![Một mô-đun Training trong Podbag Desktop 0.4.0: mỗi bước cho biết chỗ làm trong Desktop và lệnh của bước đó](desktop-training-vi.png "Làm một bước trong Desktop hoặc bằng lệnh của bước đó.")

## Nén các image bạn không dùng

podbag có thể nén các image mà không container nào dùng, theo từng tệp, bằng zstd. Tính năng này tắt theo mặc định. Trong bài thử của chúng tôi, kho giảm từ 725 MB xuống 337 MB. [Cách hoạt động và cái giá phải trả](/blog/idle-image-compression/)

- `podbag system compression idle` bật tính năng này. Sau đó, các image không dùng trong 7 ngày sẽ được nén.
- `podbag system compress` nén ngay. `podbag system decompress` giải nén lại.
- Container dùng image đã nén sẽ giải nén image trước. Chỉ lần khởi động đầu tiên chậm hơn: 1,4 giây với python, so với 30 ms.
- Podbag Desktop hỏi một lần sau khi cập nhật và có công tắc trong **Cài đặt**.

## Mạng và DNS

- Kết nối và ngắt kết nối mạng trên container đang chạy. Đặt địa chỉ tĩnh trên mạng bridge. Các container tìm nhau theo tên nhờ dịch vụ DNS tích hợp.
- `podbag run` và `podbag create` nhận `--add-host NAME:IP`, `--dns`, `--dns-search` và `--dns-option`, giống Docker. `host-gateway` là máy chủ. `extra_hosts` và `dns` của Compose giờ đã có tác dụng.
- Trên macOS, các cổng UDP được công bố, như `-p 5353:53/udp`, trả lời trên localhost, giống cổng TCP.

## Build và runtime

- `podbag build` và `docker build` kéo image nền riêng tư bằng thông tin đăng nhập của bạn cho từng registry.
- Trên Linux gốc, bật BuildKit được quản lý bằng `podbag build --buildkit`. Nó hỗ trợ secret khi build, SSH agent, cache mount, cache bên ngoài và xuất đa nền tảng.
- Lệnh image mới: `podbag image history` và `podbag image import`.
- Dùng thiết bị Linux, GPU DRM hoặc NVIDIA, và hệ thống tệp gốc chỉ đọc.
- Dùng driver volume NFS và Unix socket cục bộ với engine Linux chạy bằng root. Gửi log container tới syslog hoặc journald.
- Chạy các bản sao của dịch vụ Swarm trên các worker SSH đã đăng ký.

[Tải Podbag 0.4.0](https://github.com/SteelCrab/podbag/releases/tag/v0.4.0)

## Chỉ cài CLI

Trên Linux hoặc macOS, bạn có thể dùng CLI mà không cần Desktop. Trình cài đặt chọn bản phù hợp với CPU, kể cả trên máy Mac dùng chip Intel. Trình cài đặt cũng kiểm tra mã SHA-256 của tệp tải về.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.4.0 sh
podbag --version
```

Để cập nhật CLI này sau đó, chạy `podbag upgrade`.

[Nhật ký thay đổi đầy đủ](https://github.com/SteelCrab/podbag/blob/v0.4.0/CHANGELOG.md#v040-2026-11-28)
