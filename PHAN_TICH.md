# Phân tích: đếm số cách chọn ô quà

## 1. Input / Output

`n`, `k` là số nguyên; các hàm đếm trả về số nguyên Python (số cách). `prize_message` trả về chuỗi. Các hàm đếm độc lập về quy tắc đầu vào trò chơi: trường hợp `n = 0, k = 0` có kết quả 1; riêng `n < 0` luôn trả 0.

| Tình huống | `choose_count_v1(n, k)` | `choose_count_v2(n, k)` | `prize_message(n, k)` |
|---|---|---|---|
| Thông thường, `0 < k < n` | Số nguyên `C(n,k)` | Cùng số nguyên `C(n,k)` | `Có <C(n,k)> cách chọn <k> ô trong <n> ô.` |
| Bẫy 1: `n >= 0`, `k == 0` hoặc `k == n` | `1` | `1` | `k == 0` là dữ liệu không hợp lệ; `k == n > 0` cho thông báo hợp lệ với số cách 1 |
| Bẫy 2: `k < 0` hoặc `k > n` | `0` | `0` | `k <= 0` là dữ liệu không hợp lệ; nếu `n > 0, k > n`: `Không đủ ô: cần chọn <k> ô nhưng chỉ có <n> ô.` |
| Bẫy 3: `n < 0` | `0` | `0` | `Dữ liệu trò chơi không hợp lệ.` |
| Bẫy 3: `n == 0` hoặc `k <= 0` | Theo quy tắc hàm đếm: `n == 0, k == 0` là 1; `k < 0` là 0 | Như v1 | `Dữ liệu trò chơi không hợp lệ.` |
| Bẫy 4: `n=300, k=150` | Số nguyên chính xác `93759702772827452793193754439064084879232655700081358920472352712975170021839591675861424` (89 chữ số) | Cùng số nguyên chính xác | Chuỗi chứa đủ 89 chữ số, không làm tròn |
| Bẫy 5: `n=40,k=20` và `n=300,k=150` | Có nhớ các trạng thái, không tính lại theo cấp số mũ | DP một chiều, không dùng call stack | Dùng v2; mỗi trường hợp hoàn tất dưới 2 giây trên máy đo bên dưới |

> Python hỗ trợ số nguyên độ dài tùy ý. Cả hai thuật toán chỉ cộng số nguyên; không dùng phép chia ra số thực hay thư viện toán.

## 2. Giải pháp 1 — Đệ quy có nhớ (Pascal)

Ý tưởng: Xét hộp cuối cùng, số cách chọn là tổng của hai trường hợp: chọn hộp đó và không chọn nó. Lưu kết quả từng trạng thái `(n, k)` bằng `lru_cache`, nên mỗi trạng thái chỉ được tính một lần; dùng `C(n,k)=C(n,n-k)` để giảm số trạng thái.

Với 5 hộp chọn 2: `C(5,2)=C(4,1)+C(4,2)=4+6=10`.

Mã giả:

```text
HAM dem(n, k):
    NEU k < 0 HOAC k > n: TRA 0
    NEU k == 0 HOAC k == n: TRA 1
    NEU (n, k) da co trong cache: TRA cache[(n, k)]
    ket_qua = dem(n-1, k-1) + dem(n-1, k)
    cache[(n, k)] = ket_qua
    TRA ket_qua

HAM choose_count_v1(n, k):
    NEU n < 0 HOAC k < 0 HOAC k > n: TRA 0
    NEU k == 0 HOAC k == n: TRA 1
    TRA dem(n, min(k, n-k))
```

Ba câu hỏi kiểm tra (Lesson 01):

1. **Trường hợp cơ sở:** `k < 0` hoặc `k > n` trả 0; `k == 0` hoặc `k == n` trả 1.
2. **Phần ghép:** Cộng hai bài toán con `C(n-1,k-1)` và `C(n-1,k)` theo định lý Pascal.
3. **Tiến gần về cơ sở:** Mỗi lời gọi giảm `n` đi 1; cuối cùng `k` chạm 0 hoặc `n` (hoặc vượt miền hợp lệ). Độ sâu call stack tối đa không quá `n+1` khung; với `n=5,k=2`, đường dài nhất có 4 khung.

Độ phức tạp: `O(n*k)` trạng thái/thời gian trong cách phân tích chặn trên thông thường, `O(n*k)` bộ nhớ cache và `O(n)` call stack. Với quy tắc đối xứng, số trạng thái thực tế có thể nhỏ hơn chặn trên.

## 3. Giải pháp 2 — Quy hoạch động mảng một chiều

Ý tưởng: `ways[j]` lưu số cách chọn `j` hộp sau khi đã xét các hộp hiện tại. Với mỗi hộp mới, cập nhật `j` giảm dần để giá trị `ways[j-1]` vẫn thuộc lượt trước, tránh dùng cùng một hộp nhiều lần.

Với 5 hộp chọn 2, cập nhật lần lượt cho mỗi hộp cho kết quả `ways = [1, 5, 10]`, nên đáp án là 10.

Mã giả:

```text
HAM choose_count_v2(n, k):
    NEU n < 0 HOAC k < 0 HOAC k > n: TRA 0
    NEU k == 0 HOAC k == n: TRA 1
    k = min(k, n-k)
    ways[0..k] = 0
    ways[0] = 1
    LAP box_count tu 1 den n:
        LAP j tu min(box_count,k) giam dan den 1:
            ways[j] = ways[j] + ways[j-1]
    TRA ways[k]
```

Độ phức tạp: `O(n*k)` phép cộng thời gian và `O(k)` bộ nhớ phụ; không có đệ quy/call stack tăng theo `n`.

## 4. Chạy tay với `n=5, k=2`

### Giải pháp 1: cây lời gọi có nhớ

Ký hiệu `*` là trạng thái được tính lần đầu, `cache` là bài toán con được lấy lại từ bộ nhớ.

```text
C(5,2)* = C(4,1)* + C(4,2)*
  C(4,1)* = C(3,0)* + C(3,1)*
    C(3,0)* = 1
    C(3,1)* = C(2,0)* + C(2,1)*
      C(2,0)* = 1
      C(2,1)* = C(1,0)* + C(1,1)*
        C(1,0)* = 1
        C(1,1)* = 1
  C(4,2)* = C(3,1)[cache] + C(3,2)*
    C(3,1)[cache] = 3
    C(3,2)* = C(2,1)[cache] + C(2,2)*
      C(2,1)[cache] = 2
      C(2,2)* = 1
```

Tính 11 trạng thái khác nhau (cache miss), có 2 lần lấy trạng thái đã tính (`C(3,1)` và `C(2,1)`, cache hit), tổng cộng **13 lần gọi** hàm đệ quy có nhớ. Các bài toán con bị tính lặp nếu không có cache được đánh dấu `[cache]`; thực tế chúng không bị tính lại.

### Giải pháp 2: bảng DP một chiều

`ways` ghi các giá trị sau khi xử lý từng số hộp; mỗi lần cập nhật là một ô DP được tính:

| Số hộp đã xét | `ways[0]` | `ways[1]` | `ways[2]` | Ô cập nhật trong lượt |
|---:|---:|---:|---:|---|
| Khởi tạo | 1 | 0 | 0 | 1 ô khởi tạo |
| 1 | 1 | 1 | 0 | `ways[1]` |
| 2 | 1 | 2 | 1 | `ways[2]`, `ways[1]` |
| 3 | 1 | 3 | 3 | `ways[2]`, `ways[1]` |
| 4 | 1 | 4 | 6 | `ways[2]`, `ways[1]` |
| 5 | 1 | 5 | 10 | `ways[2]`, `ways[1]` |

Có **9 lần cập nhật** (9 ô DP được tính lại theo từng lượt), cộng 1 ô `ways[0]` khởi tạo. Không có bài toán con bị tính lặp: mỗi ô trong lượt chỉ đọc kết quả của lượt trước nhờ duyệt `j` giảm dần.

## 5. Đo thời gian và số lời gọi

Chạy script sau trong cùng thư mục với `chon_qua.py`. Mỗi lượt đo xóa cache trước khi đo để không vô tình chỉ đo lần tra cache; số lần gọi đệ quy là tổng `hits + misses` của lượt đo vừa chạy. DP không đệ quy nên cột lời gọi ghi `—`; số cập nhật DP có thể ghi riêng nếu cần.

```python
import platform
import statistics
import timeit

import chon_qua

print("Python:", platform.python_version())
print("Máy:", platform.platform(), platform.processor())
print("| n | k | v1 trung vị (giây) | v1 lời gọi (miss+hit) | v2 trung vị (giây) |")
print("|---:|---:|---:|---:|---:|")

for n in (16, 18, 20, 22):
    k = n // 2
    v1_times = timeit.repeat(
        lambda: (chon_qua._choose_count_memoized.cache_clear(),
                 chon_qua.choose_count_v1(n, k)),
        repeat=7,
        number=1,
    )
    chon_qua._choose_count_memoized.cache_clear()
    chon_qua.choose_count_v1(n, k)
    cache_info = chon_qua._choose_count_memoized.cache_info()
    v2_times = timeit.repeat(
        lambda: chon_qua.choose_count_v2(n, k),
        repeat=7,
        number=1,
    )
    recursive_calls = cache_info.hits + cache_info.misses
    print(f"| {n} | {k} | {statistics.median(v1_times):.8f} | "
          f"{recursive_calls} | {statistics.median(v2_times):.8f} |")
```

Kết quả trên máy hiện tại (điền theo lần chạy của bạn để đối chiếu):

| n | k | v1 trung vị (giây) | v1 lời gọi (hit + miss) | v2 trung vị (giây) |
|---:|---:|---:|---:|---:|
| 16 | 8 | 0.00001430 | 129 (80 miss, 49 hit) | 0.00000500 |
| 18 | 9 | 0.00001890 | 163 (99 miss, 64 hit) | 0.00000630 |
| 20 | 10 | 0.00002290 | 201 (120 miss, 81 hit) | 0.00000760 |
| 22 | 11 | 0.00002560 | 243 (143 miss, 100 hit) | 0.00000810 |

**Phiên bản Python:** Python 3.14.6. **Cấu hình máy:** Windows 11 (10.0.26200), Intel64 Family 6 Model 186 Stepping 2, GenuineIntel. Thời gian thay đổi theo máy và tải hệ thống.

## 6. So sánh 5 tiêu chí

| Tiêu chí | Giải pháp 1: đệ quy có nhớ | Giải pháp 2: DP một chiều |
|---|---|---|
| (1) Thời gian (Big-O) | `O(n*k)` trạng thái; tra cache `O(1)` | `O(n*k)` phép cộng |
| (2) Bộ nhớ phụ, kể cả call stack (Big-O) | `O(n*k)` cache và tối đa `O(n)` stack | `O(k)` mảng, không có stack đệ quy |
| (3) Kết quả đo thực nghiệm | Xem bảng `timeit`; tăng khi tạo trạng thái và gọi hàm/cache | Xem bảng `timeit`; vòng lặp liên tục, không có overhead đệ quy |
| (4) Dễ đọc và bảo trì | Công thức Pascal sát định nghĩa, nhưng cần hiểu cache và call stack | Vòng lặp và mảng một chiều; cần nhớ duyệt `j` giảm dần |
| (5) Phù hợp với bối cảnh bài | Tốt để học đệ quy có nhớ; với n lớn tốn cache/stack hơn | Phù hợp hơn cho trò chơi cần tính nhanh, bộ nhớ ít và không lo `RecursionError` |

**Lựa chọn cho `prize_message`:** dùng `choose_count_v2`. Cả hai đều cho `O(n*k)` thời gian, nhưng theo bảng so sánh, v2 chỉ dùng `O(k)` bộ nhớ, không phụ thuộc call stack và không tốn chi phí gọi hàm/cache. Đây là lựa chọn phù hợp hơn cho bản đồ lớn `300` chọn `150`; bảng đo thực tế giúp kiểm chứng thêm trên máy triển khai.
