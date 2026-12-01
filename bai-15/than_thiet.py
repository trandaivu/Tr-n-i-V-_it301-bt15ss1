"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # count() quét danh sách đã chuẩn hóa cho mỗi mã cần đếm, nên có thể tốn O(n²).
    normalized = [code.strip().upper() for code in buyers]
    result = []
    for code in normalized:
        if code not in result and normalized.count(code) >= min_orders:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Trả về cùng kết quả bằng cách sắp xếp rồi đếm các nhóm mã liên tiếp."""
    # Sắp xếp bản sao mất O(n log n), sau đó quét các nhóm trong O(n).
    sorted_buyers = sorted(code.strip().upper() for code in buyers)
    result = []
    start = 0
    while start < len(sorted_buyers):
        code = sorted_buyers[start]
        end = start + 1
        while end < len(sorted_buyers) and sorted_buyers[end] == code:
            end += 1
        if end - start >= min_orders:
            result.append(code)
        start = end
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01"], 1, ["KH01"]),
        (["kh03 ", "kh03 "], 1, ["KH03"]),
        (["KH09", "KH02", "KH09", "KH02"], 1, ["KH02", "KH09"]),
        (["KH03", "kh03 ", " KH03"], 2, ["KH03"]),
        ([" KH02", "KH01", "kh02", "kh01 ", "KH01"], 2, ["KH01", "KH02"]),
        ([], 2, []),
    ]
    for number, (buyers, min_orders, expected) in enumerate(test_cases, start=1):
        original = buyers[:]
        counted = loyal_customers(buyers, min_orders)
        fast = loyal_customers_fast(buyers, min_orders)
        print(f"Bộ {number}: {buyers!r}, ngưỡng {min_orders}")
        print(f"  Kỳ vọng: {expected!r} | Hàm count: {counted!r} | Hàm nhanh: {fast!r}")
        assert counted == fast == expected and buyers == original
