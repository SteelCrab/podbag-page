TUI chạy trong terminal và hỗ trợ bàn phím, chuột. Hướng dẫn này dùng Podbag 0.4.0.

## Mở TUI và chọn engine {#open}

```sh
podbag tui
```

Dùng terminal có kích thước tối thiểu 80×24. Xem engine đã chọn ở đầu màn hình. Nếu có, dòng đầu cũng hiển thị trạng thái VM và đích của `docker`. Danh sách cập nhật theo sự kiện của engine hoặc mỗi hai giây nếu không có luồng sự kiện.

- Trong danh mục thao tác, chọn **Cài đặt → Engine → Kết nối**. Chọn Podbag, Docker, Podman, Kiri, Docker context hoặc socket. Desktop cũng dùng lựa chọn đã lưu.
- Nhấn `E` để chuyển giữa Podbag và Docker. Dùng `podbag tui --engine docker` để chọn Docker chỉ cho lần chạy này.
- Nhấn `D` để trỏ lệnh `docker` vào Podbag hoặc khôi phục context trước. Xác nhận khi được hỏi. Shell có `DOCKER_HOST` tiếp tục dùng địa chỉ đã đặt.

![Danh sách volume trong TUI và các phím tắt bên dưới](/blog/tui-volumes-networks/tui-volumes-vi.png)

## Danh sách và phím tắt {#keys}

| Phím | Thao tác |
|---|---|
| `1`, `2`, `3`, `4` | Mở Container, Image, Volume hoặc Mạng. |
| `Tab`, `Shift+Tab`, `←`, `→` | Đổi danh sách. |
| `Alt+←`, `Alt+→` | Duyệt lịch sử danh sách đã mở. |
| `↑` hoặc `k`, `↓` hoặc `j` | Chọn một hàng. |
| `PgUp`, `PgDn`, `Home` hoặc `g`, `End` hoặc `G` | Di chuyển nhiều hàng hoặc tới đầu hay cuối danh sách. |
| `Enter` hoặc `i` | Xem chi tiết tài nguyên đã chọn. |
| `/`, `Ctrl+F`, `Ctrl+K` | Tìm trong danh sách. Nhấn `Esc` để xóa tìm kiếm. |
| `F5` | Làm mới danh sách. |
| `a` hoặc `F2` | Mở danh mục thao tác. Nhập để lọc rồi nhấn `Enter` để chọn. |
| `F6`, `F7`, `F8`, `F9` | Mở Kubernetes, Di chuyển, Bài hướng dẫn hoặc Cài đặt. |
| `b`, `[`, `]` | Hiện, ẩn hoặc đổi độ rộng thanh bên. |
| `m`, `?`, `q` | Bật hoặc tắt chuột, mở trợ giúp hoặc thoát. |

## Quản lý container và tài nguyên {#actions}

| Nơi thao tác | Phím và thao tác |
|---|---|
| Container | `s` khởi động, `x` dừng, `r` khởi động lại, `l` mở nhật ký trực tiếp và `e` mở shell. |
| Container | Trên engine hỗ trợ, `p` tạm dừng hoặc tiếp tục và `n` đổi tên. |
| Image | Nhấn `p` để mở màn hình tải image. |
| Volume | Nhấn `v` để tạo volume có tên. |
| Danh sách tài nguyên | Nhấn `d` hoặc `Delete` để xóa tài nguyên đã chọn. Nhấn `c` để dọn tài nguyên không dùng trong danh sách hiện tại. Kiểm tra yêu cầu xác nhận. |
| Chi tiết và nhật ký | Dùng phím mũi tên và phím trang để cuộn. Trong nhật ký, `f` đổi chế độ theo dõi cuối nhật ký. Trong hộp thoại hỗ trợ sao chép, nhấn `y`. Nhấn `Esc` để quay về danh sách. |

Để tạo container khi đang dùng TUI, chạy `podbag run` trong terminal khác hoặc dùng **Chạy một container** trong Desktop. Thao tác khả dụng tùy thuộc engine và CLI đã cài.

## Tải hoặc nhập image {#pull}

1. Nhấn `p` trong Image. Dùng `Tab` hoặc `Shift+Tab` để đổi registry, hoặc `F2` để tìm dịch vụ hay máy chủ.
2. Dùng `F3` để đăng nhập registry riêng. ECR, GAR và ACR dùng đầy đủ tên máy chủ và lệnh đăng nhập hiển thị. Với registry tự quản lý, nhập máy chủ.
3. Nhập tên image hoặc tham chiếu đầy đủ. Khi engine hỗ trợ tìm Docker Hub, chọn kết quả bằng mũi tên rồi chọn tag. Nhấn `Enter` để tải.
4. Để sao chép từ Docker cục bộ, chọn Podbag rồi mở mục nhập từ Docker trong danh mục thao tác. Đánh dấu tag bằng `Space` và kiểm tra bằng `Enter`.

## Kubernetes, di chuyển và Training {#tools}

- Nhấn `F6` để mở Kubernetes. Cài `kubectl` trên máy trước. Chọn context và namespace để duyệt Pod, Service, Deployment và PVC. OpenShift còn hiển thị Route. Có thể lọc hoặc xem JSON.
- Nhấn `F7` để mở Di chuyển. Chọn engine hoặc cụm nguồn, tài nguyên và đích. Kiểm tra kế hoạch trước khi chạy và kết quả xác minh đích sau khi sao chép.
- Nhấn `F8` để mở bài hướng dẫn. Cài tệp `.podbag` cục bộ, tạo volume thực hành, sửa JSON, lưu bằng `Ctrl+S` rồi kiểm tra HTTP. Có thể xóa bài tại đây.
- Dùng `podbag lab start <module> --tui` để mở bài Training từ web trong TUI. Nhấn `:` để mở shell thực hành hoặc `o` khi bước yêu cầu mở trang web. [Training với TUI](/training/tui/)

## Cài đặt và chuột {#settings}

Nhấn `F9` để đổi engine, ngôn ngữ, giao diện và chế độ khởi động khi đăng nhập. Kiểm tra cập nhật hoặc mở shell của máy hay trang dự án. Trên macOS và Windows, có thể xem, chạy, dừng hoặc khởi động lại VM. Trên macOS, cũng có thể đặt CPU, bộ nhớ và thời gian chờ. Chọn khởi động lại ngay hoặc áp dụng lần sau.

Bấm vào tab và hàng để chọn. Bấm đúp một hàng để xem chi tiết. Dùng con lăn để cuộn danh sách và nhật ký. Bạn cũng có thể bấm phím tắt bên dưới và nút xác nhận. Để chọn văn bản trong terminal, tắt chuột bằng `m` hoặc khởi chạy `podbag tui --no-mouse`.
