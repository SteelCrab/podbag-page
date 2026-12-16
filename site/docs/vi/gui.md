Dùng Podbag Desktop để quản lý container, image, volume, mạng, sandbox Git, dự án Terraform và Kubernetes. Hướng dẫn này dùng Podbag 0.6.1.

![Danh sách container, engine và thanh bên trong Podbag Desktop](/home/desktop-vi-light.png)

## Cửa sổ và engine {#workspace}

- Mở trang từ thanh bên. Mỗi danh sách có ô tìm kiếm và nút làm mới. Dùng nút quay lại hoặc tiến tới để duyệt lịch sử. Nhấn `Command+K` trên macOS hoặc `Ctrl+K` trên Linux và Windows để vào ô tìm kiếm.
- Kéo cạnh thanh bên để đổi độ rộng. Bấm đúp vào cạnh để khôi phục độ rộng mặc định. Thu gọn hoặc mở rộng bằng nút trên thanh công cụ, `Control+Command+S` trên macOS hoặc `Ctrl+B` trên Linux và Windows.
- Trong **Cài đặt → Engine**, chọn Podbag, Docker, Podman, Kiri, Docker context hoặc socket. TUI dùng chung lựa chọn đã lưu. Thao tác khả dụng tùy thuộc engine.
- Từ khay hệ thống hoặc thanh menu trên macOS, mở cửa sổ và xem trạng thái engine cùng số container đang chạy. Trên macOS, mục này cũng bật hoặc tắt VM. Khi đóng cửa sổ, ứng dụng ngừng hỏi engine. Chọn thoát để đóng hẳn ứng dụng. Thanh trạng thái hiển thị phiên bản, cập nhật và lệnh terminal. Mở Cài đặt bằng `Command+,` hoặc `Ctrl+,`.
- Trên macOS, VM tự tắt khi nhàn rỗi. Khi đó, thanh bên, khay hệ thống và thanh trạng thái hiển thị **Chế độ ngủ**. Lệnh container tiếp theo sẽ bật lại VM. Bạn cũng có thể chọn **Bật VM**.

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
- **Image** hiển thị mỗi image một lần. Tên repository và tag nằm ở hai cột riêng. Tìm kiếm khớp với tên, tag, ID image và digest.
- Mở image để xem chi tiết, kích thước và trạng thái nén. Chạy container từ image hoặc xóa image. Thiết lập nén tự động trong **Cài đặt → Engine**.
- Với Podbag, mở một image rồi chọn **Tệp**. Chọn một tệp để xem kích thước, các image dùng chung tệp đó và lớp đã thêm tệp. Chọn **Các lớp** để xem mỗi lớp đã thêm hoặc sửa những tệp nào.
- Cài Trivy rồi chọn **Bảo mật → Quét ảnh** trong chi tiết image để xem gói và lỗ hổng. Lần quét đầu tiên và lúc cập nhật cơ sở dữ liệu cần mạng. [Chi tiết quét image](/docs/reference/#image-security-analysis)

## Volume và mạng {#storage}

- Mở **Volume → Tạo ổ đĩa** rồi nhập tên. Mở volume để kiểm tra hoặc xóa. Kiểm tra container nào đang dùng volume trước khi xóa.
- Trong **Mạng**, xem tên, trình điều khiển và kết nối. Có thể xóa mạng không dùng.
- Trong **Cài đặt → Mạng**, thay đổi bridge mặc định và DNS tích hợp của engine Podbag. [Cấu hình mạng](/docs/reference/#desktop-network-settings)

## Sandbox Git và Terraform {#projects}

Chọn engine Podbag cục bộ để dùng các trang này.

1. Mở **Sandbox Git** rồi chọn **Sandbox mới**. Chọn một kho cục bộ bằng **Duyệt…** rồi chọn nhánh, hoặc nhập commit hay tham chiếu Git khác. Dùng **Tùy chọn** để đặt tên không gian làm việc hoặc image runtime. Sau đó chọn **Tạo sandbox**. Với kho chưa có commit, chọn **Tạo commit đầu và sandbox**.
2. Chọn một không gian làm việc để mở shell trong `/workspace`, đổi tên hoặc chọn **Lưu bản vá Git** để xuất các thay đổi. Các không gian làm việc từ cùng một commit chỉ lưu tệp giống nhau một lần. Mỗi không gian làm việc giữ thay đổi riêng. **Hướng dẫn nhanh** hiển thị lại các bước.
3. Để kết nối tác nhân lập trình, chọn một không gian làm việc rồi chọn **Sao chép cấu hình MCP**. Để tác nhân tạo không gian làm việc trong một kho, chọn **Sao chép cấu hình MCP của kho** trong **Sandbox mới**. Dán mục này vào phần cấu hình máy chủ MCP của tác nhân rồi tải lại cấu hình. [Chi tiết sandbox Git](/docs/reference/#sandboxes-from-git-commits)

Mở **Terraform** để chạy `init`, `validate` hoặc `plan` trong một dự án. Nhập đường dẫn tuyệt đối của thư mục dự án và phiên bản trình cung cấp AWS. Các dự án cùng phiên bản dùng chung một bản sao trình cung cấp cục bộ chỉ đọc. Sau `init`, một thẻ so sánh tổng kích thước tệp của dự án với dung lượng đĩa mà bản sao dùng. Để trống phiên bản để dùng cách cài trình cung cấp thông thường của dự án. [Chi tiết Terraform](/docs/reference/#terraform-projects)

## Kubernetes và di chuyển {#kubernetes}

1. Cài `kubectl` trên máy. Mở **Kubernetes** để xem **Cụm**: cụm cục bộ và các context trong kubeconfig. **Trạng thái** hiển thị **Đã kết nối** hoặc **Không kết nối được**.
2. Chọn một cụm và namespace, rồi xem Pod, Service, Deployment hoặc PVC. Mở tài nguyên để xem JSON. OpenShift còn hiển thị Route. Chọn **Kubernetes** ở thanh bên để quay lại danh sách cụm.
3. Chọn **Thêm cụm** để mở **Cài đặt Kubernetes cục bộ**. Các gói Desktop có sẵn Kind. Trên macOS, cài thêm Docker CLI. Chọn engine, phiên bản Kubernetes và số nút, rồi chọn **Tạo cụm**. Bạn có thể đóng hộp thoại trong khi cụm đang được tạo. [Điều kiện theo nền tảng](/docs/reference/#local-development-cluster)
4. Khi đã có cụm cục bộ, nút này có tên **Quản lý cụm cục bộ**. Đặt lại hoặc xóa cụm sẽ xóa các ứng dụng đang chạy và dữ liệu trong cụm.

Trong **Runtime của pod**, containerd là mặc định. **Podbag (thử nghiệm)** để Podbag chạy pod bằng `podbag cri serve`. Tùy chọn này cần VM Podbag trên macOS hoặc engine Podbag chạy bằng root trên Linux. Mỗi lần tạo sẽ tải các image hệ thống (khoảng 560 MB).

Trong **Di chuyển**, chọn engine hoặc Kubernetes. Chọn nguồn, tài nguyên và đích. Sau khi sao chép, kiểm tra kết quả xác minh đích. Giữa các engine có thể sao chép image, volume và container đã dừng. Giữa các cụm có thể sao chép Pod độc lập, Service, Deployment và PVC kiểu hệ thống tệp. Kiểm tra đích có tài nguyên trùng tên hay chưa. [Giới hạn di chuyển](/docs/reference/#migrate-between-engines-or-kubernetes-clusters)

## Training, mô hình và tiện ích mở rộng {#tools}

- Trong **Training**, chọn bài thực hành. Container và volume của bài nằm trong không gian riêng. Làm từng bước rồi kiểm tra kết quả. [Thực hành trên Desktop](/training/gui/)
- Tìm trong **Training** theo tiêu đề mô-đun, tên bước hoặc lệnh như `podbag logs`. Khi một phiên thực hành đang chạy, thanh bên hiển thị **Đang thực hiện** bên cạnh **Training**. **Container thực hành** và **Volume thực hành** nằm bên dưới mục này.
- Để dùng **Mô hình**, cài Ollama rồi chọn **Khởi động trình chạy**. Nhập tên mô hình và tải xuống. Dùng biểu mẫu để tạo văn bản. Dỡ mô hình để giải phóng bộ nhớ. Dừng trình chạy sẽ kết thúc công việc đang chạy. [Mô hình cục bộ](/docs/reference/#local-models)
- Vào **Tiện ích mở rộng → Cài tệp kê khai** và chọn tệp JSON của Podbag. Có thể bật, tắt hoặc xóa tiện ích đã cài. Tiện ích cần quyền riêng để hiện số lượng tài nguyên engine. [Ví dụ tệp kê khai](/docs/reference/#desktop-extensions)

## Cài đặt, cập nhật và Docker CLI {#settings}

| Cài đặt | Thao tác |
|---|---|
| Giao diện và ngôn ngữ | Chọn sáng, tối hoặc theo hệ thống. Đổi ngôn ngữ hiển thị. |
| Khởi động và thông báo | Mở ứng dụng khi đăng nhập. Hiện hoặc ẩn thông báo thường. Lỗi luôn hiển thị. |
| Cấu hình engine | Đọc và sửa `config.toml` cục bộ. Xác thực bản nháp hoặc xác thực rồi lưu. |
| Proxy registry | Thiết lập nơi chuyển tiếp yêu cầu registry. [Chi tiết proxy](/docs/reference/#registry-proxies) |
| Linux VM | Trên macOS, chạy, dừng, khởi động lại VM và đặt CPU, bộ nhớ, thời gian chờ, thư mục chia sẻ và đĩa. Sau khi VM tự tắt vì nhàn rỗi, trạng thái là **Chế độ ngủ**. Desktop hỏi trước khi dừng hoặc khởi động lại VM có thể đang chạy container. Trên Windows, xem, chạy hoặc dừng WSL. [Chi tiết VM](/docs/reference/#macos) |
| Thư mục đồng bộ | Trên macOS, đồng bộ thư mục giữa máy và VM. Thêm thư mục hoặc đồng bộ ngay. [Chi tiết đồng bộ](/docs/reference/#synchronized-shares) |
| Giới thiệu và cập nhật | Xem phiên bản ứng dụng và CLI. Khi có phiên bản mới, thanh trạng thái hiển thị nút cập nhật. Có thể cập nhật từ Cài đặt nếu đã cài ứng dụng bằng gói phát hành. Trên Arch Linux, cài gói mới bằng `pacman -U`. |
| Lệnh terminal | Dùng `podbag` đi kèm trong terminal. Xem đường dẫn của CLI được cài riêng. |
| Lệnh Docker | Đổi đích của `docker` sang Podbag hoặc khôi phục context cũ từ thanh trạng thái hoặc Cài đặt. Shell có `DOCKER_HOST` tiếp tục dùng địa chỉ đã đặt. |

Tìm cài đặt theo tên hoặc từ khóa liên quan. Nếu thao tác thất bại, đọc lỗi và kiểm tra trạng thái engine hiện tại.
