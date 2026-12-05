---
title: "Podbag Desktop · Kubernetes và cài đặt"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, kubernetes, settings]
summary: "Chọn một cụm, tạo cụm cục bộ, xem Pod, Service, Deployment, yêu cầu ổ đĩa và Route của OpenShift trong cụm, rồi đặt khởi động, ngôn ngữ, giao diện, VM, cập nhật và lệnh terminal."
image: gui-settings-vi.png
image_alt: "Trang Cài đặt của Podbag Desktop"
outline: "Trong hướng dẫn này"
draft: false
---

Podbag Desktop hiện các cụm Kubernetes bên cạnh container của bạn. **Cài đặt** có các tùy chọn của ứng dụng, engine và VM.

**Thời gian** 5 phút.

## Xem một cụm Kubernetes

Ứng dụng dùng `kubectl` và các ngữ cảnh (context) của nó. Hãy cài `kubectl` trước.

1. Nhấp vào **Kubernetes** trên thanh bên. Danh sách **Cụm** hiện cụm cục bộ và các ngữ cảnh trong kubeconfig của bạn. **Trạng thái** hiện **Đã kết nối** hoặc **Không kết nối được**. **Ngữ cảnh hiện tại** là ngữ cảnh mà `kubectl` đang dùng.
2. Nhấp vào một cụm. Trang hiện **Pod**, **Service**, **Deployment** và **Yêu cầu ổ đĩa**, mỗi mục trong một tab. Thanh bên liệt kê các mục này dưới **Kubernetes**, mỗi mục kèm số lượng.
3. Chọn cụm khác trong **Ngữ cảnh cụm**. Để quay lại danh sách, nhấp vào **Kubernetes** trên thanh bên.
4. Đánh dấu **Tất cả namespace** để xem mọi namespace. Nếu không, bạn chỉ thấy namespace của ngữ cảnh.

![Danh sách Cụm của Podbag Desktop với các ngữ cảnh dev, staging và ocp](gui-clusters-vi.png)

![Danh sách Pod của ngữ cảnh dev trong Podbag Desktop](gui-kubernetes-vi.png)

Nhấp vào một mục để xem toàn bộ mục đó ở dạng JSON. Trang Kubernetes chỉ đọc. Trang này không thay đổi gì trong cụm. Một cụm không phản hồi sẽ hiện thông báo của `kubectl` và nút **Cụm** để quay lại danh sách.

## Tạo cụm cục bộ

Các gói Desktop có sẵn Kind. Hãy cài cả `kubectl` và Docker CLI.

1. Trong danh sách **Cụm**, nhấp vào **Thêm cụm**. **Cài đặt Kubernetes cục bộ** mở ra. Khi bạn đã có cụm cục bộ, nút này là **Quản lý cụm cục bộ**.
2. Chọn engine. Trên macOS, **Máy ảo Podbag** là mặc định.
3. Chọn **Phiên bản Kubernetes** và **Số nút**.
4. Trong **Runtime của pod**, giữ **containerd** hoặc chọn **Podbag (thử nghiệm)**.
5. Nhấp vào **Tạo cụm**. Bạn có thể đóng cửa sổ. Việc tạo cụm vẫn tiếp tục.

**Đặt lại cụm** tạo lại cụm với cùng cài đặt. **Xóa** xóa cụm. Cả hai đều xóa workload và dữ liệu của cụm. **Cài đặt** › **Cụm cục bộ** mở cùng cửa sổ này.

## Xem Route của OpenShift

Trên một cụm OpenShift, trang Kubernetes còn có tab **Route**, và thanh bên cũng liệt kê **Route**. Route là địa chỉ công khai của một Service. Ứng dụng chỉ hiện Route khi API của cụm cung cấp `route.openshift.io/v1`. Các cụm khác không có tab Route.

![Danh sách Route của ngữ cảnh ocp trong Podbag Desktop](gui-routes-vi.png)

Danh sách hiện **Máy chủ**, **Đường dẫn**, **Service** và chế độ **TLS** của mỗi Route. Nhấp vào một máy chủ để mở địa chỉ của nó trong trình duyệt. Địa chỉ bắt đầu bằng `https://` khi Route có cài đặt TLS. Nếu không, địa chỉ bắt đầu bằng `http://`.

**Di chuyển** không sao chép Route. Máy chủ của một Route thuộc về cụm của nó.

## Thay đổi cài đặt

Mở **Cài đặt** trên thanh bên, hoặc nhấn `⌘,` (`Ctrl+,` trên Linux và Windows).

![Trang Cài đặt của Podbag Desktop](gui-settings-vi.png)

- **Tìm cài đặt:** gõ tên một cài đặt hoặc một từ liên quan.
- **Khởi động:** **Mở Podbag Desktop khi tôi đăng nhập**.
- **Ngôn ngữ:** **Theo hệ thống** hoặc một trong tám ngôn ngữ.
- **Giao diện:** **Theo hệ thống**, **Sáng** hoặc **Tối**.
- **Engine:** xem [Engine, lệnh docker và di chuyển](../gui-engines/).
- **Mạng**, **Proxy kho đăng ký** và **Trình dựng:** các mặc định mạng của engine, các proxy tới registry image và các builder của Buildx.
- **Cụm cục bộ:** xem phần bên trên.
- **Máy ảo:** có trên macOS và Windows. Xem phần bên dưới. Trên macOS, **Lưu trữ của VM** và **Thư mục đồng bộ** cũng ở đây.
- **Thông báo:** chọn việc các tác vụ thường ngày có hiện cửa sổ bật lên hay không. Lỗi luôn hiện. Chuông trên thanh tiêu đề liệt kê các thông báo mới nhất.
- **Cập nhật:** xem phần bên dưới.
- **Lệnh terminal:** chương trình mà terminal chạy khi bạn gõ `podbag`. Khi terminal không tìm thấy lệnh này, nút **Cài đặt** sẽ thêm lệnh. Lệnh dùng podbag của ứng dụng, nên được cập nhật cùng ứng dụng.
- **Giới thiệu:** podbag là gì.

## Đặt máy ảo

**Máy ảo** hiện trạng thái VM, tài nguyên đang dùng, thời gian VM đã chạy và ổ đĩa của nó. **Bật VM**, **Dừng VM** và **Khởi động lại VM** cũng có ở đây. Khi VM đã tắt vì rảnh, trạng thái là **Chế độ ngủ**. Lệnh container tiếp theo sẽ bật lại VM.

![Mục Máy ảo trong cài đặt của Podbag Desktop](gui-vm-vi.png)

1. Thay đổi **Số CPU**, **Bộ nhớ (GB)** hoặc **Tắt khi rảnh (phút)**. `0` nghĩa là không bao giờ tắt.
2. Nhấp vào **Áp dụng**.
3. Khi VM đang chạy, ứng dụng hỏi khi nào dùng cài đặt mới: **Khởi động lại ngay** hoặc **Ở lần khởi động sau**. Ứng dụng cũng cho biết bao nhiêu container sẽ dừng.

**Thư mục được chia sẻ** liệt kê các thư mục trên Mac mà container có thể mount. Chỉ những thư mục này mới dùng được làm bind mount.

## Cập nhật podbag

**Cập nhật** hiện phiên bản của ứng dụng, của engine và của podbag trong terminal, phiên bản mới nhất và lần kiểm tra cuối.

![Mục Cập nhật trong cài đặt của Podbag Desktop](gui-updates-vi.png)

- **Kiểm tra cập nhật** tìm phiên bản mới. Ứng dụng cũng tự tìm mỗi ngày một lần.
- **Cập nhật podbag** cập nhật podbag trong terminal và ứng dụng. Sau đó, ứng dụng khởi động lại.

Khi có phiên bản mới, thanh trạng thái cũng hiện nó. Nhấp vào đó, hoặc vào **Cập nhật** trên thanh tiêu đề, để mở **Cập nhật**.

## Xem thêm

[Thực hành GUI](/vi/training/) có các mô-đun thực hành mà bạn bắt đầu trong **Training**. [Tài liệu sử dụng podbag](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md) có thêm thông tin về ứng dụng. Quay lại [cách dùng GUI](/vi/training/gui/).
