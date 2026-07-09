# Mô tả chi tiết yêu cầu xử lý dữ liệu vận hành

## 1. Mục tiêu

Viết chương trình Python để xử lý 12 file dữ liệu vận hành theo tháng, từ `T1.csv` đến `T12.csv`. Chương trình cần tổng hợp dữ liệu theo từng quý, tính toán các chỉ số sản lượng, vẽ biểu đồ và xuất ra một file báo cáo Markdown.

Báo cáo cuối cùng cần giúp người đọc trả lời các câu hỏi:

- Mỗi quý có tổng sản lượng là bao nhiêu?
- Sản lượng theo từng ngày trong quý biến động như thế nào?
- Những ngày nào có sản lượng thấp hơn hoặc gần mức cảnh báo?
- Sản lượng trung bình giữa các tháng trong cùng quý chênh lệch ra sao?

## 2. Dữ liệu đầu vào

Dữ liệu đầu vào gồm 12 file CSV nằm trong thư mục `du_lieu_van_hanh`:

| Tháng | File |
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

Mỗi file CSV có 3 cột:

| Cột | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| `timestamp` | datetime/string | Thời điểm ghi nhận dữ liệu, cách nhau 10 phút |
| `san_luong` | number | Giá trị sản lượng tại thời điểm tương ứng |
| `trang_thai` | string | Trạng thái vận hành dựa trên sản lượng |

Ví dụ dữ liệu:

```csv
timestamp,san_luong,trang_thai
2025-01-01 00:00:00,1400.06,binh_thuong
2025-01-01 00:10:00,1433.23,binh_thuong
2025-01-01 00:20:00,2889.38,cao
```

## 3. Phân chia dữ liệu theo quý

Dữ liệu cần được gom theo 4 quý:

| Quý | Các tháng | File tương ứng |
|---|---|---|
| Quý 1 | Tháng 1, 2, 3 | `T1.csv`, `T2.csv`, `T3.csv` |
| Quý 2 | Tháng 4, 5, 6 | `T4.csv`, `T5.csv`, `T6.csv` |
| Quý 3 | Tháng 7, 8, 9 | `T7.csv`, `T8.csv`, `T9.csv` |
| Quý 4 | Tháng 10, 11, 12 | `T10.csv`, `T11.csv`, `T12.csv` |

## 4. Yêu cầu xử lý dữ liệu

Chương trình cần thực hiện các bước sau:

1. Đọc toàn bộ 12 file CSV.
2. Chuyển cột `timestamp` sang kiểu thời gian.
3. Kiểm tra các cột bắt buộc gồm `timestamp`, `san_luong`, `trang_thai`.
4. Kiểm tra dữ liệu thiếu trong các cột quan trọng.
5. Kiểm tra giá trị `san_luong` có nằm trong khoảng `0` đến `3000`.
6. Thêm các cột phụ để phục vụ thống kê:
   - `ngay`: ngày lấy từ `timestamp`.
   - `thang`: tháng lấy từ `timestamp`.
   - `quy`: quý tương ứng của bản ghi.
7. Gom dữ liệu theo từng quý.
8. Tính toán các chỉ số thống kê theo yêu cầu.
9. Vẽ biểu đồ sản lượng theo ngày cho từng quý.
10. Xuất báo cáo tổng hợp ra file Markdown.

## 5. Chỉ số thống kê cần tính

Với từng quý, cần tính các chỉ số:

| Chỉ số | Cách tính | Ý nghĩa |
|---|---|---|
| Tổng sản lượng quý | Tổng `san_luong` của toàn bộ bản ghi trong quý | Cho biết quy mô sản xuất của quý |
| Sản lượng trung bình quý | Trung bình `san_luong` của toàn bộ bản ghi trong quý | Cho biết mức sản lượng trung bình mỗi lần ghi nhận |
| Sản lượng nhỏ nhất | Giá trị `san_luong` nhỏ nhất trong quý | Phát hiện thời điểm sản lượng thấp |
| Sản lượng lớn nhất | Giá trị `san_luong` lớn nhất trong quý | Phát hiện mức sản lượng cao nhất |
| Số bản ghi | Số dòng dữ liệu trong quý | Kiểm tra độ đầy đủ của dữ liệu |
| Số bản ghi dưới cảnh báo | Số dòng có `san_luong < 1000` | Đánh giá mức độ rủi ro sản lượng thấp |

Ngoài thống kê theo quý, chương trình cần tính sản lượng trung bình theo từng tháng trong quý để so sánh.

## 6. Mức cảnh báo sản lượng

Mức cảnh báo cố định:

```text
1000
```

Ý nghĩa:

- Nếu sản lượng theo ngày thấp hơn `1000`, ngày đó được xem là có sản lượng thấp.
- Trên biểu đồ sản lượng theo ngày của quý, cần vẽ một đường ngang tại mức `1000` để làm đường cảnh báo.

Ghi chú: Vì dữ liệu gốc được ghi nhận mỗi 10 phút, khi vẽ biểu đồ theo ngày cần tổng hợp hoặc lấy trung bình theo ngày. Trong yêu cầu này, biểu đồ sản xuất theo ngày nên dùng **tổng sản lượng theo ngày** để phản ánh sản lượng của cả ngày.

## 7. Biểu đồ cần tạo

Với mỗi quý, cần tạo một biểu đồ sản lượng theo ngày:

- Trục X: ngày trong quý.
- Trục Y: tổng sản lượng theo ngày.
- Đường chính: sản lượng từng ngày.
- Đường cảnh báo: đường ngang tại mức `1000`.
- Tiêu đề biểu đồ: ví dụ `Sản lượng theo ngày - Quý 1`.
- Nhãn trục X: `Ngày`.
- Nhãn trục Y: `Tổng sản lượng`.
- Có chú thích cho đường sản lượng và đường cảnh báo.

Tên file biểu đồ đề xuất:

| Quý | File biểu đồ |
|---|---|
| Quý 1 | `bieu_do_quy_1.png` |
| Quý 2 | `bieu_do_quy_2.png` |
| Quý 3 | `bieu_do_quy_3.png` |
| Quý 4 | `bieu_do_quy_4.png` |

Các biểu đồ nên được lưu trong thư mục:

```text
bao_cao/
```

## 8. So sánh sản lượng trung bình các tháng trong quý

Với từng quý, cần tạo bảng so sánh sản lượng trung bình của 3 tháng trong quý.

Ví dụ cấu trúc bảng:

| Tháng | Sản lượng trung bình | Tổng sản lượng | Số bản ghi |
|---|---:|---:|---:|
| Tháng 1 | 1480.25 | 6607821.50 | 4464 |
| Tháng 2 | 1492.10 | 6016147.20 | 4032 |
| Tháng 3 | 1510.75 | 6743988.00 | 4464 |

Sau bảng, cần có nhận xét ngắn:

- Tháng nào có sản lượng trung bình cao nhất?
- Tháng nào có sản lượng trung bình thấp nhất?
- Chênh lệch giữa tháng cao nhất và thấp nhất là bao nhiêu?

## 9. Kết quả đầu ra

Chương trình cần tạo một file báo cáo Markdown:

```text
bao_cao/bao_cao_san_luong.md
```

File báo cáo cần bao gồm:

1. Tiêu đề báo cáo.
2. Thông tin dữ liệu đầu vào.
3. Bảng tổng quan dữ liệu theo quý.
4. Phần chi tiết cho từng quý:
   - Tổng sản lượng quý.
   - Sản lượng trung bình quý.
   - Sản lượng nhỏ nhất và lớn nhất.
   - Số bản ghi dưới mức cảnh báo.
   - Biểu đồ sản lượng theo ngày.
   - Bảng so sánh sản lượng trung bình các tháng trong quý.
   - Nhận xét ngắn cho quý.
5. Kết luận chung cho cả năm.

## 10. Cấu trúc thư mục đầu ra đề xuất

Sau khi chạy chương trình, thư mục có thể có cấu trúc:

```text
du_lieu_van_hanh/
├── T1.csv
├── T2.csv
├── ...
├── T12.csv
├── xulydulieu.md
└── bao_cao/
    ├── bao_cao_san_luong.md
    ├── bieu_do_quy_1.png
    ├── bieu_do_quy_2.png
    ├── bieu_do_quy_3.png
    └── bieu_do_quy_4.png
```

## 11. Công nghệ và thư viện đề xuất

Nên sử dụng:

- Python: viết chương trình xử lý.
- pandas: đọc, gộp, lọc và thống kê dữ liệu.
- matplotlib: vẽ biểu đồ.
- pathlib: xử lý đường dẫn file.

Ví dụ cài đặt thư viện:

```bash
pip install pandas matplotlib
```

## 12. Tên file chương trình đề xuất

Tên file Python nên đặt là:

```text
xu_ly_du_lieu.py
```

File này nên đặt trong thư mục gốc dự án hoặc trong thư mục `du_lieu_van_hanh`. Nếu đặt trong thư mục gốc, chương trình cần trỏ đúng tới thư mục chứa dữ liệu CSV.

## 13. Luồng xử lý chương trình

Luồng xử lý đề xuất:

```text
Bắt đầu
    Xác định thư mục dữ liệu
    Đọc 12 file CSV
    Kiểm tra dữ liệu đầu vào
    Gộp dữ liệu thành một bảng chung
    Tạo cột ngày, tháng, quý
    Với từng quý:
        Tính tổng sản lượng
        Tính sản lượng trung bình
        Tính min, max
        Đếm số bản ghi dưới cảnh báo
        Tính tổng sản lượng theo ngày
        Vẽ biểu đồ theo ngày
        Tính trung bình sản lượng theo tháng
        Ghi nội dung nhận xét vào báo cáo
    Ghi file báo cáo Markdown
Kết thúc
```

## 14. Giả mã xử lý

```text
data = []

for month in 1..12:
    file = "T" + month + ".csv"
    df = read_csv(file)
    validate_columns(df)
    df["timestamp"] = to_datetime(df["timestamp"])
    df["ngay"] = date(df["timestamp"])
    df["thang"] = month(df["timestamp"])
    df["quy"] = quarter(df["timestamp"])
    append df to data

all_data = concat(data)

for quarter in 1..4:
    quarter_data = filter all_data where quy == quarter
    total = sum(quarter_data["san_luong"])
    average = mean(quarter_data["san_luong"])
    min_value = min(quarter_data["san_luong"])
    max_value = max(quarter_data["san_luong"])
    warning_count = count san_luong < 1000

    daily_data = group by ngay and sum san_luong
    draw line chart daily_data
    add warning line y = 1000
    save chart as PNG

    monthly_average = group by thang and mean san_luong
    write quarter section to markdown report

write final report to bao_cao_san_luong.md
```

## 15. Định dạng báo cáo Markdown

Báo cáo Markdown nên có cấu trúc:

```markdown
# Báo cáo sản lượng vận hành năm 2025

## 1. Tổng quan dữ liệu

## 2. Tổng hợp theo quý

## 3. Chi tiết Quý 1

![Biểu đồ Quý 1](bieu_do_quy_1.png)

## 4. Chi tiết Quý 2

![Biểu đồ Quý 2](bieu_do_quy_2.png)

## 5. Chi tiết Quý 3

![Biểu đồ Quý 3](bieu_do_quy_3.png)

## 6. Chi tiết Quý 4

![Biểu đồ Quý 4](bieu_do_quy_4.png)

## 7. Kết luận
```

## 16. Tiêu chí kiểm tra kết quả

Sau khi chạy chương trình, cần kiểm tra:

| Tiêu chí | Kết quả mong đợi |
|---|---|
| Đọc dữ liệu | Đọc đủ 12 file CSV |
| Số dòng | Tổng số dòng dữ liệu là 52560 |
| Số quý | Có đủ thống kê cho 4 quý |
| Biểu đồ | Có 4 file ảnh biểu đồ tương ứng 4 quý |
| Báo cáo | Có file `bao_cao_san_luong.md` |
| Nội dung báo cáo | Có tổng sản lượng, biểu đồ và bảng so sánh tháng cho từng quý |
| Cảnh báo | Biểu đồ có đường cảnh báo mức 1000 |
| Markdown | File báo cáo có thể xem trực tiếp trong trình đọc Markdown |

## 17. Xử lý lỗi cần có

Chương trình nên xử lý hoặc thông báo rõ trong các trường hợp:

- Thiếu một trong các file `T1.csv` đến `T12.csv`.
- File CSV thiếu cột bắt buộc.
- Cột `timestamp` không chuyển được sang kiểu thời gian.
- Cột `san_luong` có giá trị không phải số.
- Cột `san_luong` có giá trị ngoài khoảng `0` đến `3000`.
- Không tạo được thư mục hoặc file báo cáo.

## 18. Kết luận

File xử lý dữ liệu cần tạo được một quy trình tự động từ dữ liệu CSV đầu vào đến báo cáo Markdown đầu ra. Kết quả báo cáo phải thể hiện rõ tổng sản lượng theo quý, xu hướng sản lượng theo ngày, mức cảnh báo sản lượng và sự khác biệt giữa các tháng trong từng quý.
