# Mixed-signal · Đợt 12 · 15/12/2026

Mở [gallery V2](https://thinh-2149.github.io/semiconductor-labs/experiments/day-12/) và chọn một bài. Từng bài có trang HTML độc lập và liên kết sang bài cùng cặp.

| Bài | Tham số | Điểm SPICE |
|---|---|---:|
| R–2R dưới tải | R tải | 48 |
| R–2R và thời gian xác lập | C tải | 15063 |
| Glitch khi DAC chuyển 0111 → 1000 | Trễ MSB | 2907 |
| SAR và ngân sách xác lập DAC | Thời gian mỗi bit | 2316 |
| Hiệu chuẩn offset cho SAR | Offset | 3003 |
| SAR đọc mẫu bị droop | R rò | 1593 |
| Vòng hysteresis comparator | Nửa độ rộng hysteresis | 4536 |
| Thời gian tái sinh theo overdrive | Overdrive | 4086 |
| Cửa sổ lấy mẫu track-and-hold | Cửa sổ TRACK | 2514 |
| Dốc sụt áp trong pha HOLD | Dòng rò | 2514 |

**30 ca, 38,580 điểm ngspice**. Kèm 6,912 quyết định SAR cơ sở (128 mẫu × 6 bit × 9 ca).
Ba ca hiệu chuẩn offset còn chạy thêm 2,304 quyết định sau bù và đối chiếu mã với mã lý tưởng.
Các dạng sóng dùng mẫu rút gọn để phát lại. Các chỉ số và bài kiểm thử dùng trace gốc.

## Phương pháp

- R–2R: kiểm tải bằng tương đương Thévenin; kiểm xác lập 1% bằng RC; tích phân glitch ngoài khoảng từ mã 7 tới mã 8.
- SAR: ngspice tạo dữ liệu đáp ứng DAC, ngưỡng comparator hoặc suy giảm mẫu. Python chạy vòng SAR 6 bit.
  DAC trong hai bài offset và droop xem như xác lập tức thời. Hiệu chuẩn dùng đúng ngưỡng đã trích trong cùng cấu hình.
- Comparator: Schmitt dùng công tắc có hysteresis. Bài tái sinh dùng mô hình hồi tiếp dương bậc một với ngưỡng quan sát 0,8 V.
- Track-and-hold: dùng công tắc lý tưởng có Ron/Roff, điện trở và tụ. Kiểm sai số track theo RC và độ dốc hold theo I/C.

Đây là bài mô phỏng giáo dục. Ba bài SAR là mô hình lai SPICE/Python, không phải ADC mức transistor hoàn chỉnh.

## Chạy lại

`python run.py` với ngspice trên PATH. Có thể đặt `NGSPICE` trỏ tới chương trình ngspice console.
Mỗi `case-*.cir` có thể chạy độc lập bằng `ngspice -n -b case-1.cir`.
Mỗi ca cung cấp trace gốc, log, CSV sau xử lý và bảng quyết định SAR nếu có.
