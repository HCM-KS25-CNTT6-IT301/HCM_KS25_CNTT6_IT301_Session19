# Phân tích lỗi: báo cáo số phép so sánh

## 1. Chạy tay `merge_dem`

| Vòng | Cặp so sánh | Nhánh | `dem` |
|---|---|---|---:|
| 1 | 10 với 13 | trái | 1 |
| 2 | 14 với 13 | phải | 1 |
| 3 | 14 với 37 | trái | 2 |
| 4 | 29 với 37 | trái | 3 |

Hàm cũ trả 3 nhưng thực hiện 4 phép so sánh. Nhánh phải bị bỏ đếm; tăng `dem` ngay trước `if` để đếm cả hai nhánh.

## 2. Cây chia 5 chuyến

```text
[290,250,310,250,275]
├─ [290,250] => [290] + [250]: trộn 1
└─ [310,250,275] => [310] + [250,275]
   ├─ [250] + [275]: trộn 1
   └─ [310] + [250,275]: trộn 2
Hai nửa đã xếp: [250,290] + [250,275,310]: trộn 4
```

Tổng đúng là 1 + 1 + 2 + 4 = 8. Mã cũ chỉ cộng lần trộn ở nửa trái và lần trộn cuối; các lần ở nửa phải bị bỏ vì thiếu `dem_right` trong tổng. Mã cũ in 2 do phép trộn `[290]` với `[250]` cũng rơi vào nhánh phải nên không tăng bộ đếm.

## 3. Trần và phần nối đuôi

4.000 phần tử chia đôi cần tối đa 12 tầng; trần theo `tầng × n` là 48.000. Số đếm 42.768 thấp hơn trần 5.232. Nối đuôi chỉ chép phần tử còn lại, không so hai phần tử; nếu cộng mỗi phần tử đuôi như phép so sánh, ví dụ 5 chuyến bị tính thành 12 thay vì 8.
