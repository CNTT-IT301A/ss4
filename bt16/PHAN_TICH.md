# Phân tích bài toán chọn hộp

## 1. Input/Output và quy ước

| Hàm | Input | Output |
|---|---|---|
| `choose_count_v1(n, k)` | `n`, `k` là số nguyên Python; `bool` không được xem là số nguyên hợp lệ. | Số nguyên không âm chính xác. Trả `0` nếu `n < 0`, `k < 0` hoặc `k > n`; trả `1` nếu `k == 0` hoặc `k == n`. Các trường hợp còn lại trả số tổ hợp. Input không phải số nguyên gây `TypeError`. |
| `choose_count_v2(n, k)` | Cùng quy ước như v1. | Cùng kết quả và quy tắc biên như v1. |
| `prize_message(n, k)` | `n`, `k` là số nguyên dương; `bool` và kiểu khác số nguyên được xem là dữ liệu sai. | Với input sai (`n <= 0`, `k <= 0`, hoặc sai kiểu): `Dữ liệu trò chơi không hợp lệ.` Với `k > n`: `Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô.` Còn lại trả thông báo có số cách chọn. |

Hai hàm đếm dùng số nguyên Python từ đầu đến cuối, không đổi qua số thực. Riêng `prize_message`, các giá trị 0 và âm bị xem là dữ liệu trò chơi không hợp lệ trước khi xét trường hợp thiếu hộp.

## 2. Hai giải pháp

### Giải pháp 1 — Quy hoạch động đệ quy có nhớ (v1)

Xét hộp cuối, số cách bằng tổng của số cách chọn `k - 1` hộp trong `n - 1` hộp và số cách chọn `k` hộp trong `n - 1` hộp: `C(n,k) = C(n-1,k-1) + C(n-1,k)`. Dùng `lru_cache` để mỗi trạng thái con chỉ được tính một lần; chẳng hạn `C(5,2) = C(4,1) + C(4,2) = 4 + 6 = 10`.

Mã giả:

```text
count(n, k):
    nếu k = 0 hoặc k = n: trả 1
    trả count(n - 1, k - 1) + count(n - 1, k)

choose_count_v1(n, k):
    kiểm tra input và các trường hợp ngoài miền
    trả count(n, k), trong đó count được nhớ kết quả
```

Ba câu hỏi tự kiểm tra đệ quy:

1. **Điểm dừng là gì?** `k == 0` hoặc `k == n`, khi đó chỉ có một cách.
2. **Mỗi bài toán con có nhỏ hơn không?** Mỗi lời gọi giảm `n` đi 1, nên bài toán con có ít hộp hơn.
3. **Có chắc chắn đi tới điểm dừng không?** Có: `n` giảm sau mỗi bước và các nhánh hợp lệ đạt `k == 0` hoặc `k == n`; input ngoài miền được trả về trước khi gọi đệ quy.

Độ sâu stack tối đa với `n = 300` là 301 frame đệ quy (gồm frame gốc và frame cơ sở). Với input lớn hơn nhiều, đệ quy vẫn có giới hạn stack của Python.

### Giải pháp 2 — Tích số nguyên lặp (v2)

Dùng tính đối xứng `C(n,k) = C(n,n-k)`, đặt `m = min(k,n-k)`, rồi lần lượt xây dựng tổ hợp bằng `r = r * (n-m+i) // i`. Mỗi bước là phép chia hết của một số nguyên; ví dụ `C(5,2)`: bắt đầu `r=1`, sau `i=1` được 4, sau `i=2` được 10.

Mã giả:

```text
choose_count_v2(n, k):
    kiểm tra input và các trường hợp ngoài miền
    m = min(k, n - k)
    r = 1
    với i từ 1 đến m:
        r = r * (n - m + i) // i
    trả r
```

## 3. Chạy tay với 5 hộp chọn 2

### v1 — Cây lời gọi có nhớ

```text
C(5,2)
├── C(4,1)
│   ├── C(3,0) = 1
│   └── C(3,1)
│       ├── C(2,0) = 1
│       └── C(2,1)
│           ├── C(1,0) = 1
│           └── C(1,1) = 1
└── C(4,2)
    ├── C(3,1) [đã nhớ, không tính lại]
    └── C(3,2)
        ├── C(2,1) [đã nhớ, không tính lại]
        └── C(2,2) = 1
```

Các giá trị điền được: `C(2,1)=2`, `C(3,1)=3`, `C(4,1)=4`, `C(3,2)=3`, `C(4,2)=6`, cuối cùng `C(5,2)=10`. Có **13 lần gọi hàm con** tính cả lần tra cache, tương ứng **11 trạng thái khác nhau** được cache; hai trạng thái lặp là `C(3,1)` và `C(2,1)`.

### v2 — Bảng các giá trị tích

Với `m=min(2,5-2)=2`:

| Bước | `i` | Công thức | `r` |
|---|---:|---|---:|
| Khởi tạo | — | — | 1 |
| 1 | 1 | `1 * (5 - 2 + 1) // 1` | 4 |
| 2 | 2 | `4 * (5 - 2 + 2) // 2` | 10 |

Tính 2 ô cập nhật (ngoài giá trị khởi tạo); không có bài toán con bị tính lặp.

## 4. Đo thời gian

Đo bằng `timeit.repeat`, mỗi lượt chạy 500 lần, lặp 5 lượt và lấy thời gian trung bình mỗi lần gọi của lượt nhanh nhất. Bộ đếm lời gọi của v1 dùng `lru_cache.cache_info()` trên cùng recurrence: tổng lời gọi là `misses + hits`.

**Môi trường đo:** Python 3.14.2, Windows 11 64-bit, Intel Core i9-12900H, model máy 82RF. Thời gian dưới đây là micro giây mỗi lần gọi:

| n | k | v1 (µs/gọi) | v2 (µs/gọi) | v1 tổng lời gọi | v1 cache miss (trạng thái) | v1 cache hit |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 8 | 30.310 | 0.913 | 129 | 80 | 49 |
| 18 | 9 | 37.581 | 0.961 | 163 | 99 | 64 |
| 20 | 10 | 46.291 | 0.970 | 201 | 120 | 81 |
| 22 | 11 | 58.079 | 1.098 | 243 | 143 | 100 |

Đây là số đo của máy trên, không phải cam kết thời gian cho mọi thiết bị. Dù v1 có nhớ trạng thái và nhanh hơn đệ quy thuần rất nhiều, v2 ngắn hơn đáng kể trong các phép đo này.

## 5. So sánh và lựa chọn

| Tiêu chí | v1: đệ quy có nhớ | v2: tích số nguyên lặp |
|---|---|---|
| Thời gian (Big-O) | `O(n*k)` trạng thái, mỗi trạng thái làm việc `O(1)` ngoài phép toán số nguyên. | `O(min(k,n-k))` phép cập nhật. |
| Bộ nhớ phụ, kể cả stack (Big-O) | `O(n*k)` cho cache và `O(n)` stack. | `O(1)` số biến phụ, không có call stack đệ quy. |
| Kết quả đo | 30.310–58.079 µs/gọi tại n=16..22; có các trạng thái lặp nhưng cache chặn việc tính lại. | 0.913–1.098 µs/gọi tại cùng dữ liệu. |
| Dễ đọc, bảo trì | Công thức Pascal sát với định nghĩa tổ hợp; dễ giải thích, nhưng phải hiểu cache và giới hạn đệ quy. | Vòng lặp ngắn và không đệ quy; cần hiểu vì sao phép chia ở từng bước là chia hết. |
| Phù hợp với bối cảnh | Tốt để minh họa quan hệ đệ quy; đáp ứng n=300 với độ sâu 301, nhưng tốn cache và có giới hạn stack. | Phù hợp nhất cho tính xác suất trên thiết bị: nhanh hơn trong đo thực tế, ít bộ nhớ, không phụ thuộc stack, và vẫn giữ số nguyên chính xác. |

Chọn **v2 cho `prize_message`** vì đây là thông báo cần trả trong giới hạn 2 giây trên bản đồ lớn. V2 đạt thời gian tuyến tính theo `min(k,n-k)`, không dùng đệ quy hay số thực, bộ nhớ phụ hằng số; kiểm tra thực tế trong `kiem_tra.py` cũng xác nhận các bản đồ 40 chọn 20 và 300 chọn 150 nằm trong giới hạn. V1 vẫn được giữ riêng để đối chiếu hai cách giải và cho thấy lợi ích của memoization so với đệ quy thuần.
