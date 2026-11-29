---
title: "Podbag Training · Build image từ Dockerfile"
date: 2026-11-26
author: team
categories: [how-to]
tags: [builds, cli, desktop, images, training]
summary: "Build image từ Dockerfile, build lại bằng cache và mở trang của container trong trình duyệt."
outline: "Các bước thực hành"
draft: false
---

Dockerfile là tệp văn bản chứa các bước để tạo image. `podbag build` đọc tệp này và tự tạo image, không cần daemon hay BuildKit. Trong mô-đun này, bạn build image của một máy chủ web nhỏ, chạy nó và mở trang của nó.

**Thời gian** 10–15 phút.

![podbag build tạo image my-site:1 từ thư mục my-site; container web chạy image này và công bố 127.0.0.1:18095](architecture-vi-light.svg)

## Bắt đầu mô-đun

Bạn cần Podbag Desktop và CLI phiên bản 0.4.0 trở lên.

Mở **Training** trong Podbag Desktop và chọn **Build image từ Dockerfile**. Mô-đun mới xuất hiện sau khi chọn **Làm mới**. Hoặc chạy lệnh này trong terminal:

```sh
podbag lab start image-build
```

Tiếp tục tại dấu nhắc `training $`.

Để làm các bước trong TUI thay cho Podbag Desktop, hãy thêm `--tui`.

```sh
podbag lab start image-build --tui
```

Trong TUI, nhấn `:` để mở shell Training cho bước chạy lệnh, gõ `exit` để quay lại TUI và nhấn `q` để kết thúc phiên.

Phiên thực hành đặt một thư mục tên `my-site` vào thư mục thực hành. Thư mục này có hai tệp. `index.html` là trang web:

```text
Hello from my-site
```

`Dockerfile` có bốn bước:

```dockerfile
FROM docker.io/library/busybox:1.37.0
COPY index.html /www/index.html
EXPOSE 8080
CMD ["httpd", "-f", "-p", "8080", "-h", "/www"]
```

`FROM` chọn image nền. `COPY` đưa trang web vào image. `EXPOSE` ghi chú cổng. `CMD` là lệnh mà container chạy.

## Tải image về

Phiên thực hành bắt đầu với kho image trống. Dockerfile của mô-đun này bắt đầu bằng `FROM docker.io/library/busybox:1.37.0`, nên hãy tải image nền này về trước.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → Tải docker.io/library/busybox:1.37.0**.
- **Trong TUI:** Mở **Image**, nhấn `p`, gõ `docker.io/library/busybox:1.37.0` rồi nhấn `Enter`.

Podbag kiểm tra rằng image đã được lưu.

## Build image

```sh
podbag build -t my-site:1 my-site
```

Từ cuối cùng, `my-site`, là build context: thư mục mà `COPY` đọc tệp từ đó. `-t` đặt tên cho image. podbag dùng image nền đã tải về và in từng bước. Podbag kiểm tra rằng image `my-site:1` đã có.

## Build lại bằng cache

Chạy lại cùng lệnh đó.

```sh
podbag build -t my-site:1 my-site
```

podbag giữ kết quả của từng bước. Không có gì thay đổi, nên bước `COPY` in `Using cache`. Podbag tìm các từ này trong kết quả. Khi bạn sửa `index.html`, bước đó sẽ chạy lại.

## Chạy image mới

Chạy một container tên `web` từ image này. Nếu cổng mặc định `18095` đang được dùng, hãy dùng cổng hiển thị trong Training.

```sh
podbag run -d --name web -p 127.0.0.1:18095:8080 my-site:1
```

Bạn không đưa lệnh nào. Container chạy `CMD` trong Dockerfile. Podbag kiểm tra rằng `web` đang chạy, công bố cổng và hiển thị **Hello from my-site**.

## Mở trang trong Desktop

Đi tới **Container thực hành → web → Xem cổng**. Chọn **Mở trong trình duyệt**. Trang hiển thị **Hello from my-site**. Podbag kiểm tra phản hồi HTTP 200 và dòng chữ này.

- **Trong Podbag Desktop:** Chọn **Container thực hành → web → Xem cổng**.
- **Trong TUI:** Chọn `web` trong **Container** rồi nhấn `Enter`.
- **Trong Podbag Desktop:** Chọn **Mở trong trình duyệt**.
- **Trong TUI:** Mở `http://127.0.0.1:18095/` trong trình duyệt. Khi trang hiện ra, nhấn `o`.

Trong terminal, `podbag ps` hiển thị cùng ánh xạ ở cột PORTS: `127.0.0.1:18095->8080/tcp`. Bước này được hoàn thành trong Desktop hoặc TUI.

## Dọn dẹp và kết thúc

Dừng `web`, sau đó xóa container và image. Chạy các lệnh trong cùng terminal, hoặc dùng Desktop hay TUI.

- **Trong Podbag Desktop:** Chọn **Container thực hành → web → Dừng**. Nút Dừng là biểu tượng □ ở đầu bên phải của hàng `web`.
- **Trong TUI:** Chọn `web` trong **Container** rồi nhấn `x`.
- **Trong Podbag Desktop:** Chọn **Container thực hành → web → Xóa** và xác nhận.
- **Trong TUI:** Chọn `web` trong **Container**, nhấn `d`, rồi nhấn `y`.
- **Trong Podbag Desktop:** Chọn **Container thực hành → Xóa image my-site:1** và xác nhận.
- **Trong TUI:** Chọn `my-site:1` trong **Image**, nhấn `d`, rồi nhấn `y`.

```sh
podbag stop web
podbag rm web
podbag rmi my-site:1
exit
```

Phiên thực hành tạm thời đã được xóa. Training hiển thị mô-đun đã hoàn thành.
