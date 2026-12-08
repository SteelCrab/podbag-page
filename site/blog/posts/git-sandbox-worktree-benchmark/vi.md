---
title: "Mười nhánh Git dùng chung một bản của mỗi tệp giống nhau"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [git, sandboxes, storage]
summary: "Với mười nhánh, mỗi nhánh 300 MiB, dung lượng đĩa tăng thêm giảm từ 3.001,71 xuống 442,20 MiB. Lần chuẩn bị đầu mất thêm 13,11 giây."
image: benchmark.png
image_alt: "Đĩa, bộ nhớ tệp và thời gian chuẩn bị"
draft: false
---

PODBAG lưu một bản duy nhất cho các tệp giống nhau trong nhiều ảnh container. Chúng tôi thử cho mười tác vụ làm việc trên các nhánh khác nhau để xem chúng có thể giữ riêng phần sửa đổi mà vẫn dùng chung dữ liệu trên đĩa và trong bộ nhớ hay không.

## Cách các nhánh dùng chung tệp {#architecture}

Với Docker, mỗi nhánh có một cây làm việc Git được gắn vào một container. Với PODBAG, mỗi sandbox dùng một bản chụp chỉ đọc tại commit của nhánh. Tệp có cùng nội dung và chế độ Git dùng chung một bản. Mỗi sandbox ghi thay đổi vào lớp riêng.

![Mười cây làm việc và mười bản chụp dùng chung tệp](architecture.png)

## Kết quả với mười nhánh {#results}

Mỗi nhánh có 285 MiB tệp chung và 15 MiB tệp riêng. Mười cây làm việc lưu 3.000 MiB dữ liệu tệp. Các bản chụp lưu 285 MiB chung và tổng cộng 150 MiB riêng, tức 435 MiB.

| Chỉ số | Docker + Git worktree | PODBAG |
| --- | ---: | ---: |
| Đĩa tăng thêm kể cả siêu dữ liệu (MiB) | {{n:3001.71}} | {{n:442.20}} |
| Bộ nhớ của tệp đã đọc, PSS (MiB) | {{n:3000.0}} | {{n:434.8}} |
| Chuẩn bị lần đầu (giây) | {{n:4.83}} | {{n:17.94}} |
| Tạo lại các nhánh cũ (giây) | {{n:6.79}} | {{n:0.05}} |

Dung lượng đĩa tăng thêm giảm 85,3%. Bộ nhớ dành cho các tệp đã đọc giảm 85,5%. Chúng tôi chỉ cộng PSS của các vùng ánh xạ tệp do Git theo dõi. PSS chia đều mỗi trang nhớ dùng chung cho các tiến trình ánh xạ trang đó.

Kho mã và ảnh chạy được nạp trước trên cùng một máy ảo Linux ARM64 với 4 vCPU, 6 GiB RAM và ext4. Chúng tôi đo một lần đầu và một lần lặp lại với Docker 29.5.2 và bản phát triển dựa trên PODBAG 0.5.2. Trước lần lặp, chúng tôi xóa cây làm việc và sandbox, đồng thời giữ bộ nhớ đệm bản chụp.

![Đĩa, bộ nhớ tệp và thời gian chuẩn bị](benchmark.png)

Trong thử nghiệm riêng với 8 MiB, mười tác vụ mô hình dùng tổng cộng 903 token đầu vào và 163 token đầu ra ở cả hai cấu hình.

## Chọn nhánh và xuất thay đổi {#workflow}

Trong Desktop, mở Git sandboxes, dùng Browse để chọn kho mã rồi tìm nhánh. Trong terminal, chạy `podbag tui` từ kho mã và nhấn W. Ảnh Desktop dùng dữ liệu minh họa. Ảnh TUI và CLI được chụp khi chạy trên Linux.

![Danh sách sandbox trong Desktop](desktop.png)

![Tìm nhánh trong Desktop](desktop-branches.png)

![Chọn nhánh trong TUI](tui.png)

CLI có thể tạo sandbox từ commit hiện tại. Sau khi sửa, hãy kiểm tra bản vá đã xuất trên commit gốc. Cả 20 bản vá trong phép đo đều vượt qua bước này.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

![Phiên CLI](cli.png)

[Dữ liệu đo gốc (JSON)](measurements.json) · [Đề xuất tích hợp tính năng](https://github.com/SteelCrab/podbag/pull/320)
