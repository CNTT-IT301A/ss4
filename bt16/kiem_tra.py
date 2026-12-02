import sys
from time import perf_counter

from chon_qua import choose_count_v1, choose_count_v2, prize_message


def run_tests():
    checks = [
        (
            "Kết quả cơ bản và hai cách đếm",
            choose_count_v1(5, 2) == 10
            and choose_count_v2(5, 2) == 10
            and choose_count_v1(10, 10) == choose_count_v2(10, 10) == 1,
        ),
        (
            "Trường hợp biên của hai hàm đếm",
            all(
                function(n, k) == expected
                for function in (choose_count_v1, choose_count_v2)
                for n, k, expected in ((5, 0, 1), (5, 5, 1), (5, -1, 0), (5, 6, 0))
            ),
        ),
        (
            "Hai cách đếm thống nhất với các bộ nhỏ",
            all(
                choose_count_v1(n, k) == choose_count_v2(n, k)
                for n in range(21)
                for k in range(n + 1)
            ),
        ),
        (
            "Số nguyên lớn chính xác",
            choose_count_v1(300, 150) == choose_count_v2(300, 150)
            and len(str(choose_count_v2(300, 150))) == 89,
        ),
        (
            "Thông báo và dữ liệu trò chơi sai",
            prize_message(5, 2) == "Có 10 cách chọn 2 ô trong 5 ô."
            and prize_message(4, 6) == "Không đủ ô: cần chọn 6 ô nhưng chỉ có 4 ô."
            and prize_message(0, 3) == "Dữ liệu trò chơi không hợp lệ."
            and prize_message(5, 0) == "Dữ liệu trò chơi không hợp lệ.",
        ),
        (
            "Bản đồ lớn trong giới hạn hai giây",
            _large_map_is_fast(),
        ),
    ]

    for name, passed in checks:
        print(f"{'ĐẠT' if passed else 'KHÔNG ĐẠT'}: {name}")

    passed_count = sum(passed for _, passed in checks)
    print(f"{passed_count}/{len(checks)} mục đạt.")
    if passed_count != len(checks):
        raise SystemExit(1)


def _large_map_is_fast():
    start = perf_counter()
    result_40 = prize_message(40, 20)
    result_300 = prize_message(300, 150)
    elapsed = perf_counter() - start
    return (
        result_40 == "Có 137846528820 cách chọn 20 ô trong 40 ô."
        and result_300.endswith(" cách chọn 150 ô trong 300 ô.")
        and elapsed < 2
    )


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    run_tests()
