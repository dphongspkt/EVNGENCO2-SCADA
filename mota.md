# Mô tả chi tiết yêu cầu tạo dữ liệu vận hành theo tháng

## 1. Mục tiêu

Xây dựng bộ dữ liệu vận hành giả lập cho năm 2025, được chia thành 12 file CSV tương ứng với 12 tháng trong năm. Mỗi file lưu dữ liệu theo chu kỳ 10 phút, dùng để phục vụ việc phân tích, kiểm thử chương trình hoặc thực hành xử lý dữ liệu thời gian.

## 2. Phạm vi dữ liệu

- Thời gian bắt đầu: `2025-01-01 00:00:00`.
- Thời gian kết thúc: `2025-12-31 23:50:00`.
- Chu kỳ cập nhật: 10 phút/lần.
- Số file cần tạo: 12 file CSV.
- Mỗi file tương ứng với một tháng trong năm 2025.
- Dữ liệu của tháng nào chỉ được lưu trong file của tháng đó.

Năm 2025 không phải năm nhuận, vì vậy tháng 2 có 28 ngày.

## 3. Quy tắc đặt tên file

Các file CSV được đặt tên theo dạng:

```text
TX.csv
```

Trong đó `X` là số thứ tự của tháng.

Danh sách file cần tạo:

| Tháng | Tên file |
|---|---|
| Tháng 1 | `T1.csv` |
| Tháng 2 | `T2.csv` |
| Tháng 3 | `T3.csv` |
| Tháng 4 | `T4.csv` |
| Tháng 5 | `T5.csv` |
| Tháng 6 | `T6.csv` |
| Tháng 7 | `T7.csv` |
| Tháng 8 | `T8.csv` |
| Tháng 9 | `T9.csv` |
| Tháng 10 | `T10.csv` |
| Tháng 11 | `T11.csv` |
| Tháng 12 | `T12.csv` |

## 4. Cấu trúc mỗi file CSV

Mỗi file CSV gồm 3 cột:

| Tên cột | Kiểu dữ liệu | Mô tả |
|---|---|---|
| `timestamp` | datetime/string | Thời điểm ghi nhận dữ liệu, cách nhau 10 phút |
| `san_luong` | number | Sản lượng tại thời điểm tương ứng |
| `trang_thai` | string | Trạng thái vận hành tại thời điểm ghi nhận |

Ghi chú: Yêu cầu ban đầu nêu mỗi file có 3 cột nhưng mới liệt kê `timestamp` và `sản lượng`. Trong bản mô tả chi tiết này, cột thứ ba được đề xuất là `trang_thai` để phản ánh trạng thái vận hành. Nếu không cần cột này, có thể bỏ hoặc thay bằng cột khác theo yêu cầu thực tế.

## 5. Quy định cột `timestamp`

Cột `timestamp` cần tuân thủ các quy định:

- Định dạng khuyến nghị: `YYYY-MM-DD HH:mm:ss`.
- Mỗi bản ghi cách nhau đúng 10 phút.
- Dữ liệu bắt đầu từ `00:00:00` ngày đầu tháng.
- Dữ liệu kết thúc ở `23:50:00` ngày cuối tháng.
- Không được thiếu mốc thời gian trong tháng.
- Không được có mốc thời gian trùng lặp.
- Không được có dữ liệu của tháng khác trong file hiện tại.

Ví dụ:

```text
2025-01-01 00:00:00
2025-01-01 00:10:00
2025-01-01 00:20:00
...
2025-01-31 23:50:00
```

## 6. Quy định cột `san_luong`

Cột `san_luong` thể hiện giá trị sản lượng tại từng thời điểm.

Yêu cầu:

- Giá trị nằm trong khoảng từ `0` đến `3000`.
- Giá trị nhỏ nhất hợp lệ: `0`.
- Giá trị lớn nhất hợp lệ: `3000`.
- Không được để trống.
- Có thể dùng số nguyên hoặc số thực.
- Nếu dùng số thực, nên làm tròn tối đa 2 chữ số thập phân.

Ví dụ giá trị hợp lệ:

```text
0
125.5
1560
2999.75
3000
```

Ví dụ giá trị không hợp lệ:

```text
-1
3000.5
abc
```

## 7. Quy định cột `trang_thai`

Cột `trang_thai` mô tả trạng thái vận hành tương ứng với sản lượng.

Đề xuất các giá trị:

| Giá trị | Ý nghĩa |
|---|---|
| `dung` | Hệ thống dừng hoặc không có sản lượng |
| `thap` | Sản lượng thấp |
| `binh_thuong` | Sản lượng trong vùng hoạt động bình thường |
| `cao` | Sản lượng cao |

Quy tắc gán trạng thái đề xuất:

| Điều kiện sản lượng | Trạng thái |
|---|---|
| `san_luong = 0` | `dung` |
| `0 < san_luong < 800` | `thap` |
| `800 <= san_luong < 2400` | `binh_thuong` |
| `2400 <= san_luong <= 3000` | `cao` |

## 8. Số lượng bản ghi theo từng tháng

Vì dữ liệu được cập nhật mỗi 10 phút, mỗi ngày có:

```text
24 giờ * 6 bản ghi/giờ = 144 bản ghi/ngày
```

Số bản ghi của từng tháng:

| Tháng | Số ngày | Số bản ghi |
|---|---:|---:|
| Tháng 1 | 31 | 4464 |
| Tháng 2 | 28 | 4032 |
| Tháng 3 | 31 | 4464 |
| Tháng 4 | 30 | 4320 |
| Tháng 5 | 31 | 4464 |
| Tháng 6 | 30 | 4320 |
| Tháng 7 | 31 | 4464 |
| Tháng 8 | 31 | 4464 |
| Tháng 9 | 30 | 4320 |
| Tháng 10 | 31 | 4464 |
| Tháng 11 | 30 | 4320 |
| Tháng 12 | 31 | 4464 |
| Tổng cộng | 365 | 52560 |

## 9. Ví dụ nội dung file CSV

Ví dụ một phần nội dung file `T1.csv`:

```csv
timestamp,san_luong,trang_thai
2025-01-01 00:00:00,0,dung
2025-01-01 00:10:00,245.5,thap
2025-01-01 00:20:00,1320.75,binh_thuong
2025-01-01 00:30:00,2520,cao
```

## 10. Yêu cầu khi tạo dữ liệu

Quá trình tạo dữ liệu cần đảm bảo:

- Tạo đủ 12 file CSV.
- Mỗi file có đúng tên theo quy ước.
- Mỗi file có đầy đủ 3 cột: `timestamp`, `san_luong`, `trang_thai`.
- Dữ liệu thời gian liên tục, không bị thiếu mốc 10 phút.
- Giá trị sản lượng luôn nằm trong khoảng `0` đến `3000`.
- Trạng thái vận hành phù hợp với giá trị sản lượng.
- File được lưu ở định dạng CSV, có dòng tiêu đề ở dòng đầu tiên.
- Nội dung file có thể đọc được bằng Excel, pandas hoặc các công cụ xử lý CSV khác.

## 11. Cấu trúc thư mục đề xuất

Nên lưu các file CSV trong thư mục riêng để dễ quản lý:

```text
du_lieu_van_hanh/
├── T1.csv
├── T2.csv
├── T3.csv
├── T4.csv
├── T5.csv
├── T6.csv
├── T7.csv
├── T8.csv
├── T9.csv
├── T10.csv
├── T11.csv
└── T12.csv
```

## 12. Quy trình thực hiện đề xuất

1. Khởi tạo ngày bắt đầu và ngày kết thúc cho từng tháng.
2. Tạo danh sách timestamp với bước nhảy 10 phút.
3. Sinh giá trị `san_luong` trong khoảng `0` đến `3000`.
4. Gán `trang_thai` dựa trên giá trị `san_luong`.
5. Tạo bảng dữ liệu gồm 3 cột.
6. Xuất bảng dữ liệu ra file CSV tương ứng với tháng.
7. Kiểm tra số dòng và khoảng giá trị sau khi tạo file.

## 13. Giả mã xử lý

```text
Với mỗi tháng từ 1 đến 12:
    Xác định ngày đầu tháng
    Xác định ngày cuối tháng
    Tạo danh sách timestamp cách nhau 10 phút

    Với mỗi timestamp:
        Sinh san_luong trong khoảng 0 đến 3000
        Nếu san_luong = 0:
            trang_thai = "dung"
        Nếu 0 < san_luong < 800:
            trang_thai = "thap"
        Nếu 800 <= san_luong < 2400:
            trang_thai = "binh_thuong"
        Nếu 2400 <= san_luong <= 3000:
            trang_thai = "cao"

    Ghi dữ liệu ra file TX.csv
```

## 14. Tiêu chí kiểm tra kết quả

Sau khi tạo dữ liệu, cần kiểm tra:

| Tiêu chí | Kết quả mong đợi |
|---|---|
| Số file | Có đủ 12 file |
| Tên file | Đúng định dạng `T1.csv` đến `T12.csv` |
| Số cột | Mỗi file có đúng 3 cột |
| Cột thời gian | Tăng liên tục mỗi 10 phút |
| Khoảng thời gian | Đúng tháng tương ứng |
| Sản lượng | Luôn nằm trong khoảng `0` đến `3000` |
| Trạng thái | Phù hợp với quy tắc phân loại |
| Tổng số bản ghi | Tổng 12 tháng là 52560 dòng dữ liệu, chưa tính dòng tiêu đề |

## 15. Kết quả mong đợi

Kết quả cuối cùng là một bộ dữ liệu gồm 12 file CSV, mỗi file đại diện cho dữ liệu vận hành của một tháng trong năm 2025. Bộ dữ liệu có thể dùng cho các mục đích:

- Thực hành đọc và xử lý file CSV.
- Phân tích dữ liệu theo thời gian.
- Tính tổng, trung bình, min, max sản lượng theo tháng.
- Vẽ biểu đồ sản lượng theo thời gian.
- Phát hiện khoảng thời gian sản lượng thấp hoặc cao.
- Kiểm thử các bài toán dự báo sản lượng.

## 16. Ghi chú

Nếu yêu cầu thực tế chỉ cần 2 cột, cấu trúc file có thể rút gọn còn:

```csv
timestamp,san_luong
```

Nếu vẫn giữ yêu cầu 3 cột, cần thống nhất rõ cột thứ ba. Trong tài liệu này, cột thứ ba được chọn là `trang_thai` để tăng ý nghĩa cho dữ liệu vận hành.
