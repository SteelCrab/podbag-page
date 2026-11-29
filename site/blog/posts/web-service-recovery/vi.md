---
title: "Podbag Training · Khôi phục máy chủ web bằng nhật ký"
date: 2026-11-25
author: team
categories: [how-to]
tags: [cli, containers, desktop, logs, training]
summary: "Dùng nhật ký khởi động để tìm cài đặt bị thiếu, rồi kiểm tra rằng dịch vụ đã khôi phục có phản hồi."
image: logs-step-en.png
image_alt: "Training hiển thị lệnh đọc nhật ký khởi động"
outline: "Các bước thực hành"
draft: false
---

Máy chủ web có thể thoát ngay khi script khởi động kiểm tra một cài đặt bắt buộc. Trong mô-đun này, bạn tìm cài đặt bị thiếu trong nhật ký của container và kiểm tra bản sửa trong trình duyệt.

**Thời gian** 10–15 phút. Mô-đun này nối tiếp [Thay thế và dọn dẹp dịch vụ web](../web-service-lifecycle/).

![lab-web đầu tiên thoát vì thiếu SITE_TITLE và nhật ký của nó báo điều đó; lab-web thứ hai có cài đặt này và phục vụ 127.0.0.1:18082](architecture-vi-light.svg)

## Bắt đầu mô-đun

Bạn cần Podbag Desktop và CLI phiên bản 0.4.0 trở lên.

Mở **Training** trong Podbag Desktop và chọn **Khôi phục máy chủ web bằng nhật ký**. Mô-đun mới xuất hiện sau khi chọn **Làm mới**. Chạy lệnh bắt đầu hiển thị ở đó trong terminal của bạn.

```sh
podbag lab start web-service-recovery
```

Tiếp tục khi thấy dấu nhắc `training $`. Phiên thực hành có kho image riêng, và lúc đầu kho này trống.

![Training liệt kê các bước khôi phục và hiển thị lệnh bắt đầu](start-en.png)

Để làm các bước trong TUI thay cho Podbag Desktop, hãy thêm `--tui`.

```sh
podbag lab start web-service-recovery --tui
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

## Chạy máy chủ và xem lỗi

Sao chép lệnh từ Training. Máy chủ chạy ở chế độ nền và kiểm tra biến môi trường `SITE_TITLE`. Lệnh này không đặt biến đó. Vì vậy, script khởi động thoát với mã `1`.

```sh
podbag run -d --name lab-web --network none docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

Mở **Container thực hành → lab-web**. Tìm `Exited (1)` trong chi tiết container. Khi bạn mở container này, Training chuyển sang bước đọc nhật ký.

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web**.
- **Trong TUI:** Chọn `lab-web` trong **Container** rồi nhấn `Enter`.

Trong terminal, `podbag ps -a` hiển thị `Exited (1)` ở cột STATUS. Bước này được hoàn thành trong Desktop hoặc TUI.

![Chi tiết trong Container thực hành cho thấy lab-web đã thoát với mã 1](failed-en.png)

## Đọc nhật ký khởi động

Quay lại cùng terminal. Nhật ký cho biết tiến trình cần cài đặt nào.

```sh
podbag logs lab-web
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Nhật ký**.
- **Trong TUI:** Chọn `lab-web` trong **Container** rồi nhấn `l`.

![Training làm nổi bật lệnh đọc nhật ký sau khi bạn xem container đã thoát](logs-step-en.png)

![Terminal báo SITE_TITLE is required](terminal-logs-en.png)

## Thêm cài đặt bị thiếu

Xóa container bị lỗi để dùng lại tên của nó. Sau đó chạy lệnh hiển thị trong Training. Tùy chọn `-e` đặt `SITE_TITLE` bên trong container mới. Nếu cổng mặc định `18082` đang được dùng, hãy dùng cổng hiển thị trong Training.

```sh
podbag rm lab-web
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Xóa** và xác nhận.
- **Trong TUI:** Chọn `lab-web` trong **Container**, nhấn `d`, rồi nhấn `y`.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18082:8080 -e 'SITE_TITLE=Recovered Podbag site' docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## Kiểm tra máy chủ đã sửa

Đi tới **Container thực hành → lab-web → Xem cổng**. Chọn **Mở trong trình duyệt**. Trang hiển thị **Recovered Podbag site**. Podbag kiểm tra phản hồi HTTP 200 và tiêu đề mong đợi.

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Xem cổng**.
- **Trong TUI:** Chọn `lab-web` trong **Container** rồi nhấn `Enter`.
- **Trong Podbag Desktop:** Chọn **Mở trong trình duyệt**.
- **Trong TUI:** Mở `http://127.0.0.1:18082/` trong trình duyệt. Khi trang hiện ra, nhấn `o`.

Trong terminal, `podbag ps` hiển thị cùng ánh xạ ở cột PORTS: `127.0.0.1:18082->8080/tcp`. Bước này được hoàn thành trong Desktop hoặc TUI.

![Chi tiết máy chủ đang chạy hiển thị địa chỉ localhost và nút mở trình duyệt](ports-en.png)

![Trang đã khôi phục hiển thị Recovered Podbag site](page-en.png)

## Dọn dẹp và kết thúc

Dừng `lab-web` bằng `podbag stop lab-web`, hoặc trong Desktop hay TUI. Xóa container trong cùng terminal và kết thúc phiên.

- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Dừng**. Nút Dừng là biểu tượng □ ở đầu bên phải của hàng `lab-web`.
- **Trong TUI:** Chọn `lab-web` trong **Container** rồi nhấn `x`.
- **Trong Podbag Desktop:** Chọn **Container thực hành → lab-web → Xóa** và xác nhận.
- **Trong TUI:** Chọn `lab-web` trong **Container**, nhấn `d`, rồi nhấn `y`.

```sh
podbag stop lab-web
podbag rm lab-web
exit
```

Các tài nguyên thực hành tạm thời đã được xóa. Training hiển thị mô-đun đã hoàn thành.

![Training ghi nhận bài thực hành khôi phục đã hoàn thành](complete-en.png)

[Mô-đun Training tiếp theo · Kết nối hai container bằng tên](../container-network/)
