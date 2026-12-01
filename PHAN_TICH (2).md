# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| parse_hour(text) | text: str | int | Bẫy 1: 9; Bẫy 2: None ; Bẫy 3–5: không áp dụng trực tiếp. |
| count_by_hour(times) | times: list[str]  | tuple[list[int], int] | Bẫy 1: counts[9] += 1; Bẫy 2: invalid_count += 1; Bẫy 3–4: chỉ đếm; Bẫy 5: ([0]*24, n). |
| peak_hour_message(times) | times: list[str] / iterable | str | Bẫy 1: tính giờ 9; Bẫy 2: cộng lỗi; Bẫy 3: chọn giờ sớm hơn; Bẫy 4: báo chưa có đơn hợp lệ. |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Mọi đơn hợp lệ chỉ thuộc một trong 24 giờ và bài toán chỉ cần tổng đơn theo từng giờ cùng số dòng lỗi—không cần lưu từng đơn hay phút chi tiết. Cộng dồn vào 24 ô đếm là đủ cho cả ngày.

Với kịch bản chạy thử ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "20:01", "07:60", "abc"] :

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 1 |
| 20` | 3 |
| 21 | 1 |

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra isinstance(text, str).
2. Xóa khoảng trắng hai đầu bằng cleaned = text.strip().
3. Kiểm tra len(cleaned) == 5` và cleaned[2] == ":".
4. Kiểm tra cleaned[:2] và cleaned[3:] đều gồm 2 chữ số (isascii() và isdigit()).
5. Ép kiểu hour = int(...) và minute = int(...).
6. Kiểm tra 0 <= hour <= 23 và 0 <= minute <= 59, trả về hour hoặc None.

**Vì sao phải kiểm tra độ dài và dấu `:` trước khi gọi int()?
Để loại sớm chuỗi sai cấu trúc trước khi cắt lát và ép kiểu, đồng thời tránh các chuỗi có dấu hiệu hoặc ký tự không chuẩn.

## 4. Mã giả của peak_hour_message

HAM peak_hour_message(times):
    counts, invalid_count <- count_by_hour(times)
    best_hour <- -1
    max_orders <- 0

    VOI hour TU 0 DEN 23:
        NEU counts[hour] > max_orders THI:
            max_orders <- counts[hour]
            best_hour <- hour
        KET_THUC
    KET_THUC

    NEU best_hour == -1 HOAC max_orders == 0 THI:
        TRA_VE "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."
    KET_THUC

    hh <- dinh_dang_2_chu_so(best_hour)
    TRA_VE "Giờ cao điểm: " + hh + ":00 - " + hh + ":59 (" + max_orders + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."
KET_THUC



## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp:
Thời gian: 24 ô đếm chỉ tốn O(n), nhanh hơn cách lưu list rồi sắp xếp tốn O(n log n) khi có nhiều đơn.
Bộ nhớ phụ: 24 ô đếm luôn là O(1) cố định, còn cách lưu tất cả giờ vào list tốn O(n) theo số đơn.

## 6. Thêm khung giờ vắng nhất
Độ phức tạp: Không đổi — chỉ quét thêm trên 24 ô cố định (O(24) = O(1)), nên thời gian vẫn là O(n) và bộ nhớ phụ vẫn là O(1).
