---
title: "Podbag Training · Khởi động lại container khi nó dừng"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, restart, training]
summary: "Để Podbag chạy lại một tác vụ bị lỗi bằng on-failure, đếm số lần khởi động lại, rồi xem always hoạt động thế nào và podbag stop kết thúc nó ra sao."
outline: "Các bước thực hành"
draft: false
---

Chính sách khởi động lại (restart policy) cho Podbag biết phải làm gì khi container dừng. Podbag có thể chạy lại container chỉ sau khi có lỗi, hoặc sau mỗi lần thoát. Trong mô-đun này, bạn chạy một tác vụ luôn bị lỗi và một container luôn kết thúc, rồi xem Podbag chạy lại chúng.

**Thời gian** 10 phút.

![podbag __restart chạy lại job ba lần sau khi nó lỗi, và chạy lại app sau mỗi lần thoát cho đến khi có podbag stop](architecture-vi-light.svg)

## Bắt đầu mô-đun

Mở **Training** trong Podbag Desktop và chọn **Khởi động lại container khi nó dừng**. Mô-đun mới xuất hiện sau khi chọn **Làm mới**. Hoặc chạy lệnh này trong terminal:

```sh
podbag lab start restart-policies
```

Bạn cần Podbag 0.4.0 trở lên. Tiếp tục tại dấu nhắc `training $`.

Để làm các bước trong TUI thay cho Podbag Desktop, hãy thêm `--tui`.

```sh
podbag lab start restart-policies --tui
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

## Chạy một tác vụ bị lỗi

Chạy một container tên `job`. Nó in `try` và kết thúc với mã lỗi `1`. Tùy chọn `--restart on-failure:3` chạy lại nó sau mỗi lỗi, tối đa 3 lần.

```sh
podbag run -d --name job --restart on-failure:3 docker.io/library/busybox:1.37.0 sh -c 'echo try; exit 1'
```

Podbag không có daemon. Khi container dừng, một tiến trình nhỏ `podbag __restart` chạy lại nó. Tiến trình này chờ 100 ms trước lần khởi động lại đầu tiên. Mỗi lần sau, thời gian chờ tăng gấp đôi. Podbag chờ đến khi `job` đã khởi động lại 3 lần.

## Đếm số lần khởi động lại

`podbag inspect` hiển thị chi tiết của container dưới dạng JSON. Hãy tìm `restart_count`.

```sh
podbag inspect job
```

Dòng `"restart_count": 3` cho thấy 3 lần khởi động lại. Sau đó `job` dừng hẳn với mã `1`. Podbag kiểm tra dòng này.

## Xem mọi lần chạy trong nhật ký

Nhật ký giữ đầu ra của mọi lần chạy.

```sh
podbag logs job
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → job → Nhật ký**.
- **Trong TUI:** Chọn `job` trong **Container** rồi nhấn `l`.

Chữ `try` được in 4 lần: lần chạy đầu và 3 lần khởi động lại. Podbag tìm một dòng `try`.

Xóa tác vụ này. Nó đã dừng, nên `rm` không cần `-f`.

```sh
podbag rm job
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → job → Xóa** và xác nhận.
- **Trong TUI:** Chọn `job` trong **Container**, nhấn `d`, rồi nhấn `y`.

## Chạy lại container sau mỗi lần thoát

Tùy chọn `--restart always` chạy lại container sau mỗi lần thoát, kể cả khi thoát bình thường. Container này in `start`, chờ 2 giây và kết thúc với mã `0`.

```sh
podbag run -d --name app --restart always docker.io/library/busybox:1.37.0 sh -c 'echo start; sleep 2'
```

Podbag chờ đến khi `app` đã khởi động lại ít nhất một lần. Trong Podbag, `--restart unless-stopped` hoạt động giống như vậy, vì không có gì tự chạy container khi máy khởi động.

## Dừng container

`podbag stop` dừng container. Lệnh này cũng ngừng việc khởi động lại cho đến lần `start` tiếp theo.

```sh
podbag stop app
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → app → Dừng**. Nút Dừng là biểu tượng □ ở đầu bên phải của hàng `app`.
- **Trong TUI:** Chọn `app` trong **Container** rồi nhấn `x`.

Podbag kiểm tra rằng `app` đã dừng. Liệt kê tất cả container để thấy nó vẫn ở trạng thái dừng.

```sh
podbag ps -a
```

Trạng thái của `app` là `Exited`. Podbag tìm chữ này.

## Chạy lại container

`podbag start` chạy container và bật lại việc khởi động lại.

```sh
podbag start app
```

- **Trong Podbag Desktop:** Chọn **Container thực hành → app → Chạy**.
- **Trong TUI:** Chọn `app` trong **Container** rồi nhấn `s`.

Podbag kiểm tra rằng `app` đang chạy.

## Dọn dẹp và kết thúc

Xóa container. Nó có thể đang chạy, nên `-f` dừng nó trước. Sau đó kết thúc phiên.

- **Trong Podbag Desktop:** Chọn **Container thực hành → app → Xóa** và xác nhận.
- **Trong TUI:** Chọn `app` trong **Container**, nhấn `d`, rồi nhấn `y`.

```sh
podbag rm -f app
exit
```

Các tài nguyên thực hành tạm thời đã được xóa. Training hiển thị mô-đun đã hoàn thành.
