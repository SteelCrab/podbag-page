---
title: "Kind không cần containerd: 30 pod trong 444 MiB với Podbag"
date: 2026-12-02
author: steelcrab
categories: [engineering, benchmarks]
tags: [kind, kubernetes, k3s, cri, containerd]
summary: "Chúng tôi để Podbag chạy các pod của một cụm Kind thay cho containerd của nút. Một nút có 30 pod dùng 444 MiB thay vì 749 MiB. Sau đó, chúng tôi chạy bài kiểm tra tương thích Kubernetes, 1.000 pod và 8 giờ gây lỗi."
image: card-vi.png
image_alt: "Kind không cần containerd: 30 pod trong 444 MiB với Podbag"
draft: false
---

Một nút Kind là một container. Bên trong nó, containerd chạy các pod. Podbag có máy chủ CRI riêng, `podbag cri serve`. CRI là giao diện mà kubelet dùng để khởi động pod. Vì vậy, chúng tôi đặt một câu hỏi: điều gì xảy ra khi Podbag chạy các pod của một nút Kind?

Trước tiên, chúng tôi đo bộ nhớ. Sau đó, chúng tôi kiểm tra xem kết quả có đáng tin không. Lựa chọn này giờ là một cài đặt thử nghiệm trên nhánh main của podbag, và sẽ có trong bản phát hành tiếp theo.

## Điều gì thay đổi trong nút

- **Với containerd**: kubelet gọi containerd. Mỗi pod có một tiến trình shim và một tiến trình pause, rồi đến ứng dụng của nó.
- **Với Podbag**: kubelet gọi `podbag cri serve`. Mỗi pod chỉ có ứng dụng của nó. Một tiến trình nhỏ theo dõi tất cả container của nút.

Vì vậy, mỗi pod thêm 3 tiến trình vào một nút dùng containerd, và 1 tiến trình khi dùng Podbag.

## Bộ nhớ trong một cụm Kind

Máy ảo Linux trên laptop · Ubuntu 26.04 · ARM64 · 4 CPU · 3.8 GiB · kind v0.33.0 · `kindest/node` v1.35.8 · podbag 0.4.1 · pod: `busybox:1.36` chạy `sleep`

Ở cả hai cột, Podbag chạy các nút Kind. Chỉ runtime bên trong các nút thay đổi. Chúng tôi tạo một cụm và thêm pod theo từng bước 10 pod. Mỗi giá trị là bộ nhớ mà hệ thống giữ cho cụm, lấy trung vị của 3 lượt đo.

| Cụm | containerd trong các nút | Podbag trong các nút |
|---|---:|---:|
| 1 nút, không có pod | {{n:492.8}} MiB | {{n:386.8}} MiB |
| 1 nút, 30 pod | {{n:748.7}} MiB | {{n:444.2}} MiB |
| 3 nút, không có pod | {{n:711.4}} MiB | {{n:526.9}} MiB |
| 3 nút, 30 pod | {{n:970.8}} MiB | {{n:584.6}} MiB |
| Mỗi pod thêm vào | {{n:8.5}} MiB | {{n:1.9}} MiB |
| Mỗi nút worker thêm vào | {{n:109}} MiB | {{n:70}} MiB |

Với 30 pod trên một nút, cụm giữ ít hơn {{n:304.5}} MiB. Phần lớn mức giảm này đến từ các pod: mỗi pod tốn {{n:1.9}} MiB thay vì {{n:8.5}} MiB.

## Có đáng tin không?

Một con số nhỏ là chưa đủ. Runtime phải chạy đúng, và phải chạy đúng trong nhiều giờ. Vì vậy, chúng tôi dựng hai cụm k3s trên AWS, mỗi cụm bốn nút. Một cụm chạy pod bằng containerd của k3s. Cụm kia chạy pod bằng `podbag cri serve`. Máy và phiên bản k3s giống nhau.

8 × m7i-flex.large · x86_64 · 2 vCPU · 8 GiB · Ubuntu 26.04.1 LTS · Linux 7.0.0-1018-aws · k3s v1.37.2+k3s1 · containerd 2.3.7-k3s1 · Podbag: các bản build của nhánh main ngày 2026-12-01, tất cả đều ở [18aeb37](https://github.com/SteelCrab/podbag/commit/18aeb37cfd7baf673e0ffea88fff52e0ffa0dcbf)

### Kiểm tra tương thích và ứng dụng thực tế

- **Kiểm tra tương thích Kubernetes**: Podbag qua 461 trên 462 bài kiểm tra. Bài duy nhất không qua là bài kiểm tra API server, và nó cũng không qua trên cụm containerd.
- **Xác thực CRI** (critest v1.37.0): 117 bài kiểm tra qua và không bài nào lỗi.
- **Ứng dụng thực tế**: cả 13 trên 13 bước kiểm tra đều qua. Chúng gồm một lần triển khai web, Redis, PostgreSQL với một volume giữ nguyên dữ liệu sau khi pod khởi động lại, ConfigMap, Secret, DNS của Service, một Job gồm 20 pod, log, một CronJob và port-forward. Một lần cập nhật cuốn chiếu khi có tải làm lỗi 0 trên 532 yêu cầu.

### 300 pod, rồi {{n:1000}} pod

Chúng tôi khởi động 300 pod trên bốn nút rồi xoá chúng. Sau đó, một Job chạy {{n:1000}} pod ngắn, mỗi lần 25 pod. "Runtime" trong bảng dưới là các tiến trình của container runtime trên một nút. PSS là bộ nhớ mà một tiến trình giữ, trong đó các trang dùng chung chỉ được tính một lần.

| Phép đo | containerd | Podbag |
|---|---:|---:|
| 300 pod sẵn sàng | {{n:21}} s | {{n:15}} s |
| Xoá xong 300 pod | {{n:15}} s | {{n:14}} s |
| Xong {{n:1000}} pod ngắn | {{n:138}} s | {{n:105}} s |
| Tiến trình runtime mỗi nút, 0 → 75 pod | 3–9 → 153–159 | 2 → 2 |
| Bộ nhớ runtime mỗi nút (PSS), 0 → 75 pod | 135–149 → 575–596 MiB | {{n:6.8}}–{{n:9.7}} → {{n:6.8}}–{{n:9.7}} MiB |
| Tệp đang mở của runtime mỗi nút, 0 → 75 pod | 61–181 → {{n:3012}}–{{n:3126}} | 22–37 → 402–407 |

Cả {{n:1000}} pod đều thành công trên hai cụm. Sau phép thử, Podbag không để lại gì: cgroup, mount, network namespace và tệp đang mở đều như trước.

### Tám giờ với lỗi

Mỗi cụm phục vụ yêu cầu HTTP qua một Service và ghi các dòng vào PostgreSQL trong 8 giờ. Cứ 5 phút, một script tạo một lỗi trên một nút, tổng cộng 93 lần: dừng cưỡng bức một tiến trình máy chủ web (23), dừng cưỡng bức runtime (16), khởi động lại kubelet (16), dừng cưỡng bức các tiến trình theo dõi container (16), cắt nút khỏi máy chủ trong 30 giây (15) và khởi động lại nút (7).

| Phép đo | containerd | Podbag |
|---|---:|---:|
| Yêu cầu đã gửi | {{n:133440}} | {{n:132857}} |
| Yêu cầu bị lỗi | {{n:0.27}}% | {{n:0.26}}% |
| Lần ghi cơ sở dữ liệu bị lỗi | 27 trên {{n:2831}} | 19 trên {{n:2832}} |
| Bộ nhớ runtime mỗi nút (PSS) | 132–193 MiB | {{n:7}}–{{n:9.5}} MiB |
| Tệp đang mở của runtime mỗi nút | 60–181 | 27–32 |

Cuối cùng, cả bốn nút đều sẵn sàng và mọi pod đều đang chạy. Mọi lần ghi cơ sở dữ liệu đã nhận được phản hồi đều có trong bảng. Bộ nhớ và số tệp đang mở của Podbag không tăng trong 8 giờ.

## Cách dùng

Lựa chọn này còn ở mức thử nghiệm, và containerd vẫn là mặc định.

```sh
podbag kube create --runtime podbag
kubectl get nodes -o wide      # CONTAINER-RUNTIME hiển thị podbag://
```

- Trong Podbag Desktop và trong TUI, chọn **Podbag (thử nghiệm)** ở mục **Runtime của pod** khi tạo cụm cục bộ.
- Tính năng cần máy ảo Podbag trên macOS, hoặc engine Podbag chạy với quyền root trên Linux.
- Các nút dùng image nút Kind gốc. Podbag gắn bốn tệp nhỏ vào mỗi nút, nên không cần build image nút nào.
- Lựa chọn vẫn được giữ sau khi đặt lại.

[Thay đổi trên GitHub](https://github.com/SteelCrab/podbag/pull/252) · [Kind](https://kind.sigs.k8s.io/) · [k3s](https://k3s.io/) · [critest](https://github.com/kubernetes-sigs/cri-tools) · [Kiểm tra tương thích Kubernetes](https://github.com/cncf/k8s-conformance)
