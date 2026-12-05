---
title: "Podbag TUI · Kubernetes và cài đặt"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, kubernetes, settings]
summary: "Cài đặt một cụm Kubernetes cục bộ, xem Pod, Service, Deployment và yêu cầu ổ đĩa của một cụm, bắt đầu các mô-đun thực hành, rồi đổi engine, VM, ngôn ngữ và giao diện trong Cài đặt."
image: tui-settings-vi.png
image_alt: "Menu Cài đặt của podbag tui"
outline: "Trong hướng dẫn này"
draft: false
---

TUI cài đặt một cụm (cluster) Kubernetes cục bộ và hiện các tài nguyên của một cụm. Trang **Cài đặt** thay đổi cách podbag và TUI hoạt động.

**Thời gian** 5 phút.

## Cài đặt một cụm cục bộ

1. Nhấn `F6` và chọn **Cài đặt Kubernetes cục bộ**.
2. Trên macOS, chọn nơi cụm chạy: **Máy ảo Podbag** hoặc **Docker engine cục bộ riêng**.
3. Chọn **Runtime của pod**: **containerd** hoặc **Podbag (thử nghiệm)**.
4. Gõ phiên bản Kubernetes, hoặc để trống để dùng giá trị mặc định của kind.
5. Gõ số nút, từ 1 đến 255.
6. Kiểm tra phần tóm tắt và chọn **Tạo cụm**.

TUI hiện tiến độ. Tác vụ vẫn chạy khi bạn rời màn hình này. Khi đã có cụm, `F6` hiện **Quản lý cụm cục bộ**: xem chi tiết, đặt lại hoặc xóa cụm.

## Xem một cụm Kubernetes

TUI dùng `kubectl` và các ngữ cảnh (context) của nó. Hãy cài `kubectl` trước.

1. Nhấn `F6` và chọn **Tài nguyên Kubernetes**.
2. Chọn ngữ cảnh cụm: **Ngữ cảnh hiện tại** hoặc một ngữ cảnh theo tên.
3. Chọn namespace: namespace của ngữ cảnh hoặc **Tất cả namespace**.
4. Chọn loại tài nguyên. Mỗi loại hiện số lượng của nó.

![Tài nguyên Kubernetes của podbag tui kèm số lượng](tui-kubernetes-vi.png)

Danh sách hiện mỗi tài nguyên dưới dạng `namespace/name`. Nhấn `Enter` để xem tài nguyên dưới dạng JSON. **Làm mới** đọc lại danh sách. TUI chỉ đọc cụm. TUI không thay đổi cụm.

Trên một cụm OpenShift, **Route** cũng là một loại tài nguyên. TUI chỉ hiện nó khi API của cụm cung cấp Route. Một Route hiện máy chủ và đường dẫn, Service và chế độ TLS của nó, ví dụ `default/shop   shop.example.com/cart  frontend  edge`.

## Bắt đầu một mô-đun thực hành

Nhấn `F8`. **Hướng dẫn** liệt kê các mô-đun của [Thực hành](/vi/training/). Gõ chữ để tìm mô-đun.

- Chọn một mô-đun, rồi chọn **Bắt đầu thực hành · TUI** hoặc **Bắt đầu thực hành · CLI** để luyện tập.
- **Mở hướng dẫn trên web** mở hướng dẫn của mô-đun trong trình duyệt.

Bạn cũng có thể cài một tệp bài học và chạy các bài tập của nó trong một môi trường thực hành.

1. Tải một tệp bài học, ví dụ `volume-api.podbag` từ bài [Đọc JSON từ volume qua HTTP](../volume-api-lab/).
2. Chọn **Chọn tệp** và nhập đường dẫn của tệp.
3. Chọn **Cài mô-đun**.
4. Chọn **Bắt đầu thực hành**.

**Gỡ mô-đun** gỡ bài học.

## Mô hình, tiện ích mở rộng và trình dựng

- `F10` **Mô hình** chạy một mô hình Ollama cục bộ: tải một mô hình, rồi tạo văn bản.
- `F11` **Tiện ích mở rộng** cài, bật hoặc tắt và gỡ các tiện ích mở rộng.
- `F12` **Trình dựng** quản lý các trình dựng Buildx của engine.

## Thay đổi cài đặt

Nhấn `F9`, hoặc khởi động TUI bằng `podbag tui --settings`. Gõ một từ để tìm một cài đặt.

![Menu Cài đặt của podbag tui](tui-settings-vi.png)

- **Engine:** kết nối với engine khác, hoặc xem phiên bản của engine.
- **Máy ảo:** có khi dùng podbag trên macOS và Windows. Xem VM, bật, dừng hoặc khởi động lại VM. Trên macOS, **Áp dụng** thay đổi số CPU, bộ nhớ và thời gian chờ. TUI hỏi thay đổi có hiệu lực ngay hay ở lần khởi động sau. `V` cũng bật hoặc dừng VM.
- **Cập nhật:** xem phiên bản, kiểm tra bản cập nhật và cập nhật podbag.
- **Ngôn ngữ:** ngôn ngữ của hệ thống, hoặc một trong tám ngôn ngữ.
- **Giao diện:** màu của hệ thống, sáng hoặc tối.
- **Mở Podbag Desktop khi tôi đăng nhập:** bật hoặc tắt mục này.
- **Terminal:** mở shell của bạn. Gõ `exit` để quay lại TUI.
- **Thông báo:** hiện hoặc xóa kết quả của các tác vụ, và chọn có hiện các thông báo thường lệ hay không.
- **Lệnh terminal**, **Khay hệ thống** và **Mở cửa sổ terminal mới:** quản lý lệnh `podbag`, bật khay hệ thống, hoặc mở shell của bạn trong một cửa sổ mới.
- **Giới thiệu** và **Mở GitHub.**
- **Trình dựng**, **Cụm cục bộ**, **Cấu hình engine**, **Mạng**, **Nén image không dùng** và **Proxy kho đăng ký:** engine của podbag và các công cụ của engine.
- **Lưu trữ của VM**, **Thư mục được chia sẻ** và **Thư mục đồng bộ:** ổ đĩa và các thư mục của VM trên macOS.

Trên macOS, VM tắt khi không có việc. Khi đó, TUI hiện **Chế độ ngủ**. Lệnh container tiếp theo sẽ bật lại VM.

TUI lưu ngôn ngữ, giao diện và thanh bên trong `terminal.json`. Thư mục là `~/.podbag` trên macOS, `~/.config/podbag` trên Linux và `%LOCALAPPDATA%\podbag` trên Windows.

## Dùng menu

Các trang này là menu. `↑` `↓` để chọn, gõ chữ để lọc menu, `Enter` để mở và `Esc` để quay lại. Với chuột, bấm đúp vào một dòng, hoặc bấm vào dòng đó rồi bấm **Enter**.

## Xem thêm

[Tài liệu sử dụng podbag](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md) có tất cả phím và tùy chọn của TUI. Quay lại [cách dùng TUI](/vi/training/tui/).
