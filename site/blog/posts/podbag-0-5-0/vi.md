---
title: "Podbag 0.5.0"
date: 2026-12-05
author: team
categories: [announcements]
tags: [release, kubernetes, compose, tui, desktop]
summary: "Chạy Compose và Swarm bằng lệnh podbag, tạo cụm Kubernetes cục bộ từ Desktop, CLI hoặc TUI, và cho mỗi tác vụ lập trình một sandbox riêng."
image: card-vi.png
image_alt: "Podbag 0.5.0"
draft: false
---

Podbag 0.5.0 đã ra mắt. Lệnh `podbag` giờ chạy được Compose và Swarm. Desktop tạo được cụm Kubernetes cục bộ. Bảng điều khiển terminal làm được những việc Desktop làm. Desktop cho thấy mỗi lớp image đã thay đổi gì, và runtime Kubernetes có nhiều tính năng mới.

## Compose và Swarm bằng lệnh podbag

- `podbag compose` chạy Docker Compose với Podbag trên Linux và macOS. Context `docker` của bạn không thay đổi. Hãy cài Docker CLI và plugin Compose trước.
- `podbag swarm init` tạo một manager của Swarm. `podbag service create` và `podbag service scale` chạy các bản sao dưới dạng container. `node`, `stack`, `secret` và `config` cũng hoạt động.
- Nút Podbag và Docker Engine có thể làm manager hoặc worker trong cùng một Swarm. Khi một worker dừng, tác vụ của nó khởi động trên các nút khác.

```sh
podbag compose up -d
podbag swarm init
podbag service create --name web --replicas 3 nginx:alpine
```

[Lệnh Compose và Swarm](/docs/cli/#swarm)

## Kubernetes cục bộ từ Desktop, CLI hoặc TUI

Trang **Kubernetes** giờ mở ra danh sách cụm: cụm cục bộ và các context trong kubeconfig của bạn. Mỗi cụm hiển thị **Đã kết nối** hoặc **Không kết nối được**. Chọn **Thêm cụm** để tạo một cụm Kind cục bộ. Các gói Desktop có sẵn Kind. Trên macOS, cụm chạy trong VM Podbag.

![Trang Kubernetes của Podbag Desktop 0.5.0: danh sách cụm với trạng thái của từng cụm và nút Thêm cụm](desktop-clusters-vi.png "Mọi cụm và trạng thái của chúng trên một trang.")

- Trong CLI, dùng `podbag kube status`, `create`, `reset` và `delete`. Trong TUI, nhấn `F6`. Cả ba cùng quản lý một cụm.
- Việc tạo cụm vẫn tiếp tục khi bạn đóng hộp thoại. Mở lại hộp thoại để xem kết quả.
- Thử nghiệm: chọn **Podbag** làm runtime của pod, hoặc chạy `podbag kube create --runtime podbag`. Khi đó `podbag cri serve` chạy pod trong các nút Kind gốc, thay cho containerd.

## Một sandbox cho mỗi tác vụ lập trình

`podbag sandbox` sao chép một thư mục vào container mới. Một agent lập trình có thể chạy kiểm thử trong đó mà không truy cập được tệp của bạn. Theo mặc định, sandbox không có mạng và có một CPU, 1 GiB bộ nhớ và 256 tiến trình.

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

[Cách sandbox hoạt động](/docs/reference/#coding-task-sandboxes)

## Xem tệp của từng lớp

**Image** trong Desktop hiển thị mỗi image một lần, với tên và tag nằm cạnh nhau. Mở một image để thấy hai tab mới:

- **Tệp**: chọn một tệp để xem kích thước, các image dùng chung tệp và lớp đã thêm tệp đó.
- **Các lớp**: chọn một lớp để xem lớp đó đã thêm hoặc sửa những tệp nào.

![Tab Các lớp của một image trong Podbag Desktop 0.5.0: lớp đã chọn và các tệp mà lớp đó đã thêm hoặc sửa](desktop-layers-vi.png "Mỗi lớp đã thêm hoặc sửa những tệp nào.")

## Bảng điều khiển terminal làm được việc của Desktop

`podbag tui` có giao diện mới. Terminal rộng hiển thị số lượng tài nguyên và chi tiết của mục đã chọn bên cạnh danh sách.

- Nhấn `R` để chạy container. Trong Image, `I` hiển thị tag, tệp và lớp của image, còn `S` quét image bằng Trivy.
- `F10`, `F11` và `F12` mở mô hình, tiện ích mở rộng và builder. `V` bật hoặc tắt VM Podbag.
- Duyệt và tìm trong danh mục Training bằng `F8`. Có thể bấm chuột vào các nút trên bảng điều khiển và trong menu.

![Danh sách Image của podbag tui 0.5.0 với thao tác, tag và kích thước của image đã chọn](tui-images-vi.png "Thao tác nằm cạnh image đã chọn.")

## Runtime Kubernetes

`podbag cri serve` có thêm hầu hết những gì còn thiếu:

- `kubectl attach -it` và `kubectl run -it`, cùng exec và attach qua WebSocket.
- Pod có `hostUsers: false` chạy trong namespace người dùng riêng, trên Linux 6.15 trở lên.
- Hồ sơ seccomp `Localhost`, AppArmor và SELinux.
- Mount `Bidirectional` và image volume.
- Handler RuntimeClass như runc hoặc crun.
- Checkpoint bằng CRIU và khôi phục từ checkpoint.

## Runtime và macOS

- `--device-cgroup-rule` cho phép thiết bị theo loại và số. Tệp NVIDIA CDI cũng hoạt động.
- `podbag info` hiển thị engine, container và image của engine. `podbag completions` tạo quy tắc tự hoàn thành bằng phím Tab cho shell của bạn. Trình cài đặt thiết lập sẵn cho Bash, Zsh và Fish.
- Trên macOS, ứng dụng chỉ theo dõi sự kiện, như Docker Desktop, không còn giữ VM chạy. VM nhàn rỗi hiển thị **Chế độ ngủ**, và lệnh container tiếp theo sẽ bật VM.
- Trên macOS, VM chọn một mạng mà máy Mac không dùng. Giá trị mặc định của VM phù hợp với CPU và bộ nhớ của máy Mac.
- Desktop và TUI có tiếng Nga, trang web này cũng vậy.

## Có trong 0.4.1

Bản 0.4.1 ra mắt ngày 30 tháng 11 mà không có bài viết.

- Tìm trong **Training** theo tiêu đề mô-đun, tên bước hoặc lệnh.
- Khi một phiên thực hành đang chạy, thanh bên hiển thị **Đang thực hiện** bên cạnh **Training**, và thẻ của mô-đun hiển thị bước hiện tại.
- **Container thực hành** và **Volume thực hành** đã chuyển vào dưới **Training** trên thanh bên.

[Tải Podbag 0.5.0](https://github.com/SteelCrab/podbag/releases/tag/v0.5.0)

## Chỉ cài CLI

Trên Linux hoặc macOS, bạn có thể dùng CLI mà không cần Desktop. Trình cài đặt chọn bản phù hợp với CPU. Trình cài đặt cũng kiểm tra mã SHA-256 của tệp tải về.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.5.0 sh
podbag --version
```

Để cập nhật CLI này sau đó, chạy `podbag upgrade`.

[Nhật ký thay đổi đầy đủ](https://github.com/SteelCrab/podbag/blob/v0.5.0/CHANGELOG.md#v050-2026-12-04)
