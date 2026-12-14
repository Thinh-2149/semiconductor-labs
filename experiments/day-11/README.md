# Linh kiện và CMOS · Đợt 11 · 14/12/2026

Mở `Day-11-Devices-CMOS-Review.html` để xem 10 góc thí nghiệm. Mỗi bài có trang HTML riêng và liên kết mở bài cùng cặp.
Mỗi ca có netlist `.cir`, log ngspice, trace nguyên gốc `trace.txt` và số liệu sau xử lý `derived.csv`.
HTML dùng các điểm mô phỏng đã lấy mẫu để giữ kích thước gọn. Chỉ số tính từ trace gốc.

| Bài | Tham số quét | Ca | Điểm ngspice |
|---|---|---:|---:|
| Đo VTH từ √ID | VDS | 3 | 543 |
| Điểm gối và điện trở ra | VGS | 3 | 543 |
| Dịch ngưỡng do body bias | VSB | 4 | 724 |
| Bản đồ gm/ID theo bề rộng kênh | W | 4 | 724 |
| Điện trở vi sai diode | RS | 3 | 600 |
| Xung phục hồi ngược diode | TT | 3 | 11215 |
| Biên nhiễu inverter theo VDD | VDD | 4 | 3304 |
| Năng lượng đóng cắt theo tải | CL | 3 | 6660 |
| Dòng chồng dẫn theo slew | Rise/fall | 3 | 6660 |
| Độ trễ inverter theo nhiệt độ | Nhiệt độ | 4 | 8880 |

Cả **34 ca** và **39,853 điểm thô** được tạo bằng ngspice 47. Kiểm tra trong `run.py` gồm phép đối chiếu mô hình MOSFET,
đạo hàm diode, cực trị và thứ tự tích phân năng lượng/điện tích, giao điểm mức điện áp và độ trễ hai cạnh.
MOSFET Level 1 và diode SPICE dùng tham số giáo dục. Không có PDK hoặc số đo thực nghiệm.

## Chạy lại

```sh
python run.py
```

Đặt ngspice trong PATH hoặc trỏ biến `NGSPICE` đến bản thực thi console.
`DAY11_OUTPUT` cho phép chỉ định thư mục kết quả. Các deck là SPICE độc lập:
`ngspice -b circuit.cir` sẽ ghi `trace.txt` trong thư mục hiện hành.
Không có yêu cầu thay đổi repo nguồn hoặc visibility ở đợt này.
