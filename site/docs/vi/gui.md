Dùng Podbag Desktop để quản lý container, image, volume, mạng và Kubernetes. Hướng dẫn này dùng Podbag 0.4.0.

![Danh sách container, engine và thanh bên trong Podbag Desktop](/home/desktop-vi-light.png)

## Cửa sổ và engine {#workspace}

- Mở trang từ thanh bên. Mỗi danh sách có ô tìm kiếm và nút làm mới. Dùng nút quay lại hoặc tiến tới để duyệt lịch sử. Nhấn `Command+K` trên macOS hoặc `Ctrl+K` trên Linux và Windows để vào ô tìm kiếm.
- Kéo cạnh thanh bên để đổi độ rộng. Bấm đúp vào cạnh để khôi phục độ rộng mặc định. Thu gọn hoặc mở rộng bằng nút trên thanh công cụ, `Control+Command+S` trên macOS hoặc `Ctrl+B` trên Linux và Windows.
- Trong **Cài đặt → Engine**, chọn Podbag, Docker, Podman, Kiri, Docker context hoặc socket. TUI dùng chung lựa chọn đã lưu. Thao tác khả dụng tùy thuộc engine.
- Từ khay hệ thống hoặc thanh menu trên macOS, mở cửa sổ và xem trạng thái engine cùng số container đang chạy. Khi đóng cửa sổ, ứng dụng ngừng hỏi engine. Chọn thoát để đóng hẳn ứng dụng. Thanh trạng thái hiển thị phiên bản, cập nhật và lệnh terminal. Mở Cài đặt bằng `Command+,` hoặc `Ctrl+,`.

## Chạy và quản lý container {#containers}

1. Mở **Container → Chạy một container**. Cũng có thể chọn nút chạy của một image trong **Image**.
2. Nhập tham chiếu như `nginx:alpine`. Thêm tên và cổng TCP hoặc UDP nếu cần. Nếu để trống cổng máy chủ, engine sẽ chọn.
3. Trong **Tùy chọn khác**, đặt biến môi trường, lệnh, chính sách khởi động lại hoặc xóa khi thoát. Gắn volume có tên hoặc đường dẫn tuyệt đối trên máy vào đường dẫn trong container. Chọn chỉ đọc nếu cần.
4. Chạy container. Ứng dụng tải image còn thiếu rồi mở chi tiết và nhật ký.

Từ danh sách, khởi động, dừng, khởi động lại hoặc xóa container. Trên engine hỗ trợ, có thể tạm dừng, tiếp tục, đổi tên, xem mức sử dụng và tiến trình. Trong chi tiết, xem nhật ký trực tiếp, cấu hình và cổng đã xuất bản. Mở trang web từ phần cổng. **Mở shell** chạy `sh` trong container. Kiểm tra engine và tài nguyên trước khi dọn dẹp hàng loạt.

## Image và registry {#images}

- Mở **Image → Tải image**. Dùng `Command+Shift+P` trên macOS hoặc `Ctrl+Shift+P` trên Linux và Windows. Nếu engine hỗ trợ tìm kiếm Docker Hub, chọn kết quả và tag. Cũng có thể nhập tham chiếu đầy đủ như `ghcr.io/owner/app:1` hoặc chọn registry đã định sẵn.
- Chọn **Đăng nhập** rồi nhập tài khoản và mật khẩu hoặc token. Với ECR, Google Artifact Registry và ACR, dùng lệnh đăng nhập được hiển thị. Với registry riêng, nhập máy chủ và cổng nếu cần.
- Khi Podbag là engine hiện tại, chọn **Nhập từ Docker** để sao chép image có tag từ Docker cục bộ.
- Mở image để xem chi tiết, kích thước và trạng thái nén. Chạy container từ image hoặc xóa image. Thiết lập nén tự động trong **Cài đặt → Engine**.
- Cài Trivy rồi chọn **Bảo mật → Quét ảnh** trong chi tiết image để xem gói và lỗ hổng. Lần quét đầu tiên và lúc cập nhật cơ sở dữ liệu cần mạng. [Chi tiết quét image](/docs/reference/#image-security-analysis)

## Volume và mạng {#storage}

- Mở **Volume → Tạo ổ đĩa** rồi nhập tên. Mở volume để kiểm tra hoặc xóa. Kiểm tra container nào đang dùng volume trước khi xóa.
- Trong **Mạng**, xem tên, trình điều khiển và kết nối. Có thể xóa mạng không dùng.
- Trong **Cài đặt → Mạng**, thay đổi bridge mặc định và DNS tích hợp của engine Podbag. [Cấu hình mạng](/docs/reference/#desktop-network-settings)

## Kubernetes và di chuyển {#kubernetes}

Cài `kubectl` trên máy. Trong **Kubernetes**, chọn context và namespace, rồi xem Pod, Service, Deployment và PVC. Mở tài nguyên để xem JSON. OpenShift còn hiển thị Route.

Cài `kind`, `kubectl` và Docker CLI để tạo **Cụm cục bộ**. Đặt lại hoặc xóa cụm sẽ xóa các ứng dụng đang chạy và dữ liệu trong cụm. [Điều kiện theo nền tảng](/docs/reference/#local-development-cluster)

Trong **Di chuyển**, chọn engine hoặc Kubernetes. Chọn nguồn, tài nguyên và đích. Sau khi sao chép, kiểm tra kết quả xác minh đích. Giữa các engine có thể sao chép image, volume và container đã dừng. Giữa các cụm có thể sao chép Pod độc lập, Service, Deployment và PVC kiểu hệ thống tệp. Kiểm tra đích có tài nguyên trùng tên hay chưa. [Giới hạn di chuyển](/docs/reference/#migrate-between-engines-or-kubernetes-clusters)

## Training, mô hình và tiện ích mở rộng {#tools}

- Trong **Training**, chọn bài thực hành. Container và volume của bài nằm trong không gian riêng. Làm từng bước rồi kiểm tra kết quả. [Thực hành trên Desktop](/training/gui/)
- Để dùng **Mô hình**, cài Ollama rồi chọn **Khởi động trình chạy**. Nhập tên mô hình và tải xuống. Dùng biểu mẫu để tạo văn bản. Dỡ mô hình để giải phóng bộ nhớ. Dừng trình chạy sẽ kết thúc công việc đang chạy. [Mô hình cục bộ](/docs/reference/#local-models)
- Vào **Tiện ích mở rộng → Cài tệp kê khai** và chọn tệp JSON của Podbag. Có thể bật, tắt hoặc xóa tiện ích đã cài. Tiện ích cần quyền riêng để hiện số lượng tài nguyên engine. [Ví dụ tệp kê khai](/docs/reference/#desktop-extensions)

## Cài đặt, cập nhật và Docker CLI {#settings}

| Cài đặt | Thao tác |
|---|---|
| Giao diện và ngôn ngữ | Chọn sáng, tối hoặc theo hệ thống. Đổi ngôn ngữ hiển thị. |
| Khởi động và thông báo | Mở ứng dụng khi đăng nhập. Hiện hoặc ẩn thông báo thường. Lỗi luôn hiển thị. |
| Cấu hình engine | Đọc và sửa `config.toml` cục bộ. Xác thực bản nháp hoặc xác thực rồi lưu. |
| Proxy registry | Thiết lập nơi chuyển tiếp yêu cầu registry. [Chi tiết proxy](/docs/reference/#registry-proxies) |
| Linux VM | Trên macOS, chạy, dừng, khởi động lại VM và đặt CPU, bộ nhớ, thời gian chờ, thư mục chia sẻ và đĩa. Trên Windows, xem, chạy hoặc dừng WSL. [Chi tiết VM](/docs/reference/#macos) |
| Thư mục đồng bộ | Trên macOS, đồng bộ thư mục giữa máy và VM. Thêm thư mục hoặc đồng bộ ngay. [Chi tiết đồng bộ](/docs/reference/#synchronized-shares) |
| Giới thiệu và cập nhật | Xem phiên bản ứng dụng và CLI. Có thể cập nhật từ Cài đặt nếu đã cài ứng dụng bằng gói phát hành. |
| Lệnh terminal | Dùng `podbag` đi kèm trong terminal. Xem đường dẫn của CLI được cài riêng. |
| Lệnh Docker | Đổi đích của `docker` sang Podbag hoặc khôi phục context cũ từ thanh trạng thái hoặc Cài đặt. Shell có `DOCKER_HOST` tiếp tục dùng địa chỉ đã đặt. |

Tìm cài đặt theo tên hoặc từ khóa liên quan. Nếu thao tác thất bại, đọc lỗi và kiểm tra trạng thái engine hiện tại.
