---
title: "Podbag Training · Mở máy chủ web trong trình duyệt"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Máy chủ web nhận yêu cầu ở một cổng bên trong container."
image: gui-ports-en.png
image_alt: "Mở máy chủ web trong trình duyệt"
outline: "Các bước thực hành"
draft: false
---

Máy chủ web nhận yêu cầu ở một cổng bên trong container. Khi công bố cổng, trình duyệt có một địa chỉ trên máy tính của bạn. Trong mô-đun này, địa chỉ đó chỉ mở được trên máy tính này.

**Thời gian** 10 phút

![Trình duyệt mở 127.0.0.1:18080, địa chỉ này dẫn tới cổng 8080 của máy chủ web lab-web trong phiên thực hành](architecture-vi-light.svg)

## Lộ trình cho người mới

[Chạy container đầu tiên](../container-basics/) → **Mở máy chủ web trong trình duyệt** → [Giữ tệp khi thay container](../volume-persistence/) → [Thay thế và dọn dẹp dịch vụ web](../web-service-lifecycle/)

## Bắt đầu phiên thực hành

Bạn cần Podbag Desktop và CLI phiên bản 0.4.0 trở lên.

Mở **Training** trong Podbag Desktop và chọn **Mở máy chủ web trong trình duyệt**. Mô-đun mới xuất hiện sau khi chọn **Làm mới**. Chạy lệnh bắt đầu hiển thị ở đó trong terminal của bạn.

```sh
podbag lab start web-basics
```

Tiếp tục khi thấy dấu nhắc `training $`. Phiên thực hành có kho image riêng, và lúc đầu kho này trống.

![Bắt đầu phiên thực hành](start-en.png)

Để làm các bước trong TUI thay cho Podbag Desktop, hãy thêm `--tui`.

```sh
podbag lab start web-basics --tui
```

Trong TUI, nhấn `:` để mở shell Training cho bước chạy lệnh, gõ `exit` để quay lại TUI và nhấn `q` để kết thúc phiên.

Nếu cổng mặc định đang được dùng, hãy dùng cổng hiển thị trong Training. Lệnh và địa chỉ trình duyệt hiển thị cùng một cổng.

## Tải image về

Container chạy từ một image. Image chứa chương trình và các tệp của nó. Kho image của phiên thực hành đang trống, nên hãy tải image về trước khi chạy máy chủ web.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → Tải docker.io/library/busybox:1.37.0**.
- **Trong TUI:** Mở **Image**, nhấn `p`, gõ `docker.io/library/busybox:1.37.0` rồi nhấn `Enter`.

`docker.io` là Docker Hub. Podbag kiểm tra rằng image `docker.io/library/busybox:1.37.0` đã được lưu.

![Nút Tải docker.io/library/busybox:1.37.0 trong Container thực hành](gui-pull-en.png)

## Chạy máy chủ web

Sao chép lệnh của bước hiện tại. Lệnh này chạy BusyBox và phục vụ tệp `/www/index.html`. Lệnh này dùng image từ bước trước, nên không tải lại.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18080:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Podbag Training" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

![Chạy máy chủ web](runWeb-en.png)

## Kiểm tra ánh xạ cổng trong Desktop

Mở **Container thực hành → lab-web → Xem cổng**. Ánh xạ mặc định là `127.0.0.1:18080 → 8080/tcp`. Cổng đầu tiên thuộc về máy tính của bạn. Cổng thứ hai thuộc về container.

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Xem cổng**.
- **Trong TUI:** Chọn `lab-web` trong **Container** rồi nhấn `Enter`.

Trong terminal, `podbag ps` hiển thị cùng ánh xạ ở cột PORTS: `127.0.0.1:18080->8080/tcp`. Bước này được hoàn thành trong Desktop hoặc TUI.

![Kiểm tra ánh xạ cổng trong Desktop](ports-en.png)

![Kiểm tra ánh xạ cổng trong Desktop](gui-ports-en.png)

## Mở trang trong trình duyệt

Chọn **Mở trong trình duyệt**. Trang hiển thị **Podbag Training**. Desktop kiểm tra rằng địa chỉ cục bộ trả về HTTP 200 và đúng nội dung mong đợi.

- **Trong Podbag Desktop:** Chọn **Mở trong trình duyệt**.
- **Trong TUI:** Mở `http://127.0.0.1:18080/` trong trình duyệt. Khi trang hiện ra, nhấn `o`.

![Mở trang trong trình duyệt](browser-en.png)

![Mở trang trong trình duyệt](web-browser-en.png)

## Dừng máy chủ web

`stop` dừng một container đang chạy. Container không bị xóa. Nó vẫn còn với trạng thái `exited`. Hãy chạy lệnh, hoặc dừng nó trong Desktop hay TUI.

```sh
podbag stop lab-web
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Dừng**. Nút Dừng là biểu tượng □ ở đầu bên phải của hàng `lab-web`.
- **Trong TUI:** Chọn `lab-web` trong **Container** rồi nhấn `x`.

Podbag kiểm tra rằng `lab-web` đã dừng.

![Bước Dừng máy chủ web hiển thị đường dẫn trong Desktop và lệnh podbag stop lab-web](stop-en.png)

![Nút Dừng ở đầu bên phải của hàng lab-web trong Container thực hành](gui-stop-en.png)

## Xóa container đã dừng

Chạy lệnh xóa trong cùng terminal. Bước tiếp theo xuất hiện khi `lab-web` không còn nữa.

```sh
podbag rm lab-web
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Xóa** và xác nhận.
- **Trong TUI:** Chọn `lab-web` trong **Container**, nhấn `d`, rồi nhấn `y`.

![Xóa container đã dừng](remove-en.png)

## Kết thúc phiên thực hành

Chạy lệnh ở bước cuối cùng. Training ghi nhận hoàn thành sau khi môi trường thực hành đã được xóa.

```sh
exit
```

![Kết thúc phiên thực hành](finish-en.png)

![Training hiển thị tất cả các bước đã hoàn thành](complete-en.png)

[Mô-đun tiếp theo · Giữ tệp khi thay container](../volume-persistence/)
