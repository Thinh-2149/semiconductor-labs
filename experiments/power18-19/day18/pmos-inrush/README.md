# Dòng nạp ban đầu

PMOS nạp tụ 1 µF. Gate có tụ 10 nF. Tăng điện trở để mở transistor chậm hơn và giảm dòng đỉnh.

- Điện trở gate 1 kΩ → Đỉnh dòng 235.4326 mA
- Điện trở gate 5 kΩ → Đỉnh dòng 133.85306 mA
- Điện trở gate 20 kΩ → Đỉnh dòng 71.61535 mA

Run ngspice -n -b source.cir in each case folder. Full checks in analog.py.
