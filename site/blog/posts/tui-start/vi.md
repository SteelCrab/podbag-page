---
title: "Podbag TUI · Khởi động TUI và đọc màn hình"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, terminal]
summary: "Mở podbag tui, đọc dòng trên cùng, các danh sách và phần chi tiết, rồi di chuyển bằng bàn phím hoặc chuột."
image: tui-start-vi.png
image_alt: "podbag tui với các thẻ tài nguyên, danh sách Container và chi tiết của container web"
outline: "Trong hướng dẫn này"
draft: false
---

`podbag tui` là một bảng điều khiển trong terminal. Nó hiện container, image, volume và mạng của bạn. Bạn thao tác với chúng bằng phím. TUI không cần cửa sổ, nên nó cũng chạy được qua SSH.

**Thời gian** 5 phút.

## Khởi động TUI

Chạy lệnh này trong terminal.

```sh
podbag tui
```

TUI kết nối với engine của podbag. Trên macOS, TUI không bật VM đang dừng hoặc đang ở **Chế độ ngủ**. Nhấn `V` để bật VM. Để dùng engine khác cho một lần chạy, hãy thêm `--engine`. Các giá trị là `podbag`, `docker`, `podman`, `kiri`, `context:NAME` và `unix:///path`.

```sh
podbag tui --engine docker
```

TUI vừa với terminal có kích thước 80×24. Trong terminal rộng, TUI hiện nhiều hơn: các thẻ có biểu tượng cho bốn danh sách, và phần chi tiết bên cạnh danh sách.

## Đọc màn hình

![podbag tui với các thẻ tài nguyên, danh sách Container và chi tiết của container web](tui-start-vi.png)

- **Dòng trên cùng:** phiên bản podbag, engine đang dùng (nhấn `E` để đổi) và nơi lệnh `docker` gửi tới (`docker → podbag`). Ở bên phải, `● live` nghĩa là TUI nhận sự kiện từ engine. `○ polling` nghĩa là TUI đọc lại các danh sách mỗi 2 giây.
- **Thẻ:** Container, Image, Volume và Mạng, kèm số lượng của mỗi loại. Trong terminal hẹp, các thẻ này là tab.
- **Dòng VM:** trên macOS, với podbag: trạng thái của VM, các container đang chạy, CPU và bộ nhớ.
- **Nút:** các thao tác chính của danh sách đang mở, ví dụ **Chạy container**, **Dừng VM** và **Làm mới**. Nhấn phím hoặc bấm vào nút.
- **Danh sách:** các dòng của danh sách đang mở. Dòng đang chọn được tô sáng. Trong danh sách Container, trạng thái có màu xanh lá khi container đang chạy.
- **Chi tiết:** thông tin của dòng đang chọn, nằm bên cạnh danh sách. Trong terminal hẹp, phần này nằm dưới danh sách.
- **Trang:** các nút cho các trang, từ **F6** Kubernetes đến **F12** Trình dựng.
- **Dòng thông báo:** kết quả của thao tác cuối cùng, một lỗi, hoặc địa chỉ của engine.
- **Dòng phím:** các phím của màn hình này. Bạn có thể bấm chuột vào chúng.

## Di chuyển

| Phím | Tác dụng |
|---|---|
| `1`–`4`, `Tab`, `←` `→` | Mở danh sách khác |
| `↑` `↓` hoặc `k` `j` | Di chuyển một dòng |
| `PgUp` `PgDn` | Di chuyển mười dòng |
| `Home` `End` hoặc `g` `G` | Đến dòng đầu hoặc dòng cuối |
| `Alt+←` `Alt+→` | Quay lại hoặc tiến tới giữa các danh sách, chi tiết và nhật ký bạn đã mở |
| `/`, `Ctrl+F` hoặc `Ctrl+K` | Tìm trong danh sách. `Enter` giữ kết quả tìm, `Esc` xóa nó |
| `Enter` hoặc `i` | Hiện tất cả chi tiết. `Esc` để quay lại |
| `a` hoặc `F2` | Mở menu Thao tác |
| `F5` | Làm mới |
| `N` | Hiện kết quả của 50 tác vụ gần nhất |

Tìm kiếm xét tên, các cột khác và ID.

## Hiện thanh bên

Nhấn `b`. Thanh bên hiện bốn danh sách và các trang: **F6** Kubernetes, **F7** Di chuyển, **F8** Hướng dẫn, **F9** Cài đặt, **F10** Mô hình, **F11** Tiện ích mở rộng và **F12** Trình dựng. Khi đó, các nút trang dưới danh sách sẽ ẩn đi. `[` và `]` làm thanh bên hẹp hơn hoặc rộng hơn. TUI nhớ lựa chọn của bạn. Thanh bên cần terminal rộng từ 56 cột trở lên.

## Dùng chuột

Chuột được bật khi TUI khởi động. Bấm vào một thẻ, một dòng, một nút, một mục ở thanh bên hoặc một phím trong dòng phím. Bấm đúp vào một dòng để hiện tất cả chi tiết của dòng đó. Trong menu, bấm đúp vào một dòng để mở dòng đó. Con lăn di chuyển dòng đang chọn. Nhấn `m` để tắt hoặc bật chuột, hoặc khởi động TUI bằng `podbag tui --no-mouse`.

## Xem phím tắt và thoát

Nhấn `?` để hiện các phím tắt. Nhấn phím bất kỳ để đóng cửa sổ này.

![Cửa sổ Phím tắt của podbag tui](tui-help-vi.png)

Nhấn `q` để thoát. `Ctrl+C` cũng thoát.

## Tiếp theo

[Quản lý container](../tui-containers/) bằng các phím của danh sách Container.
