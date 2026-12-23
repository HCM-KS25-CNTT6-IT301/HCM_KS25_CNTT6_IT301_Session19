# Phân tích lỗi

## 1

Với ba bến, `range(1, 2)` chỉ chạy `k = 1`: trộn Miền Đông với Miền Tây, được `['05:30', '06:00', '09:15', '13:00', '22:00']`. An Sương không được trộn vì điểm dừng của vòng lặp loại trừ chỉ số cuối.

| Số bến | Các giá trị `k` của mã cũ |
|---:|---|
| 1 | không có |
| 2 | không có |
| 3 | 1 |
| 4 | 1, 2 |

## 2. List mới và các lần trộn
`result = schedules[0]` tạo bí danh, k sao chép. Với một bến, sửa `result` cũng sửa list gốc; lưu ý mã cũ còn mắc lỗi tương tự với đúng hai bến vì vòng lặp không chạy. Khởi tạo `result = []` rồi gọi `merge` cho từng lịch xử lý được cả đầu vào rỗng, đồng thời luôn trả list mới.

