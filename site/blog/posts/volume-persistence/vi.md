---
title: "Podbag Training · Giữ tệp khi thay container"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Volume lưu các tệp vẫn còn sau khi container bị xóa."
image: read-en.png
image_alt: "Giữ tệp khi thay container"
outline: "Các bước thực hành"
draft: false
---

Volume lưu các tệp vẫn còn sau khi container bị xóa. Xem hình động, rồi thử cùng các bước đó với `app-a` và `app-b`.

**Thời gian** 15 phút

![app-a ghi note.txt vào volume training-data và app-b đọc tệp đó; volume vẫn còn sau khi cả hai container bị xóa](architecture-vi-light.svg)

## Lộ trình cho người mới

[Chạy container đầu tiên](../container-basics/) → [Mở máy chủ web trong trình duyệt](../web-basics/) → **Giữ tệp khi thay container** → [Thay thế và dọn dẹp dịch vụ web](../web-service-lifecycle/)

[![Volume vẫn còn khi thay container](volume-life.webp)](volume-life.mp4)

## Bắt đầu phiên thực hành

Bạn cần Podbag Desktop và CLI phiên bản 0.4.0 trở lên.

Mở **Training** trong Podbag Desktop và chọn **Giữ tệp khi thay container**. Mô-đun mới xuất hiện sau khi chọn **Làm mới**. Chạy lệnh bắt đầu hiển thị ở đó trong terminal của bạn.

```sh
podbag lab start volume-persistence
```

Tiếp tục khi thấy dấu nhắc `training $`. Phiên thực hành có kho image riêng, và lúc đầu kho này trống.

![Bắt đầu phiên thực hành](start-en.png)

Để làm các bước trong TUI thay cho Podbag Desktop, hãy thêm `--tui`.

```sh
podbag lab start volume-persistence --tui
```

Trong TUI, nhấn `:` để mở shell Training cho bước chạy lệnh, gõ `exit` để quay lại TUI và nhấn `q` để kết thúc phiên.

## Tải image về

Phiên thực hành bắt đầu với kho image trống. Các container trong mô-đun này chạy từ `docker.io/library/busybox:1.37.0`, nên hãy tải image này về trước.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → Tải docker.io/library/busybox:1.37.0**.
- **Trong TUI:** Mở **Image**, nhấn `p`, gõ `docker.io/library/busybox:1.37.0` rồi nhấn `Enter`.

Podbag kiểm tra rằng image đã được lưu.

![Nút Tải docker.io/library/busybox:1.37.0 trong Container thực hành](gui-pull-en.png)

## Tạo volume

Tạo volume có tên `training-data` trong phiên thực hành.

```sh
podbag volume create training-data
```

- **Trong Podbag Desktop:** Chọn **Volume thực hành → Tạo volume training-data**.
- **Trong TUI:** Mở **Volume**, nhấn `v`, gõ `training-data` rồi nhấn `Enter`.

![Tạo volume](create-en.png)

## Ghi tệp từ app-a

`-v training-data:/data` gắn volume vào container. Lệnh này ghi `note.txt`, rồi `app-a` thoát.

```sh
podbag run --name app-a --network none -v training-data:/data docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "hello from app-a" > /data/note.txt'
```

![Ghi tệp từ app-a](write-en.png)

## Xóa app-a

Xóa container đã dừng. Volume vẫn còn trong phiên thực hành.

```sh
podbag rm app-a
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → app-a → Xóa** và xác nhận.
- **Trong TUI:** Chọn `app-a` trong **Container**, nhấn `d`, rồi nhấn `y`.

![Xóa app-a](removeWriter-en.png)

## Đọc tệp từ app-b

`app-b` gắn cùng volume đó. Hậu tố `:ro` làm cho volume chỉ đọc. Terminal hiển thị `hello from app-a`.

```sh
podbag run --name app-b --network none -v training-data:/data:ro docker.io/library/busybox:1.37.0 cat /data/note.txt
```

![Đọc tệp từ app-b](read-en.png)

![Đọc tệp từ app-b](terminal-read-en.png)

## Xóa app-b

Xóa container thứ hai để giải phóng volume trước khi xóa volume.

```sh
podbag rm app-b
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → app-b → Xóa** và xác nhận.
- **Trong TUI:** Chọn `app-b` trong **Container**, nhấn `d`, rồi nhấn `y`.

![Xóa app-b](removeReader-en.png)

## Mở chi tiết volume

`volume inspect` hiển thị chi tiết của volume, như tên và điểm gắn kết. Hãy chạy lệnh, hoặc mở volume trong Desktop hay TUI.

```sh
podbag volume inspect training-data
```

- **Trong Podbag Desktop:** Chọn **Volume thực hành → training-data**.
- **Trong TUI:** Chọn `training-data` trong **Volume** rồi nhấn `Enter`.

Podbag kiểm tra rằng chi tiết có `training-data`.

![Mở chi tiết volume](inspect-en.png)

![Mở chi tiết volume](gui-inspect-en.png)

## Xóa volume

`volume rm` xóa volume và các tệp bên trong. Hãy chạy lệnh, hoặc xóa nó trong Desktop hay TUI. Trong Desktop, hãy kiểm tra hộp thoại hiển thị `training-data`.

```sh
podbag volume rm training-data
```

- **Trong Podbag Desktop:** Chọn **Volume thực hành → training-data → Xóa** và xác nhận.
- **Trong TUI:** Chọn `training-data` trong **Volume**, nhấn `d`, rồi nhấn `y`.

Podbag kiểm tra rằng `training-data` đã bị xóa.

![Xóa volume](delete-en.png)

![Xóa volume](gui-delete-en.png)

## Kiểm tra danh sách volume

Quay lại cùng terminal. Danh sách volume không còn `training-data`.

```sh
podbag volume ls
```

![Kiểm tra danh sách volume](checkVolumes-en.png)

## Kết thúc phiên thực hành

Chạy lệnh ở bước cuối cùng. Training ghi nhận hoàn thành sau khi môi trường thực hành đã được xóa.

```sh
exit
```

![Kết thúc phiên thực hành](finish-en.png)

![Training hiển thị tất cả các bước đã hoàn thành](complete-en.png)

[Mô-đun tiếp theo · Thay thế và dọn dẹp dịch vụ web](../web-service-lifecycle/)
