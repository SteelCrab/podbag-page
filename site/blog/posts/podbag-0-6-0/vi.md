---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "Tạo sandbox riêng cho từng nhánh Git, chạy Terraform với tệp AWS provider dùng chung và đưa engine Windows, Linux vào chế độ ngủ khi rảnh."
image: card-vi.png
image_alt: "Podbag 0.6.0"
draft: false
---

Khi nhiều tác nhân lập trình cùng chỉnh sửa một cây làm việc Git, các thay đổi có thể xung đột. Podbag 0.6.0 đã phát hành với sandbox từ ảnh chụp Git, các thao tác Terraform và chế độ ngủ của engine trên Windows, Linux.

## Ảnh chụp Git cho không gian làm việc theo nhánh {#git-sandboxes}

Có thể tạo sandbox từ một nhánh hoặc commit cục bộ. Các tệp được Git theo dõi có nội dung và chế độ tệp giống nhau dùng chung dung lượng giữa các ảnh chụp. Mỗi không gian làm việc giữ riêng các thay đổi của mình.

Trong Desktop, mở **Sandbox Git**, chọn **Sandbox mới** rồi chọn kho Git và nhánh hoặc commit. Trong TUI, nhấn `W`. Bạn cũng có thể sao chép cấu hình MCP của không gian được chọn để kết nối tác nhân lập trình.

![Git sandboxes trong Podbag Desktop với một nhánh được chọn](/images/git-sandboxes/desktop.png "Bản xem trước trong quá trình phát triển với dữ liệu không gian làm việc mẫu.")

Từ một kho Git, tạo không gian tại HEAD, sửa tệp và xuất thay đổi dưới dạng bản vá Git.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

Kiểm tra và áp dụng bản vá trên commit cơ sở ban đầu. Duy trì quyền truy cập kho Git để xuất bản vá. Ảnh chụp chứa các tệp được theo dõi trong commit đã chọn. Với thay đổi chưa commit hoặc submodule, có thể dùng sandbox thư mục bằng `--workspace`.

Trong phép đo bản phát triển đã công bố trên Linux ARM64 với mười nhánh, mỗi nhánh có 300 MiB, các ảnh chụp chiếm thêm {{n:442.20}} MiB đĩa. Xem kết quả dung lượng, bộ nhớ và thời gian tạo trong [bài đo mười nhánh](/blog/git-sandbox-worktree-benchmark/).

## Terraform với mirror AWS dùng chung {#terraform}

Podbag chạy Terraform 1.10.0 trong engine của mình. Các dự án chọn cùng phiên bản AWS provider có thể tái sử dụng tệp đã được xác minh từ mirror cục bộ dùng chung. Màn hình Terraform hiển thị tổng dung lượng tệp dự án và dung lượng đĩa được cấp phát cho mirror.

![Các lệnh Terraform và dung lượng đĩa của mirror trong Podbag Desktop](terraform-mirror.png "Bản xem trước trong quá trình phát triển với dữ liệu mirror mẫu.")

Chạy các lệnh sau từ thư mục dự án Terraform hoặc mở **Terraform** trong Desktop. Trong Podbag TUI, nhấn `T`.

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[Đọc bài đo mirror của Terraform provider](/blog/terraform-aws-provider-mirrors/).

## Chế độ ngủ và TUI trên Windows {#platforms}

- Engine Windows dựa trên WSL và dịch vụ theo yêu cầu của Linux ngủ khi rảnh và tự khởi động khi có lệnh container tiếp theo. Khối lượng công việc đang chạy giữ engine hoạt động.
- Trên Windows Console Host, TUI sử dụng ký tự tương thích cho biểu tượng, đường viền và nhãn phím.

## Cập nhật và tải xuống {#downloads}

Hai bản phát hành kể từ 0.5.0 cũng cải thiện việc cập nhật.

- Từ 0.5.1, `podbag upgrade` kiểm tra đồng thời phiên bản CLI và Desktop đã cài đặt và cài các bản cập nhật hiện có.
- 0.5.2 bổ sung [hỗ trợ flake NixOS](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos) cho x86-64 và ARM64. Desktop hiển thị điều khiển cập nhật khi có phiên bản mới hơn.

Chạy các lệnh sau để cập nhật bản đã cài đặt và kiểm tra phiên bản.

```sh
podbag upgrade
podbag --version
```

Các bản CLI cho Linux có tên tệp riêng biệt. Bản glibc được biên dịch trên Debian 12. Bản musl được liên kết tĩnh.

| Bản dựng Linux | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| musl tĩnh | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

Xác minh cả hai bản bằng [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS). CLI cũng có trên [crates.io](https://crates.io/crates/podbag/0.6.0), cài bằng `cargo install podbag --version 0.6.0 --locked`.

[Tải Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [Toàn bộ nhật ký thay đổi](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)
