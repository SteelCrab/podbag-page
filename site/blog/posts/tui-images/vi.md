---
title: "Podbag TUI · Tải và dọn dẹp image"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, images, registry]
summary: "Tìm image trên Docker Hub, tải image từ một registry, chạy image, xem bên trong image và xóa những image bạn không cần."
image: tui-pull-vi.png
image_alt: "Cửa sổ Tải image của podbag tui với kết quả Docker Hub cho nginx"
outline: "Trong hướng dẫn này"
draft: false
---

Nhấn `2` để mở danh sách Image. Danh sách hiện tên kèm tag, dung lượng và ngày tạo của mỗi image. Phần chi tiết hiện ID, tag, các container đang dùng image đó và dung lượng của image.

**Thời gian** 5 phút.

![Danh sách Image của podbag tui với image nginx:alpine đang được chọn, các nút, tag và dung lượng của image](tui-images-vi.png)

Các nút phía trên danh sách là các thao tác với image: **Tải image**, **Chạy container**, **Chi tiết hình ảnh**, **Quét ảnh** và **Nhập từ Docker**. Nhấn phím hoặc bấm vào nút.

podbag có thể nén các image không có container nào dùng. Khi đó, dung lượng cho biết image nhỏ đi bao nhiêu, ví dụ `3MB (−63%)`.

## Tải image

1. Nhấn `p`. Cửa sổ **Tải image** mở ra. Ở bất kỳ danh sách nào, `Ctrl+Shift+P` cũng mở cửa sổ này.
2. Gõ một tên, ví dụ `nginx`. Với Docker Hub, kết quả hiện sau khi bạn gõ hai chữ cái.
3. Chọn một kết quả bằng `↑` `↓` và nhấn `Enter`. TUI hỏi tag. Để trống để dùng `latest`.

![Cửa sổ Tải image của podbag tui với kết quả Docker Hub cho nginx](tui-pull-vi.png)

Bạn cũng có thể gõ tên đầy đủ kèm tag, ví dụ `nginx:alpine`, rồi nhấn `Enter`. Dòng thông báo hiện tiến độ, rồi hiện `Pulled nginx:alpine`.

## Tải từ registry khác

- `Tab` và `Shift+Tab` đổi nơi tải image: Docker Hub, GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry hoặc một registry khác.
- `F2` mở danh sách registry. Gõ chữ để lọc danh sách.
- Một số registry cần host, ví dụ địa chỉ Amazon ECR của bạn. Khi đó, cửa sổ hiện thêm một dòng host.
- `F3` đăng nhập vào registry. Menu Thao tác (`a`) cũng có mục **Đăng nhập**: chọn một registry và đăng nhập trước khi tải image.

Tìm kiếm chỉ hoạt động với Docker Hub. Với các registry khác, hãy gõ tên image.

## Chạy, xem bên trong và quét

- `R` mở **Chạy container** với image đang chọn. [Quản lý container](../tui-containers/) giới thiệu biểu mẫu này.
- `I` mở **Chi tiết hình ảnh**. Mục này hiện tag và mã băm (digest) của image. Với podbag, mục này cũng hiện các tệp và các lớp: một tệp cho biết lớp đã ghi ra tệp đó, và một lớp cho biết các tệp mà lớp đó đã thêm hoặc thay đổi.
- `S` quét image bằng Trivy. Hãy cài Trivy trước. TUI hiện các gói và các phát hiện theo mức độ nghiêm trọng.

## Xóa image

- `d` xóa image đang chọn. TUI hỏi trước.
- `c` dọn dẹp: phím này xóa các image không có container nào dùng. TUI hỏi trước.

## Sao chép image từ Docker

Khi engine là podbag, nhấn `M`. Menu Thao tác (`a`) cũng có mục **Nhập từ Docker**. Mục này liệt kê các image của Docker. Chọn image bằng `Space` và nhấn `Enter`. Kiểm tra danh sách, rồi TUI sao chép các image đó vào podbag.

## Tiếp theo

[Quản lý volume và mạng](../tui-volumes-networks/).
