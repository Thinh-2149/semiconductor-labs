# Tầng nối tiếp BJT

Transistor NPN đệm mốc Zener. Tăng tải làm VBE lớn hơn và điện áp đầu ra giảm. Dòng tải được giới hạn khi điện áp còn thấp.

- Dòng tải 5 mA → Áp ở 10 V 4.50165 V
- Dòng tải 25 mA → Áp ở 10 V 4.45942 V
- Dòng tải 50 mA → Áp ở 10 V 4.44071 V

Run ngspice -n -b source.cir in each case folder. Full checks in analog.py.
