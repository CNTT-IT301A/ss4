# Phân tích và thiết kế

## 1. Input / Output

### `format_money(amount)`

- **Đầu vào:** `amount`, một số nguyên biểu diễn số tiền.
- **Đầu ra:** chuỗi thập phân, các nhóm ba chữ số được ngăn cách bởi dấu chấm; số âm giữ dấu `-` ở đầu.
- **Trường hợp thường:** `1234567` trả về `"1.234.567"`, `45000` trả về `"45.000"`.
- **Bẫy 1 — dưới 1.000:** `0`, `7`, `950` lần lượt trả về `"0"`, `"7"`, `"950"`; nhóm đầu không thêm dấu chấm hoặc số 0.
- **Bẫy 2 — chữ số 0 ở đầu nhóm:** `1005` trả về `"1.005"` và `1000005` trả về `"1.000.005"`; mọi nhóm sau nhóm đầu được đệm đủ ba chữ số.
- **Bẫy 3 — số âm:** `-1500000` trả về `"-1.500.000"` và `-999` trả về `"-999"`; dấu âm được thêm sau khi định dạng trị tuyệt đối.
- **Bẫy 4 — số lớn:** `2500000000` trả về `"2.500.000.000"`; thuật toán tiếp tục chia nhóm cho tới trường hợp cơ sở.

### `receipt_line(name, amount)`

- **Đầu vào:** `name`, chuỗi tên người nhận; `amount`, số nguyên được chuyển cho `format_money`.
- **Đầu ra:** chuỗi theo mẫu `Chuyển tiền cho <tên>: <số tiền>đ`.
- **Tên thường:** `"  Nguyễn   Văn An  "` được chuẩn hóa thành `"Nguyễn Văn An"` và với `1005000` cho kết quả `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"`.
- **Bẫy 5 — tên trống/chỉ có khoảng trắng:** `"   "` được thay bằng `"Không rõ người nhận"`; với `20000` cho kết quả `"Chuyển tiền cho Không rõ người nhận: 20.000đ"`.
- Việc dùng `split()` rồi nối bằng một dấu cách loại bỏ khoảng trắng ở hai đầu và gộp các khoảng trắng giữa từ.

## 2. Đệ quy trong `format_money`

Ba câu hỏi kiểm tra (Lesson 01):

1. **Trường hợp cơ sở:** khi `value < 1000`, thêm `str(value)` làm nhóm đầu và dừng đệ quy.
2. **Phần ghép:** định dạng `value // 1000` trước; khi quay lên, thêm dấu chấm giữa các nhóm (bằng `'.'.join(groups)`) và thêm `value % 1000` đã đệm thành đúng ba chữ số.
3. **Tiến về cơ sở:** mỗi lần gọi thay `value` bằng `value // 1000`, nhỏ hơn ít nhất 1.000 lần; do đó sau hữu hạn lần gọi giá trị sẽ nhỏ hơn 1.000.

### Chạy tay `format_money(1005000)`

| Lời gọi | `amount` | Phần đầu (`// 1000`) | Ba chữ số cuối (`% 1000`) | Kết quả khi quay lên |
|---|---:|---:|---:|---|
| 1 | `1005000` | `1005` | `000` | Chờ định dạng phần đầu |
| 2 | `1005` | `1` | `005` | Chờ định dạng phần đầu |
| 3 | `1` | — | — | Trường hợp cơ sở: nhóm `"1"` |
| Quay lên từ `1005` | | | `"005"` | Nhóm: `"1"`, `"005"` |
| Quay lên từ `1005000` | | | `"000"` | Nhóm: `"1"`, `"005"`, `"000"` |

Ghép các nhóm theo thứ tự cho kết quả `"1.005.000"`.

Cách viết nhanh bị `"1.5.0"` vì chuyển phần dư sang chuỗi mà không giữ số 0 bên trái: phần dư `5` bị viết thành `"5"` thay vì `"005"`, và `0` thành `"0"` thay vì `"000"`. Nhóm sau nhóm đầu luôn phải được đệm về độ dài ba.

### Số âm

Xử lý dấu **trước khi đệ quy**: ghi nhớ `amount < 0`, gọi đệ quy với trị tuyệt đối rồi thêm `-` vào đầu kết quả. Nhờ vậy phép chia và phần dư luôn thao tác trên số không âm, và dấu âm không thể bị ngăn cách với chữ số bởi dấu chấm.

### Số lời gọi và giới hạn đệ quy

Với số có `d` chữ số (tính trên trị tuyệt đối, `d >= 1`), số lời gọi của hàm đệ quy nội bộ, gồm cả lời gọi cơ sở, là `ceil(d / 3)`; số bước gọi tiếp xuống thấp hơn là `ceil(d / 3) - 1`. Ví dụ số có 7 chữ số cần 3 lời gọi. Trong miền tiền tệ thông thường, kể cả hàng tỷ, số mức rất nhỏ nên không đáng lo. Một số nguyên cực lớn với hàng nghìn chữ số có thể chạm giới hạn đệ quy Python; đệ quy này không nhằm xử lý đầu vào lớn tùy ý.

### So sánh với cách chèn dấu chấm từ phải trên `str(amount)`

Cách chuyển số thành chuỗi rồi nhóm từ phải cũng **không cần đệ quy**; có thể đi qua chuỗi bằng vòng lặp. Ưu điểm là dễ kiểm soát vị trí nhóm và độ dài nhóm, không bị giới hạn độ sâu đệ quy. Nhược điểm là phải xử lý riêng dấu âm và thao tác chuỗi/chỉ số; cách chia cho 1.000 diễn đạt trực tiếp quy tắc đệ quy theo nhóm mà bài yêu cầu. Trong bài này, `format_money` dùng đệ quy như yêu cầu.

## 3. Bộ dữ liệu thử

Các kết quả mong đợi dưới đây được tính tay theo quy tắc mỗi nhóm sau nhóm đầu có ba chữ số. Kết quả chạy thật đã được đối chiếu bằng cách chạy ví dụ và bộ kiểm tra.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `format_money(0)` | `0` | `0` |
| `format_money(950)` | `950` | `950` |
| `format_money(1000)` | `1.000` | `1.000` |
| `format_money(1005)` | `1.005` | `1.005` |
| `format_money(1000005)` | `1.000.005` | `1.000.005` |
| `format_money(-1500000)` | `-1.500.000` | `-1.500.000` |
| `format_money(2500000000)` | `2.500.000.000` | `2.500.000.000` |
| `receipt_line("  Nguyễn   Văn An  ", 1005000)` | `Chuyển tiền cho Nguyễn Văn An: 1.005.000đ` | `Chuyển tiền cho Nguyễn Văn An: 1.005.000đ` |
| `receipt_line("   ", 20000)` | `Chuyển tiền cho Không rõ người nhận: 20.000đ` | `Chuyển tiền cho Không rõ người nhận: 20.000đ` |

## 4. Độ phức tạp

Gọi `d` là số chữ số của trị tuyệt đối của số tiền. Có `ceil(d / 3)` lời gọi đệ quy; mỗi nhóm được thêm một lần, rồi `join` tạo chuỗi kết quả tuyến tính theo độ dài đầu ra. Theo mô hình phân tích thuật toán thông dụng, coi phép toán số nguyên trên một nhóm là một bước, thời gian là **O(d)**. Nếu `n = |amount| > 0`, thì `d = floor(log10(n)) + 1`, nên cùng kết quả có thể viết là **O(log n)**. Hai cách ghi mô tả cùng mức tăng trưởng: một cách theo số chữ số, một cách theo giá trị số tiền.

## 5. Kết quả kiểm tra

- `python dinh_dang_tien.py`: khớp kịch bản chạy thử trong yêu cầu (terminal Windows dùng stdout UTF-8 để in tên tiếng Việt).
- `python kiem_tra.py`: cả 6 nhóm kiểm tra đều đạt.
