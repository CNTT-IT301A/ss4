import sys
from functools import lru_cache


def choose_count_v1(n, k):
    """Đếm bằng quy hoạch động đệ quy có nhớ; O(n*k) thời gian, O(n*k) bộ nhớ và O(n) stack."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n phải là số nguyên")
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k phải là số nguyên")
    if n < 0 or k < 0 or k > n:
        return 0

    @lru_cache(maxsize=None)
    def count(boxes, picks):
        if picks == 0 or picks == boxes:
            return 1
        return count(boxes - 1, picks - 1) + count(boxes - 1, picks)

    return count(n, k)


def choose_count_v2(n, k):
    """Tính tích các phân số nguyên chính xác; O(min(k,n-k)) thời gian, O(1) bộ nhớ."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n phải là số nguyên")
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k phải là số nguyên")
    if n < 0 or k < 0 or k > n:
        return 0

    picks = min(k, n - k)
    result = 1
    for step in range(1, picks + 1):
        result = result * (n - picks + step) // step
    return result


def prize_message(n, k):
    """Kiểm tra dữ liệu trò chơi rồi định dạng kết quả; thời gian O(min(k,n-k)) và O(1) bộ nhớ."""
    if (
        not isinstance(n, int)
        or isinstance(n, bool)
        or not isinstance(k, int)
        or isinstance(k, bool)
        or n <= 0
        or k <= 0
    ):
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 3))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
