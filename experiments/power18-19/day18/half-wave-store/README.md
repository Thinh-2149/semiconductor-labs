# Nửa chu kỳ

Một diode nạp tụ từ nguồn sin 1 kHz. Tụ cấp dòng cho tải 1 kΩ giữa hai đỉnh. Đo gợn trong hai chu kỳ cuối.

- Tụ lọc 1 µF → Gợn áp 2.48181 V
- Tụ lọc 4.7 µF → Gợn áp 0.74156 V
- Tụ lọc 10 µF → Gợn áp 0.3613 V

Run ngspice -n -b source.cir in each case folder. Full checks in analog.py.
