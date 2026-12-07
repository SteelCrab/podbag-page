---
title: "Hai bản phát hành dùng chung một tệp JAR. Trên đĩa có mấy bản sao?"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [Spring PetClinic, Docker, Podman, Podbag]
summary: "Chúng tôi triển khai hai phiên bản của tám dịch vụ Spring PetClinic. Video dài 1 phút 42 giây cho thấy Docker, Podman và Podbag lưu cùng một thư viện Java như thế nào."
image: /images/petclinic-intro-vi.jpg
image_alt: "Phát video so sánh Spring PetClinic với lời thuyết minh tiếng Anh và phụ đề tiếng Việt"
---

Dịch vụ khách hàng và dịch vụ quản lý lượt khám đều đọc `spring-core-6.2.1.jar`. Khi chúng tôi dựng lại các image cho lần phát hành thứ hai, các lớp image thay đổi nhưng nội dung thư viện vẫn giữ nguyên. Vậy trên đĩa có mấy bản sao?

[![Phát video so sánh Spring PetClinic với lời thuyết minh tiếng Anh và phụ đề tiếng Việt](/images/petclinic-intro-vi.jpg)](/media/petclinic-intro-vi.mp4)

## Vì sao dung lượng đĩa khác nhau?

Trong phép thử trên Linux này, Docker dùng 2.970 MiB để lưu cả hai bản phát hành, Podman dùng 1.783 MiB, còn Podbag dùng 903 MiB với composefs. Podbag chỉ lưu một bản cho các tệp có cùng nội dung dù chúng thuộc các lớp khác nhau. Khi hai dịch vụ đọc cùng một phần của tệp JAR, Linux cũng có thể dùng lại cùng một trang đã lưu trong bộ nhớ đệm.

Từ 0:43, video so sánh dung lượng đĩa. Từ 0:58, video cho thấy các tiến trình của engine dùng bao nhiêu bộ nhớ khi chạy 100 container. Từ 1:10, bạn có thể theo dõi cách hai dịch vụ đọc tệp JAR.

[Xem môi trường thử nghiệm và kết quả đo](https://github.com/SteelCrab/podbag/blob/931804aa3e911cce12b0328d7c26d29c7f854f84/docs/benchmarks-msa.md#results)
