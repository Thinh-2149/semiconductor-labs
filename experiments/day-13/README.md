# ASIC/RTL · Đợt 13 · 16/12/2026

Sáu cấu trúc carry dùng cùng giao diện ALU. Bộ opcode giữ nguyên tám phép của đợt 9.
Đợt này dùng mạch tổ hợp với hai kích thước 4 bit và 8 bit, bổ sung các cờ carry/no-borrow, overflow và zero.

Mỗi kích thước chạy bốn mệnh đề SAT cho từng cấu trúc. Các mệnh đề kiểm tra kết quả và carry của cộng, kết quả và no-borrow của trừ, sáu phép logic/dịch, và cờ overflow/zero.
Icarus Verilog kiểm tra vét cạn 2.048 vector ở 4 bit, 1.536 vector biên và giả ngẫu nhiên ở 8 bit. Mỗi vector chạy qua sáu DUT. Các demo đọc trace 4 bit đã kiểm thử. Hình minh họa cấu trúc cho thấy đường carry và prefix ở mức logic.

Yosys tổng hợp thành cổng logic generic với `-noabc`. Đếm cổng chỉ phục vụ đối chiếu giữa các biến thể trong cùng quy trình. Đo diện tích theo thư viện, timing và layout nằm ngoài bằng chứng đợt này.

## Chạy lại

Trong thư mục này, dùng Icarus Verilog, vvp, Yosys và Python 3 trên PATH:

```sh
python verify.py --yosys yosys --output rerun
```

Trong `rerun/4` và `rerun/8` có RTL, testbench, fixture, bảng vector, log SAT và netlist.
Trong `studies/equiv-*`, từng thư mục có miter hoàn chỉnh, .ys và log riêng theo mệnh đề. Ở bốn bộ kiểm tra, có thể chạy `yosys -s check-4.ys` hoặc `yosys -s check-8.ys` ngay trong thư mục tương ứng.

[Mở bộ demo đã duyệt](https://thinh-2149.github.io/semiconductor-labs/experiments/day-13/) · [Kiểm tra trình duyệt](browser.log).
