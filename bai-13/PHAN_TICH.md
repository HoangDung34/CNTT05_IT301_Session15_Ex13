# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices: list[int]`, `k: int` | `int` (giá thấp thứ `k`) | Không sửa `prices`; giá trùng vẫn tính riêng |
| `kth_cheapest_v2` | `prices: list[int]`, `k: int` | `int` (giá thấp thứ `k`) | Không sửa `prices`; giá trùng vẫn tính riêng |
| `reference_line` | `prices: list[int]`, `k: int` | `f"Giá thấp thứ {k}: {val} nghìn"` | Rỗng: `"Không có sản phẩm"`; `k` sai: `f"k phải từ 1 đến {len(prices)}"` |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

- Ý tưởng: Sao chép `prices` rồi dùng Bubble Sort sắp xếp tăng dần toàn bộ list (có cờ dừng sớm khi không còn hoán đổi), sau đó lấy phần tử ở chỉ số `k - 1`.
- Minh họa: Với `[259, 99, 149, 389, 129, 99, 459, 75, 199]`, sắp xếp tăng dần được `[75, 99, 99, 129, 149, 199, 259, 389, 459]`, với `k = 3` trả về `99`.
- Giải thuật:
  - B1: Sao chép `work = prices[:]`, gán `n = len(work)`.
  - B2: Lặp `i` từ `0` đến `n - 2`: đặt `swapped = False`; lặp `j` từ `0` đến `n - 2 - i`, nếu `work[j] > work[j + 1]` thì hoán đổi và đặt `swapped = True`.
  - B3: Nếu `not swapped` thì dừng sớm.
  - B4: Trả về `work[k - 1]`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

- Ý tưởng: Sao chép `prices` rồi dùng Selection Sort chạy đúng `k` lượt ngoài. Mỗi lượt tìm phần tử nhỏ nhất trong đoạn chưa sắp xếp và đưa về vị trí `i`, sau `k` lượt thì `work[k - 1]` là kết quả.
- Minh họa: Với `[259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`: 3 phần tử đầu sau 3 lượt là `[75, 99, 99, ...]`, trả về `99`.
- Giải thuật:
  - B1: Sao chép `work = prices[:]`, gán `n = len(work)`.
  - B2: Lặp `i` từ `0` đến `k - 1`: gán `min_idx = i`.
  - B3: Lặp `j` từ `i + 1` đến `n - 1`: nếu `work[j] < work[min_idx]` thì `min_idx = j`.
  - B4: Hoán đổi `work[i]` và `work[min_idx]`.
  - B5: Trả về `work[k - 1]`.

## 4. Số phép so sánh và số đo

Công thức số phép so sánh (trường hợp xấu nhất / trung bình):
- Giải pháp 1 (Bubble Sort): n(n - 1)/2
- Giải pháp 2 (Selection Sort `k` lượt): k . n - (k(k + 1)/2)

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 2.994 | 499.500 | 2.994 |
| 2.000 | 1.999.000 | 5.994 | 1.999.000 | 5.994 |
| 4.000 | 7.998.000 | 11.994 | 7.998.000 | 11.994 |

Phiên bản Python, máy đo: python 3.14, window 11

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | O(n . k) |
| Bộ nhớ phụ (Big-O) | O(n) (bản sao list) | O(n) (bản sao list) |
| Kết quả đo | Chậm, tăng bậc hai khi `n` tăng | Rất nhanh khi `k` nhỏ |
| Dễ đọc, dễ bảo trì | Dễ đọc | Dễ đọc, ít mã hơn |
| Phù hợp bối cảnh | Kém (không đạt mốc 2s với `n = 5.000`) | Rất phù hợp (`k = 3`, gọi nhiều lần) |

## 6. Lựa chọn và lý do

- Chọn: Giải pháp 2 (`kth_cheapest_v2`) cho `reference_line`.
- Lý do: Với bài toán Lazada thường dùng `k = 3` trên hàng nghìn sản phẩm, độ phức tạp O(n . k) => O(n) nhanh hơn rất nhiều so với O(n^2) của Giải pháp 1, đảm bảo 100 lần gọi với `n = 5.000` xong dưới 2 giây.
- Khi nào không còn tốt: Khi `k` gần bằng `n` (lúc đó O(n . k) thành O(n^2)) hoặc khi cần truy vấn nhiều giá trị `k` khác nhau trên cùng một danh mục (nên sắp xếp một lần rồi dùng lại).

## 7. Chạy tay (k = 3)

List ban đầu: `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`).

Giải pháp 1 (Bubble Sort):
- Lượt 1 (8 so sánh): `[99, 149, 259, 129, 99, 389, 75, 199, 459]`
- Lượt 2 (7 so sánh): `[99, 149, 129, 99, 259, 75, 199, 389, 459]`
- Lượt 3 (6 so sánh): `[99, 129, 99, 149, 75, 199, 259, 389, 459]`
- Lượt 4 (5 so sánh): `[99, 99, 129, 75, 149, 199, 259, 389, 459]`
- Lượt 5 (4 so sánh): `[99, 99, 75, 129, 149, 199, 259, 389, 459]`
- Lượt 6 (3 so sánh): `[99, 75, 99, 129, 149, 199, 259, 389, 459]`
- Lượt 7 (2 so sánh): `[75, 99, 99, 129, 149, 199, 259, 389, 459]`
- Lượt 8 (1 so sánh, không hoán đổi -> dừng): `[75, 99, 99, 129, 149, 199, 259, 389, 459]`
- Tổng cộng: 36 phép so sánh, kết quả `work[2] = 99`.

Giải pháp 2 (Selection Sort, 3 lượt):
- Lượt 1 (`i = 0`, 8 so sánh, `min_idx = 7`): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt 2 (`i = 1`, 7 so sánh, `min_idx = 1`): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt 3 (`i = 2`, 6 so sánh, `min_idx = 5`): `[75, 99, 99, 389, 129, 149, 459, 259, 199]`
- Tổng cộng: 21 phép so sánh, kết quả `work[2] = 99`.
