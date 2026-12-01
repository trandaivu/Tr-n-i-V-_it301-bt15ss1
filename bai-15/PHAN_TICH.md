# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng dự đoán | Kết quả mã AI | Đúng / Sai | Sau khi sửa (hàm count / hàm nhanh) |
|---|---|---|---|---|---|
| 1 | `["KH01"], 1` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 2 | `["kh03 ", "kh03 "], 1` | `["KH03"]` | `["kh03 "]` | Sai | `["KH03"]` / `["KH03"]` |
| 3 | `["KH09", "KH02", "KH09", "KH02"], 1` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` |
| 4 | `["KH03", "kh03 ", " KH03"], 2` | `["KH03"]` | `[]` | Sai | `["KH03"]` / `["KH03"]` |
| 5 | `[" KH02", "KH01", "kh02", "kh01 ", "KH01"], 2` | `["KH01", "KH02"]` | `[]` | Sai | `["KH01", "KH02"]` / `["KH01", "KH02"]` |
| 6 | `[], 2` | `[]` | `[]` | Đúng | `[]` / `[]` |
| 7 | 50.000 đơn của 25.000 khách, mỗi khách 2 đơn, ngưỡng 2 | Từ `KH00001` đến `KH25000`, theo thứ tự | `[]` | Sai | Cả hai trả đủ 25.000 mã đã xếp |

Đã chạy các bộ nhỏ trong `than_thiet.py`. Sau khi sửa, đối chiếu kết quả mong đợi và so sánh danh sách đầu vào với bản sao trước khi gọi hàm.

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu | Dòng lệnh trong mã AI | Nguyên nhân |
|---|---|---|---|
| Bỏ khách vừa đủ ngưỡng | 1 | `buyers.count(b) > min_orders` | Dùng `>` nên mất trường hợp bằng ngưỡng. |
| Không chuẩn hóa mã | 2, 4, 5 | `buyers.count(b)` và `result.append(b)` | Đếm và trả mã gốc. Các cách viết của cùng một khách bị đếm riêng và mã trả về có thể còn khoảng trắng hoặc chữ thường. |
| Kết quả sai thứ tự | 3 | `result.append(b)` rồi `return result` | Thêm mã theo thứ tự đơn đầu tiên và trả về ngay. |

### Chạy tay lỗi 1

| Lượt | Mã | Điều kiện cũ | Kết quả sau lượt |
|---|---|---|---|
| 1 | `KH01` | `1 > 1` là sai | `[]` |

### Chạy tay lỗi 2

| Lượt | Mã gốc | Số đếm và xử lý của mã AI | Kết quả sau lượt |
|---|---|---|---|
| 1 | `"kh03 "` | Có 2 đơn, thêm nguyên mã gốc | `["kh03 "]` |
| 2 | `"kh03 "` | Mã gốc đã có trong kết quả | `["kh03 "]` |

Ở bộ 4, cả ba lượt đều đếm được 1 vì mỗi cách viết chỉ xuất hiện một lần. Sau chuẩn hóa, cả ba đơn thuộc `KH03`.

### Chạy tay lỗi 3

| Lượt | Mã | Xử lý của mã AI | Kết quả sau lượt |
|---|---|---|---|
| 1 | `KH09` | Có 2 đơn, thêm mã | `["KH09"]` |
| 2 | `KH02` | Có 2 đơn, thêm mã | `["KH09", "KH02"]` |
| 3 | `KH09` | Đã có trong kết quả | `["KH09", "KH02"]` |
| 4 | `KH02` | Đã có trong kết quả | `["KH09", "KH02"]` |

## 3. Độ phức tạp thật của mã AI

- Với `n` đơn của `n` khách khác nhau, mỗi lần gọi `count()` kiểm tra cả `n` phần tử. Có `n` lần gọi nên tổng là `n²` lượt kiểm tra. Thời gian là `O(n²)`.
- Mỗi khách có đúng 1 đơn. Với ngưỡng từ 1 trở lên, điều kiện `1 > min_orders` sai nên `b not in result` thực hiện 0 lượt so sánh. Nếu truyền ngưỡng 0, số lượt là `0 + 1 + … + (n - 1) = n(n - 1)/2`. Với ngưỡng dương và nhiều khách vượt ngưỡng, phần kiểm tra trùng cũng có thể tốn `O(n²)`.
- Bộ nhớ phụ của mã AI là `O(1)` nếu loại trừ danh sách trả về. Nếu tính cả danh sách này, bộ nhớ trong trường hợp xấu nhất là `O(n)`.

Mã AI gốc mất **46,720 giây** với bộ 7 và trả 0 mã. Phép đo dùng `perf_counter()`, mỗi hàm chạy một lần trên cùng dữ liệu. Tạo các mã từ `KH00001` đến `KH25000`, nhân đôi danh sách rồi xáo bằng `Random(15)` trước khi bấm giờ. Máy đo dùng Python 3.14.5, Windows 11, CPU Intel x64 (Family 6, Model 186), 16 bộ xử lý logic.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã AI | Quyết định | Lý do |
|---|---|---|
| `for b in buyers` | Sửa | Duyệt bản sao đã chuẩn hóa. |
| `buyers.count(b) > min_orders` | Sửa | Giữ `count()`, đếm trên mã đã chuẩn hóa và dùng `>=`. |
| `b not in result` và `append` | Giữ | Kiểm tra trùng trước khi đếm. Mỗi khách xuất hiện tối đa một lần trong kết quả. |
| `return result` | Giữ | Sắp xếp danh sách trước khi trả về. |
| Lời giải thích `O(n), O(1)` | Loại bỏ | `count()` quét lại danh sách nhiều lần. Bản sửa có thêm bản sao đã chuẩn hóa. |

## 5. Giải pháp thứ hai

Chuẩn hóa và sắp xếp một bản sao để các đơn của cùng khách nằm liền nhau. Duyệt theo nhóm, lấy độ dài nhóm làm số đơn. Các mã đủ ngưỡng tự xuất hiện theo thứ tự tăng dần.

```text
mã_đã_xếp ← sắp xếp bản sao các mã đã chuẩn hóa
kết_quả ← []
Với từng nhóm mã giống nhau liên tiếp trong mã_đã_xếp
    Nếu số phần tử của nhóm >= min_orders
        Thêm mã của nhóm vào kết_quả
Trả về kết_quả
```

| Tiêu chí | Mã dùng count() đã sửa | Sắp xếp và đếm theo nhóm |
|---|---|---|
| Thời gian | `O(n²)` | `O(n log n)` |
| Bộ nhớ phụ | `O(n)` cho bản sao chuẩn hóa | `O(n)` cho bản sao đã xếp |
| Đo với 50.000 đơn | **33,927 giây** | **0,022 giây** |
| Dễ đọc | Ngắn, dùng trực tiếp `count()` | Cần theo dõi đầu và cuối mỗi nhóm |
| Phù hợp | Dùng được với 100 đơn, chậm với 50.000 đơn | Dùng được với 100 đơn và đáp ứng 50.000 đơn |

Chọn `loyal_customers_fast` cho báo cáo quý vì cho cùng kết quả và hoàn thành nhanh hơn với 50.000 đơn.
