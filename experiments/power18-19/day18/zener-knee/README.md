# Đầu gối Zener

Quét nguồn 0–12 V qua điện trở tới diode Zener 5,1 V và tải 2 kΩ. Tìm vùng điện áp ra ít thay đổi.

- Điện trở nối tiếp 150 Ω → Áp ở 9 V 5.22569 V
- Điện trở nối tiếp 330 Ω → Áp ở 9 V 5.17485 V
- Điện trở nối tiếp 680 Ω → Áp ở 9 V 5.13562 V

Run ngspice -n -b source.cir in each case folder. Full checks in analog.py.
