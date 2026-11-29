---
title: "Podbag Training · Thay thế và dọn dẹp dịch vụ web"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Thay thế một dịch vụ web đang chạy mà vẫn giữ nội dung của nó."
image: gui-ports-en.png
image_alt: "Thay thế và dọn dẹp dịch vụ web"
outline: "Các bước thực hành"
draft: false
---

Thay thế một dịch vụ web đang chạy mà vẫn giữ nội dung của nó. Dùng cùng volume và cùng địa chỉ cục bộ trước và sau khi thay thế.

**Thời gian** 15 phút

![site-v1 ghi trang web vào volume site-data rồi được thay bằng site-v2; site-v2 phục vụ cùng trang đó tại 127.0.0.1:18081](architecture-vi-light.svg)

## Lộ trình cho người mới

[Chạy container đầu tiên](../container-basics/) → [Mở máy chủ web trong trình duyệt](../web-basics/) → [Giữ tệp khi thay container](../volume-persistence/) → **Thay thế và dọn dẹp dịch vụ web**

## Bắt đầu phiên thực hành

Bạn cần Podbag Desktop và CLI phiên bản 0.4.0 trở lên.

Mở **Training** trong Podbag Desktop và chọn **Thay thế và dọn dẹp dịch vụ web**. Mô-đun mới xuất hiện sau khi chọn **Làm mới**. Chạy lệnh bắt đầu hiển thị ở đó trong terminal của bạn.

```sh
podbag lab start web-service-lifecycle
```

Tiếp tục khi thấy dấu nhắc `training $`. Phiên thực hành có kho image riêng, và lúc đầu kho này trống.

![Bắt đầu phiên thực hành](start-en.png)

Để làm các bước trong TUI thay cho Podbag Desktop, hãy thêm `--tui`.

```sh
podbag lab start web-service-lifecycle --tui
```

Trong TUI, nhấn `:` để mở shell Training cho bước chạy lệnh, gõ `exit` để quay lại TUI và nhấn `q` để kết thúc phiên.

Nếu cổng mặc định đang được dùng, hãy dùng cổng hiển thị trong Training. Lệnh và địa chỉ trình duyệt hiển thị cùng một cổng.

## Tải image về

Phiên thực hành bắt đầu với kho image trống. Các container trong mô-đun này chạy từ `docker.io/library/busybox:1.37.0`, nên hãy tải image này về trước.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → Tải docker.io/library/busybox:1.37.0**.
- **Trong TUI:** Mở **Image**, nhấn `p`, gõ `docker.io/library/busybox:1.37.0` rồi nhấn `Enter`.

Podbag kiểm tra rằng image đã được lưu.

![Nút Tải docker.io/library/busybox:1.37.0 trong Container thực hành](gui-pull-en.png)

## Tạo volume cho trang web

Tạo `site-data` để chứa trang web.

```sh
podbag volume create site-data
```

- **Trong Podbag Desktop:** Chọn **Volume thực hành → Tạo volume site-data**.
- **Trong TUI:** Mở **Volume**, nhấn `v`, gõ `site-data` rồi nhấn `Enter`.

![Tạo volume cho trang web](create-en.png)

## Chạy máy chủ đầu tiên

Chạy `site-v1`. Nó ghi `index.html` vào volume và phục vụ tệp đó ở cổng đã công bố. Cổng mặc định trên máy tính của bạn là `18081`.

```sh
podbag run -d --name site-v1 -p 127.0.0.1:18081:8080 -v site-data:/site docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "My Podbag site" > /site/index.html && exec httpd -f -p 8080 -h /site'
```

![Chạy máy chủ đầu tiên](runFirst-en.png)

## Kiểm tra cổng của máy chủ đầu tiên

Chọn **Container thực hành → site-v1 → Xem cổng**. Kiểm tra địa chỉ trong bảng chi tiết.

- **Trong Podbag Desktop:** Chọn **Container thực hành → site-v1 → Xem cổng**.
- **Trong TUI:** Chọn `site-v1` trong **Container** rồi nhấn `Enter`.

Trong terminal, `podbag ps` hiển thị cùng ánh xạ ở cột PORTS: `127.0.0.1:18081->8080/tcp`. Bước này được hoàn thành trong Desktop hoặc TUI.

![Kiểm tra cổng của máy chủ đầu tiên](ports-en.png)

![Kiểm tra cổng của máy chủ đầu tiên](gui-ports-en.png)

## Mở trang của máy chủ đầu tiên

Chọn **Mở trong trình duyệt**. Kiểm tra rằng trang hiển thị **My Podbag site**.

- **Trong Podbag Desktop:** Chọn **Mở trong trình duyệt**.
- **Trong TUI:** Mở `http://127.0.0.1:18081/` trong trình duyệt. Khi trang hiện ra, nhấn `o`.

![Mở trang của máy chủ đầu tiên](browser-en.png)

![Mở trang của máy chủ đầu tiên](web-browser-en.png)

## Dừng máy chủ đầu tiên

`stop` dừng một container đang chạy. Container không bị xóa. Nó vẫn còn với trạng thái `exited`. Hãy chạy lệnh, hoặc dừng nó trong Desktop hay TUI.

```sh
podbag stop site-v1
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → site-v1 → Dừng**. Nút Dừng là biểu tượng □ ở đầu bên phải của hàng `site-v1`.
- **Trong TUI:** Chọn `site-v1` trong **Container** rồi nhấn `x`.

Podbag kiểm tra rằng `site-v1` đã dừng.

![Dừng máy chủ đầu tiên](stop-en.png)

![Dừng máy chủ đầu tiên](gui-stop-en.png)

## Xóa máy chủ đầu tiên

Chạy lệnh xóa. Container biến mất, còn `site-data` vẫn ở trong phiên thực hành.

```sh
podbag rm site-v1
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → site-v1 → Xóa** và xác nhận.
- **Trong TUI:** Chọn `site-v1` trong **Container**, nhấn `d`, rồi nhấn `y`.

![Xóa máy chủ đầu tiên](remove-en.png)

## Chạy máy chủ thay thế

Chạy `site-v2` trên cùng cổng. Gắn `site-data` ở chế độ chỉ đọc. Máy chủ dùng trang đã có sẵn trong volume.

```sh
podbag run -d --name site-v2 -p 127.0.0.1:18081:8080 -v site-data:/site:ro docker.io/library/busybox:1.37.0 httpd -f -p 8080 -h /site
```

![Chạy máy chủ thay thế](runReplacement-en.png)

## Kiểm tra cổng của máy chủ thay thế

Chọn **Container thực hành → site-v2 → Xem cổng**. Kiểm tra rằng địa chỉ giống với máy chủ đầu tiên.

- **Trong Podbag Desktop:** Chọn **Container thực hành → site-v2 → Xem cổng**.
- **Trong TUI:** Chọn `site-v2` trong **Container** rồi nhấn `Enter`.

Trong terminal, `podbag ps` hiển thị cùng ánh xạ ở cột PORTS: `127.0.0.1:18081->8080/tcp`. Bước này được hoàn thành trong Desktop hoặc TUI.

![Kiểm tra cổng của máy chủ thay thế](portsReplacement-en.png)

![Kiểm tra cổng của máy chủ thay thế](gui-ports-replacement-en.png)

## Mở trang của máy chủ thay thế

Chọn lại **Mở trong trình duyệt**. Trang vẫn hiển thị **My Podbag site**. Desktop kiểm tra phản hồi bằng một yêu cầu mới.

- **Trong Podbag Desktop:** Chọn **Mở trong trình duyệt**.
- **Trong TUI:** Mở `http://127.0.0.1:18081/` trong trình duyệt. Khi trang hiện ra, nhấn `o`.

![Mở trang của máy chủ thay thế](browserReplacement-en.png)

![Mở trang của máy chủ thay thế](web-browserReplacement-en.png)

## Dừng máy chủ thay thế

`stop` dừng một container đang chạy. Container không bị xóa. Nó vẫn còn với trạng thái `exited`. Hãy chạy lệnh, hoặc dừng nó trong Desktop hay TUI.

```sh
podbag stop site-v2
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → site-v2 → Dừng**. Nút Dừng là biểu tượng □ ở đầu bên phải của hàng `site-v2`.
- **Trong TUI:** Chọn `site-v2` trong **Container** rồi nhấn `x`.

Podbag kiểm tra rằng `site-v2` đã dừng.

![Dừng máy chủ thay thế](stopReplacement-en.png)

![Dừng máy chủ thay thế](gui-stop-replacement-en.png)

## Xóa máy chủ thay thế

Xóa container đã dừng trong cùng terminal.

```sh
podbag rm site-v2
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → site-v2 → Xóa** và xác nhận.
- **Trong TUI:** Chọn `site-v2` trong **Container**, nhấn `d`, rồi nhấn `y`.

![Xóa máy chủ thay thế](removeReplacement-en.png)

## Mở chi tiết volume của trang web

`volume inspect` hiển thị chi tiết của volume, như tên và điểm gắn kết. Hãy chạy lệnh, hoặc mở volume trong Desktop hay TUI.

```sh
podbag volume inspect site-data
```

- **Trong Podbag Desktop:** Chọn **Volume thực hành → site-data**.
- **Trong TUI:** Chọn `site-data` trong **Volume** rồi nhấn `Enter`.

Podbag kiểm tra rằng chi tiết có `site-data`.

![Mở chi tiết volume của trang web](inspect-en.png)

![Mở chi tiết volume của trang web](gui-inspect-en.png)

## Xóa volume của trang web

`volume rm` xóa volume và các tệp bên trong. Hãy chạy lệnh, hoặc xóa nó trong Desktop hay TUI. Trong Desktop, hãy kiểm tra hộp thoại hiển thị `site-data`.

```sh
podbag volume rm site-data
```

- **Trong Podbag Desktop:** Chọn **Volume thực hành → site-data → Xóa** và xác nhận.
- **Trong TUI:** Chọn `site-data` trong **Volume**, nhấn `d`, rồi nhấn `y`.

Podbag kiểm tra rằng `site-data` đã bị xóa.

![Xóa volume của trang web](delete-en.png)

![Xóa volume của trang web](gui-delete-en.png)

## Kiểm tra danh sách container

Liệt kê tất cả container trong phiên thực hành. Danh sách trống.

```sh
podbag ps -a
```

![Kiểm tra danh sách container](checkContainers-en.png)

## Kiểm tra danh sách volume

Liệt kê các volume thực hành. Danh sách trống.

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

[Mô-đun Training tiếp theo · Khôi phục máy chủ web bằng nhật ký](../web-service-recovery/)
