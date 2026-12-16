TUI chạy trong terminal và hỗ trợ bàn phím, chuột. Hướng dẫn này dùng Podbag 0.6.1.

## Mở TUI và chọn engine {#open}

```sh
podbag tui
```

Dùng terminal có kích thước tối thiểu 80×24. Xem engine đã chọn ở đầu màn hình. Nếu có, dòng đầu cũng hiển thị trạng thái VM và đích của `docker`. Danh sách cập nhật theo sự kiện của engine hoặc mỗi hai giây nếu không có luồng sự kiện. Trong terminal rộng, số lượng tài nguyên và chi tiết của mục đã chọn hiện bên cạnh danh sách.

- Trong danh mục thao tác, chọn **Cài đặt → Engine → Kết nối**. Chọn Podbag, Docker, Podman, Kiri, Docker context hoặc socket. Desktop cũng dùng lựa chọn đã lưu.
- Nhấn `E` để chuyển giữa Podbag và Docker. Dùng `podbag tui --engine docker` để chọn Docker chỉ cho lần chạy này.
- Nhấn `D` để trỏ lệnh `docker` vào Podbag hoặc khôi phục context trước. Xác nhận khi được hỏi. Shell có `DOCKER_HOST` tiếp tục dùng địa chỉ đã đặt.

![Danh sách image trong TUI với thao tác, tag và kích thước của image đã chọn](/blog/tui-images/tui-images-vi.png)

## Danh sách và phím tắt {#keys}

| Phím | Thao tác |
|---|---|
| `1`, `2`, `3`, `4` | Mở Container, Image, Volume hoặc Mạng. |
| `Tab`, `Shift+Tab`, `←`, `→` | Đổi danh sách. |
| `Alt+←`, `Alt+→` | Quay lại danh sách, chi tiết, nhật ký, tài nguyên Kubernetes và mô-đun Training đã mở. |
| `↑` hoặc `k`, `↓` hoặc `j` | Chọn một hàng. |
| `PgUp`, `PgDn`, `Home` hoặc `g`, `End` hoặc `G` | Di chuyển nhiều hàng hoặc tới đầu hay cuối danh sách. |
| `Enter` hoặc `i` | Xem chi tiết tài nguyên đã chọn. |
| `/`, `Ctrl+F`, `Ctrl+K` | Tìm trong danh sách. Nhấn `Esc` để xóa tìm kiếm. |
| `F5` | Làm mới danh sách. |
| `a` hoặc `F2` | Mở danh mục thao tác. Nhập để lọc rồi nhấn `Enter` để chọn. |
| `R` | Mở **Chạy container**. |
| `F6`, `F7`, `F8`, `F9` | Mở Kubernetes, Di chuyển, Bài hướng dẫn hoặc Cài đặt. |
| `F10`, `F11`, `F12` | Mở Mô hình, Tiện ích mở rộng hoặc Trình dựng. |
| `W`, `T` | Với engine Podbag cục bộ, mở Sandbox Git hoặc Terraform. |
| `V` | Bật hoặc tắt VM Podbag cục bộ. Khi tắt, TUI hỏi trước. |
| `N` | Đọc 50 kết quả tác vụ gần nhất. |
| `b`, `[`, `]` | Hiện, ẩn hoặc đổi độ rộng thanh bên. |
| `m`, `?`, `q` | Bật hoặc tắt chuột, mở trợ giúp hoặc thoát. |

## Chạy và quản lý container {#actions}

Nhấn `R` để mở **Chạy container**. Trong Image, biểu mẫu bắt đầu với image đã chọn. Đặt tên, cổng, biến môi trường, volume, lệnh, chính sách khởi động lại và tùy chọn xóa khi dừng. Nếu thiếu image, TUI tải image trước. Container mới mở ở phần nhật ký.

| Nơi thao tác | Phím và thao tác |
|---|---|
| Container | `s` khởi động, `x` dừng, `r` khởi động lại và `l` mở nhật ký trực tiếp. `e` mở shell trong terminal này, còn `t` mở shell trong cửa sổ terminal mới. |
| Container | Trên engine hỗ trợ, `p` tạm dừng hoặc tiếp tục và `n` đổi tên. |
| Image | `p` mở màn hình tải image. `R` chạy image đã chọn. `I` hiển thị tag, tệp và lớp của image. `S` quét image bằng Trivy. Với Podbag, `M` nhập image từ Docker. |
| Volume | Nhấn `v` để tạo volume có tên. |
| Danh sách tài nguyên | Nhấn `d` hoặc `Delete` để xóa tài nguyên đã chọn. Nhấn `c` để dọn tài nguyên không dùng trong danh sách hiện tại. Kiểm tra yêu cầu xác nhận. |
| Chi tiết và nhật ký | Dùng phím mũi tên và phím trang để cuộn. Trong nhật ký, `f` đổi chế độ theo dõi cuối nhật ký và `w` ngắt dòng dài. Trong hộp thoại hỗ trợ sao chép, nhấn `y`. Nhấn `Esc` để quay về danh sách. |

Thao tác khả dụng tùy thuộc engine và CLI đã cài.

## Tải hoặc nhập image {#pull}

1. Nhấn `p` trong Image. Dùng `Tab` hoặc `Shift+Tab` để đổi registry, hoặc `F2` để tìm dịch vụ hay máy chủ.
2. Dùng `F3` để đăng nhập registry riêng. ECR, GAR và ACR dùng đầy đủ tên máy chủ và lệnh đăng nhập hiển thị. Với registry tự quản lý, nhập máy chủ.
3. Nhập tên image hoặc tham chiếu đầy đủ. Khi engine hỗ trợ tìm Docker Hub, chọn kết quả bằng mũi tên rồi chọn tag. Nhấn `Enter` để tải.
4. Để sao chép từ Docker cục bộ, chọn Podbag rồi nhấn `M` trong Image. Đánh dấu tag bằng `Space` và kiểm tra bằng `Enter`.

## Kubernetes, di chuyển, sandbox và Training {#tools}

- Nhấn `F6` để mở Kubernetes. Chọn **Cài đặt Kubernetes cục bộ** hoặc **Quản lý cụm cục bộ** để tạo, đặt lại hoặc xóa cụm Kind cục bộ. Chọn phiên bản Kubernetes, số nút và runtime của pod. Tác vụ vẫn chạy khi bạn rời màn hình tiến trình.
- Chọn **Tài nguyên Kubernetes** để duyệt một cụm. Cài `kubectl` trên máy trước. Chọn context và namespace để duyệt Pod, Service, Deployment và PVC. Trên OpenShift, mở hoặc xem Route. Có thể lọc hoặc xem JSON.
- Nhấn `F7` để mở Di chuyển. Chọn engine hoặc cụm nguồn, tài nguyên và đích. Kiểm tra kế hoạch trước khi chạy và kết quả xác minh đích sau khi sao chép.
- Với engine Podbag cục bộ, nhấn `W` để mở **Sandbox Git**. Chọn một nhánh của kho hiện tại để tạo sandbox với tên được gợi ý, hoặc dùng **Tùy chọn** để đặt tên hay image runtime. Chọn một không gian làm việc để mở shell trong `/workspace`, lưu bản vá Git hoặc hiển thị **Lệnh máy chủ MCP** cho tác nhân lập trình. [Chi tiết sandbox Git](/docs/reference/#sandboxes-from-git-commits)
- Với engine Podbag cục bộ, nhấn `T` hoặc chọn **Thao tác → Terraform**. Nhập thư mục dự án và phiên bản trình cung cấp AWS, rồi chạy `init`, `validate` hoặc `plan`. Xóa phiên bản để dùng cách cài trình cung cấp thông thường của dự án. [Chi tiết Terraform](/docs/reference/#terraform-projects)
- Nhấn `F8` để mở bài hướng dẫn. Duyệt và tìm các mô-đun Training, rồi mở hướng dẫn hoặc bắt đầu phần thực hành bằng CLI hay TUI. Cũng có thể cài tệp `.podbag` cục bộ.
- Dùng `podbag lab start <module> --tui` để mở bài Training từ web trong TUI. Nhấn `:` để mở shell thực hành hoặc `o` khi bước yêu cầu mở trang web. [Training với TUI](/training/tui/)
- Nhấn `F10` để mở Mô hình với trình chạy Ollama cục bộ, `F11` để mở Tiện ích mở rộng và `F12` để mở builder Buildx.

## Cài đặt và chuột {#settings}

Nhấn `F9`, hoặc khởi chạy `podbag tui --settings`. Nhập tên cài đặt để tìm. Đổi engine, ngôn ngữ, giao diện và chế độ khởi động khi đăng nhập. Kiểm tra cập nhật, quản lý lệnh terminal `podbag`, bật biểu tượng khay hệ thống hoặc mở cửa sổ terminal mới. Trên macOS và Windows, có thể xem, chạy, dừng hoặc khởi động lại VM. Trên macOS, cũng có thể đặt CPU, bộ nhớ, thời gian chờ, ổ đĩa và thư mục chia sẻ. Chọn khởi động lại ngay hoặc áp dụng lần sau.

Bấm vào tab, hàng và nút trên bảng điều khiển để chọn. Bấm đúp một hàng để xem chi tiết. Trong danh mục có ô tìm kiếm, bấm một hàng rồi bấm **Enter**. Dùng con lăn để cuộn danh sách và nhật ký. Bạn cũng có thể bấm phím tắt bên dưới và nút xác nhận. Để chọn văn bản trong terminal, tắt chuột bằng `m` hoặc khởi chạy `podbag tui --no-mouse`.
