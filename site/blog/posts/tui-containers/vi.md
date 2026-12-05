---
title: "Podbag TUI · Quản lý container"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, containers]
summary: "Chạy một container mới; chạy, dừng và khởi động lại container, đọc nhật ký, mở shell bên trong và xóa container, ngay trong danh sách Container."
image: tui-logs-vi.png
image_alt: "Nhật ký trực tiếp của container web trong podbag tui"
outline: "Trong hướng dẫn này"
draft: false
---

Danh sách Container hiện mọi container: cả container đang chạy và container đã dừng. Nhấn `1` để mở danh sách. Chọn một container, rồi nhấn một phím.

**Thời gian** 5 phút.

## Chạy một container

1. Nhấn `R`. TUI hỏi image.
2. Gõ image, ví dụ `nginx:alpine`, rồi nhấn `Enter`. Biểu mẫu **Chạy một container** mở ra.
3. Đặt những gì bạn cần: tên, cổng, biến môi trường, volume, lệnh, chính sách khởi động lại và **Xóa khi dừng**.
4. Chọn **Chạy container**.

Khi engine chưa có image, TUI tải image trước. Sau đó, nhật ký của container mới mở ra.

## Chạy, dừng và khởi động lại

- `s` chạy container đang chọn.
- `x` dừng container.
- `r` khởi động lại container.

Dòng thông báo hiện kết quả, và cột trạng thái thay đổi. Khi engine hỗ trợ tạm dừng và đổi tên container, `p` tạm dừng hoặc tiếp tục container, và `n` đổi tên container. Chỉ khi đó, cửa sổ Phím tắt (`?`) mới hiện các phím này.

## Đọc nhật ký

Nhấn `l`. TUI hiện 1.000 dòng cuối cùng trong đầu ra của container. Sau đó, TUI thêm các dòng mới khi chúng xuất hiện.

![Nhật ký trực tiếp của container web trong podbag tui](tui-logs-vi.png)

- `↑` `↓`, `PgUp` `PgDn` cuộn các dòng.
- `f` dừng hoặc bật lại việc theo dõi dòng mới.
- `w` ngắt các dòng dài.
- `Esc` quay lại danh sách.

## Mở shell

Chọn một container đang chạy và nhấn `e`. TUI chạy `sh` bên trong container, ngay trong terminal này. Việc này giống với lệnh sau.

```sh
podbag exec -it web sh
```

Gõ `exit` để quay lại TUI. Dòng thông báo cho biết shell đã kết thúc ra sao. Container phải có `sh`.

Nhấn `t` để mở shell trong một cửa sổ terminal mới. TUI vẫn mở trong cửa sổ này.

## Hiện tất cả chi tiết

`Enter` hoặc `i` hiện tất cả chi tiết của container dưới dạng JSON: image, lệnh, mount và mạng. Với container đang chạy, TUI cũng hiện các tiến trình và mức dùng tài nguyên nếu engine cung cấp. `Esc` để quay lại.

## Xóa container

`d` hoặc `Delete` xóa container đang chọn. TUI hỏi trước. Container đang chạy sẽ bị dừng, rồi bị xóa.

![podbag tui hỏi trước khi xóa container report](tui-remove-vi.png)

Nhấn `y` hoặc `Enter` để xóa. Nhấn `n` hoặc `Esc` để giữ lại. Bạn cũng có thể bấm **Có** hoặc **Không**.

`c` dọn dẹp: phím này xóa tất cả container đã dừng. TUI cũng hỏi trước.

## Tiếp theo

[Tải và dọn dẹp image](../tui-images/) trong danh sách Image.
