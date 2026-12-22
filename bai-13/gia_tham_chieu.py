"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    work = prices[:]
    n = len(work)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if work[j] > work[j + 1]:
                work[j], work[j + 1] = work[j + 1], work[j]
                swapped = True
        if not swapped:
            break
    return work[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    work = prices[:]
    n = len(work)
    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if work[j] < work[min_idx]:
                min_idx = j
        work[i], work[min_idx] = work[min_idx], work[i]
    return work[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước."""
    if not prices:
        return "Không có sản phẩm"
    if k < 1 or k > len(prices):
        return f"k phải từ 1 đến {len(prices)}"
    return f"Giá thấp thứ {k}: {kth_cheapest_v2(prices, k)} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)