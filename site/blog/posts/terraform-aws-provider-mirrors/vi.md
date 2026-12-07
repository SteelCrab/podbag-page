---
title: "Ba mirror Terraform dùng chung một tệp AWS provider"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "Ba dự án triển khai Fargate tại Seoul và Tokyo. Liên kết cứng tiết kiệm 657.11 MiB đĩa trên máy chạy Terraform. Chúng tôi cũng đo với ổ Docker."
image: architecture.png
image_alt: "Các VPC tại Seoul và Tokyo trong AWS cùng bộ chạy Terraform và volume provider bên ngoài AWS."
draft: false
---

PODBAG quản lý từng tệp trong image container. Khi nhiều image chứa các tệp giống hệt nhau, kho image có thể chỉ lưu một bản. Chúng tôi muốn biết liệu cách này có ích khi vận hành Terraform hay không.

Hai dự án triển khai ở Seoul và Tokyo vẫn có thể dùng cùng tệp thực thi của AWS provider nếu nền tảng chạy Terraform và phiên bản provider giống nhau. Điều gì xảy ra nếu mỗi dự án giữ đường dẫn mirror riêng nhưng các đường dẫn cùng trỏ đến một tệp? Chúng tôi kỳ vọng tiết kiệm dung lượng đĩa và cho phép hệ điều hành dùng lại các trang tệp đã nằm trong RAM. Để kiểm tra, chúng tôi đo riêng dung lượng đĩa, các trang tệp thường trú và bộ nhớ tiến trình Terraform trên ba dự án.

## Đo lại với dịch vụ Fargate trong mạng riêng {#fargate}

Mỗi dự án có một VPC trải trên hai vùng sẵn sàng. ALB công khai chỉ cho phép địa chỉ /32 của máy thử. Hai tác vụ riêng lấy cùng một ảnh theo digest từ ECR của khu vực. ECR và Logs dùng điểm cuối giao diện. Các lớp ảnh đi qua điểm cuối cổng S3.

![Đo lại với dịch vụ Fargate trong mạng riêng](fargate.svg)

| Phương thức | Đĩa · MiB | Bộ nhớ đệm · MiB | RSS lập kế hoạch hoặc truy vấn · MiB | HTTP sẵn sàng · giây | Xóa · giây |
| --- | ---: | ---: | ---: | ---: | ---: |
| AWS CLI | — | — | {{n:87.59}} | {{n:54.79}} | {{n:240.04}} |
| Terraform CLI | {{n:1166.39}} | {{n:100.75}} | {{n:440.98}} | {{n:54.98}} | {{n:233.56}} |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:446.57}} | {{n:54.96}} | {{n:243.59}} |
| PODBAG | {{n:985.76}} | {{n:985.69}} | {{n:442.62}} | {{n:60.80}} | {{n:233.49}} |
| PODBAG + links | {{n:328.65}} | {{n:328.56}} | {{n:463.48}} | {{n:60.41}} | {{n:234.04}} |

Đĩa và bộ nhớ đệm là tổng của ba thư mục. Các cột còn lại là trung vị của ba lần chạy, mỗi dự án một lần. AWS CLI truy vấn ECS trực tiếp. Terraform dùng trạng thái hạ tầng đã lưu. macOS giữ bộ nhớ đệm hiện có.

Liên kết cứng tiết kiệm {{n:657.11}} MiB ({{n:66.66}}%) đĩa và {{n:657.12}} MiB trang tệp trong RAM so với PODBAG thông thường. Ba lần khởi tạo ngoại tuyến trên ổ Docker với cùng cách liên kết dùng {{n:328.64}} MiB đĩa và {{n:328.56}} MiB bộ nhớ đệm.

Cả 15 lần đều vượt qua kiểm tra HTTP 200 của ALB và kiểm tra nội dung bên trong tác vụ, có hai đích khỏe và hai tác vụ đúng digest. Mỗi tác vụ được cấp 512 MiB. RSS của tiến trình ứng dụng là {{n:0.39}}–{{n:0.43}} MiB.

Mạng và ALB được giữ giữa các lần chạy. Sau khi dọn dẹp, số tài nguyên thử nghiệm còn lại trong các nhóm đã kiểm tra ở cả hai khu vực là 0. Khi kiểm tra, 6 phiên bản định nghĩa tác vụ đã ngừng sử dụng còn ở trạng thái DELETE_IN_PROGRESS.

[Hạ tầng](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/README.md) · [Số liệu gốc](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/measurements.json) · [AWS ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html) · [ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/delete-task-definition-v2.html)

## Thử nghiệm ban đầu với VPC và nhóm bảo mật

Môi trường phát triển tại Seoul, sản xuất tại Seoul và sản xuất tại Tokyo có ba mô-đun gốc riêng. Mỗi mô-đun tạo một VPC và một nhóm bảo mật ứng dụng không có quy tắc vào hoặc ra. Bên ngoài AWS, cả ba dùng cùng một image Terraform chính thức. Công cụ xuất bản xác minh gói bằng tệp khóa, băm từng tệp và tạo liên kết cứng trong các mirror. Mỗi dự án gắn volume chỉ đọc.

![Các VPC tại Seoul và Tokyo trong AWS cùng bộ chạy Terraform và volume provider bên ngoài AWS.](architecture.svg)

## Đĩa, bộ nhớ đệm tệp và bộ nhớ tiến trình

Trên Apple M5, Docker và PODBAG dùng hai máy ảo Linux ARM64, mỗi máy có 5 vCPU và 6 GiB. Phiên bản là Terraform 1.10.0 và AWS provider 5.0.0. Sau khi loại riêng các tệp thử nghiệm khỏi bộ nhớ đệm, chúng tôi khởi tạo lần lượt ba mô-đun và đếm trang thường trú theo inode. Với bản sao, bộ nhớ đệm tăng từ 328.56 lên 657.12 rồi 985.69 MiB. Với liên kết cứng, giá trị giữ ở 328.56 MiB.

| Mirror Linux | Đĩa · MiB | Bộ nhớ đệm · MiB | RSS đỉnh của plan · MiB |
| --- | ---: | ---: | ---: |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:401.11}} |
| PODBAG | {{n:985.77}} | {{n:985.69}} | {{n:434.85}} |
| PODBAG · hard links | {{n:328.64}} | {{n:328.56}} | {{n:432.81}} |

RSS là trung vị của ba giá trị đỉnh quan sát được trên cây tiến trình. RSS và bộ nhớ đệm có thể trùng nhau. Lệnh plan vẫn cần khoảng 433 MiB với liên kết cứng. Nếu không cần đường dẫn riêng, một mirror dùng chung cũng chỉ lưu một bản. Volume Docker cũng có thể dùng liên kết cứng trên hệ thống tệp phù hợp.

Trên macOS, ba mirror Terraform chiếm 1.166,39 MiB và trung vị RSS đỉnh của plan là 399,97 MiB. Các tệp đã nằm trong bộ nhớ sau khi sao chép. AWS CLI không dùng Terraform provider. Bộ cài chiếm 199,64 MiB. Sau các truy vấn VPC chỉ đọc, 31,94 MiB tệp còn thường trú và trung vị RSS đỉnh của các truy vấn là 127,48 MiB.

## Tạo và xóa trên AWS

Mỗi phương pháp tạo rồi xóa một VPC và một nhóm bảo mật cho mỗi mô-đun. Bảng cộng ba lượt chạy, mỗi mô-đun một lượt. Terraform gồm init, plan, apply và destroy. AWS CLI đo các lệnh tạo và xóa trực tiếp. Thời gian tải xuống và truy vấn xác minh được tính riêng.

| Phương pháp | Tạo · giây | Xóa · giây | Tổng · giây |
| --- | ---: | ---: | ---: |
| AWS CLI | {{n:10.23}} | {{n:5.73}} | {{n:15.96}} |
| Terraform CLI | {{n:13.46}} | {{n:13.94}} | {{n:39.24}} |
| Docker | {{n:13.20}} | {{n:13.34}} | {{n:32.20}} |
| PODBAG | {{n:12.75}} | {{n:12.62}} | {{n:29.76}} |
| PODBAG · hard links | {{n:14.05}} | {{n:13.65}} | {{n:32.41}} |

Đã xóa toàn bộ 15 VPC và 15 nhóm bảo mật ứng dụng. Khi kiểm tra cả hai vùng, số bảng định tuyến, ACL mạng, nhóm bảo mật và giao diện mạng còn lại cho các VPC này đều bằng 0.

## Chạy ví dụ

Bắt đầu với kiểm tra ngoại tuyến. Ví dụ dành cho nhóm dùng khóa trạng thái S3 riêng, khóa đồng thời, mã hóa KMS, kiểm tra tài khoản và thông tin xác thực vai trò ngắn hạn. Phép đo thực tế dùng trạng thái cục bộ, không bao gồm độ trễ của backend S3.

```sh
cd dev/bench/terraform-aws
export TF_MIRROR_VOLUME=tf-aws-example
./prepare.sh "$TF_MIRROR_VOLUME"
podbag run --rm --network none -v "$PWD:/lab:ro" -v "$TF_MIRROR_VOLUME:/store:ro" \
  --entrypoint /bin/sh docker.io/hashicorp/terraform:1.10.0 /lab/tests/offline.sh
```

[Ví dụ và hướng dẫn](https://github.com/SteelCrab/podbag/tree/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws) · [Dữ liệu gốc](https://github.com/SteelCrab/podbag/blob/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws/measurements.json) · [Hướng dẫn bảo mật AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/terraform-aws-provider-best-practices/security.html) · [Biểu tượng kiến trúc AWS](https://aws.amazon.com/architecture/icons/)
