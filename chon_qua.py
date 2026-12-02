"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""

from functools import lru_cache


@lru_cache(maxsize=None)
def _choose_count_memoized(n, k):
    """Áp dụng Pascal có nhớ: O(n*k) thời gian, O(n*k) bộ nhớ và O(n) stack."""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return _choose_count_memoized(n - 1, k - 1) + _choose_count_memoized(n - 1, k)


def choose_count_v1(n, k):
    """Đệ quy Pascal có nhớ: O(n*k) thời gian/bộ nhớ, O(n) độ sâu call stack."""
    if n < 0:
        return 0
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1

    # C(n, k) = C(n, n-k), giảm số trạng thái cần lưu.
    return _choose_count_memoized(n, min(k, n - k))


def choose_count_v2(n, k):
    """Quy hoạch động mảng 1 chiều: O(n*k) thời gian, O(k) bộ nhớ, không đệ quy."""
    if n < 0:
        return 0
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1

    k = min(k, n - k)
    ways = [0] * (k + 1)
    ways[0] = 1

    for box_count in range(1, n + 1):
        for selected_count in range(min(box_count, k), 0, -1):
            ways[selected_count] += ways[selected_count - 1]

    return ways[k]


def prize_message(n, k):
    """Dùng DP O(n*k) thời gian/O(k) bộ nhớ để tạo thông báo trò chơi."""
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
