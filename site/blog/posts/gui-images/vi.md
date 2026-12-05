---
title: "Podbag Desktop · Tải và quản lý image"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, images, registry]
summary: "Tìm trên Docker Hub, tải image từ các registry khác, đăng nhập, nhập image từ Docker, xem bên trong một image và xóa những image bạn không cần."
image: gui-pull-vi.png
image_alt: "Bảng Tải image của Podbag Desktop với kết quả cho nginx"
outline: "Trong hướng dẫn này"
draft: false
---

Mở **Image** trên thanh bên. Danh sách hiện mỗi image một lần, theo ID. **Tên** hiện các tên repository của image và **Thẻ** hiện các tag của chúng. Danh sách cũng hiện ID, dung lượng và ngày tạo. Image đã nén hiện dung lượng trên đĩa và mức nhỏ đi. Xem [Nén image không dùng](../idle-image-compression/).

**Tìm kiếm** tìm theo tên, tag, ID và digest.

![Danh sách Image của Podbag Desktop](gui-images-vi.png)

**Thời gian** 5 phút.

## Tải image từ Docker Hub

1. Nhấp vào **Tải image**. Ở bất kỳ trang nào, bạn cũng có thể nhấn `⌘⇧P` (`Ctrl+Shift+P` trên Linux và Windows).
2. Gõ một tên, ví dụ `nginx`. Bảng tìm trên Docker Hub trong khi bạn gõ.
3. Chọn một kết quả bằng `↑` `↓` rồi nhấn `Enter`, hoặc nhấp vào kết quả đó. Sau đó, chọn một tag.

Dòng đầu tiên tải đúng tên bạn đã gõ. Bạn cũng có thể dán một tham chiếu đầy đủ, ví dụ `ghcr.io/owner/app:1.0`. Bảng hiện tiến độ. Khi tải xong, image có trong danh sách. `Esc` lùi lại một bước, rồi đóng bảng.

![Bảng Tải image của Podbag Desktop với kết quả cho nginx](gui-pull-vi.png)

## Tải từ registry khác

Nhấp vào nút registry ở bên phải ô tìm kiếm. Lúc đầu, nút hiện **Docker Hub**. Menu **Kéo từ** liệt kê GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry và nhiều registry khác. Gõ vào **Tìm kiếm** để tìm một registry. Với registry khác, chọn **Registry của tôi…** và gõ địa chỉ của nó.

Một số registry cần địa chỉ, ví dụ `contoso.azurecr.io`. Bảng hỏi địa chỉ một lần và nhớ nó.

![Menu Kéo từ liệt kê các registry](gui-registries-vi.png)

## Đăng nhập vào registry

Trong menu **Kéo từ**, nhấp vào **Đăng nhập** bên cạnh một registry. Nhập tên người dùng và mật khẩu hoặc token, rồi nhấp vào **Đăng nhập**. Một số registry đám mây đăng nhập bằng dòng lệnh riêng của chúng. Khi đó, bảng hiện lệnh để bạn chạy trong terminal, ví dụ `az acr login --name <registry-name>`.

## Nhập image từ Docker

Khi engine là podbag và máy có cài Docker, trang **Image** có nút **Nhập từ Docker**. Nút này liệt kê các image của Docker. Những image podbag đã có thì hiện **Đã có**. Đánh dấu các image bạn muốn và nhấp vào **Sao chép sang podbag**. Docker không thay đổi gì.

![Cửa sổ Nhập image từ Docker của Podbag Desktop](gui-import-vi.png)

## Chạy một image

**Chạy** trên dòng của một image mở biểu mẫu chạy container với image đó đã được điền sẵn. Xem [Chạy một container mới](../gui-containers/).

## Xem và xóa image

Nhấp vào một image để mở phần chi tiết. Phần chi tiết có năm tab.

- **Thông tin:** tag, dung lượng và các container đang dùng image.
- **Dữ liệu đầy đủ:** mọi thông tin engine có về image, ở dạng JSON.
- **Bảo mật:** **Quét ảnh** liệt kê các gói và các lỗ hổng đã biết. Tính năng này cần [Trivy](https://trivy.dev/).
- **Tệp:** từng tệp và dung lượng của nó. Nhấp vào một tệp để xem các image dùng chung tệp đó, lớp chứa tệp đó và lệnh build của lớp đó.
- **Các lớp:** chọn một lớp để xem các tệp mà lớp đó đã thêm hoặc sửa.

**Tệp** và **Các lớp** chỉ hiện khi engine hỗ trợ. podbag có hỗ trợ.

![Tab Tệp của image nginx:alpine trong Podbag Desktop](gui-image-files-vi.png)

**Xóa** xóa image. **Dọn dẹp** xóa tất cả image không có container nào dùng. Ứng dụng hỏi trước.

## Tiếp theo

[Volume và mạng](../gui-volumes-networks/).
