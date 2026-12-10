# USER MANUAL — HP-AT01

Hướng dẫn sử dụng phần mềm test tự động PMIC (HP-AT01) trên bench.
Tài liệu kỹ thuật nội bộ: [`ARCHITECTURE.md`](ARCHITECTURE.md), [`DESIGN.md`](DESIGN.md).

---

## 1. Phần mềm làm gì

- Chạy các bài test PMIC theo **file CSV** (mỗi bài test một format riêng).
- Điều khiển PSU, electronic load, oscilloscope, DMM qua **PyVISA**; I2C/GPIO qua **FT232H (ftd2xx)**.
- Xuất **CSV kết quả** + **ảnh waveform PNG** vào một thư mục run riêng.
- Chạy được **chế độ giả lập (sim)** khi không có bench.

## 2. Trạng thái phiên bản

Bản hiện tại đã xong T01–T05, gồm runner CSV và test item `dummy` để kiểm chứng
repeat, giới hạn PASS/FAIL và tổng hợp kết quả. Các test item PMIC và e-load thật
chưa triển khai (xem [`TASKS.md`](TASKS.md)). K2100 chưa xác minh trên bench.

| Lệnh | Trạng thái |
|---|---|
| `hpat --help`, `--version` | ✅ hoạt động |
| `hpat list-tests` | ✅ hoạt động (`dummy`) |
| `hpat bench-check [--sim]` | ✅ hoạt động (driver thật FT232H, GPD-3303S, UT8805E, Keithley 2100, TBS2204B; e-load đang chờ) |
| `hpat run <plan.csv>` | ✅ chạy plugin đã đăng ký và ghi CSV kết quả |
| `hpat sim <plan.csv>` | ✅ chạy plugin ở chế độ simulation |
| `hpat validate <plan.csv>` | ✅ kiểm tra schema và số lần đo |

## 3. Yêu cầu hệ thống

| Hạng mục | Yêu cầu |
|---|---|
| OS | Windows 11 (máy bench) |
| Python | 3.12 khuyến nghị (tối thiểu 3.10) |
| Phần mềm | NI-VISA + NI-488.2 (GPIB), driver D2XX cho FT232H |
| Kết nối | PSU USB, e-load GPIB (NI GPIB-USB-HS), scope USB/LAN, DMM USB |

## 4. Cài đặt

### 4.1 Windows

```powershell
cd HP-AT01

python -m venv .venv
.venv\Scripts\Activate.ps1

pip install -U pip
pip install -r requirements.txt
pip install -e .          # tạo lệnh `hpat`
```

Nếu PowerShell chặn script:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Không muốn activate:

```powershell
.venv\Scripts\python.exe -m hpat --help
```

### 4.2 Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

### 4.3 VS Code

1. `File → Open Folder…` → chọn thư mục `HP-AT01`.
2. `Ctrl+Shift+P` → **Python: Select Interpreter** → chọn `.venv`.
3. Mở Terminal trong VS Code và chạy lệnh `hpat ...`.

### 4.4 Driver thiết bị

| Thiết bị | Cần cài | Kiểm tra |
|---|---|---|
| Tất cả VISA | NI-VISA (kèm NI MAX) | `python -m visa info` |
| E-load GPIB | NI-488.2 + GPIB-USB-HS | NI MAX → Devices |
| FT232H | FTDI D2XX (CDM) | `python -c "import ftd2xx; print(ftd2xx.listDevices())"` |
| FT232H | **Gỡ VCP** cho thiết bị FT232H (D2XX và VCP không bind cùng lúc) | Device Manager |

### API driver PSU, DMM và scope

- `GwinstekGpd3303sDriver` cung cấp `set_voltage()`, `set_current_limit()`,
  `get_voltage_setpoint()`, `get_current_limit()`, `measure_voltage()`,
  `measure_current()` và `set_output()`. Output là lệnh global cho CH1/CH2/CH3;
  CH1/CH2 giới hạn theo cấu hình, tối đa 30 V/3 A mỗi kênh. `set_tracking_mode()`
  luôn tắt output trước khi đổi mode. Serial dùng 9600 baud, 8-N-1, không flow control.

- `Ut8805EDriver.measure_voltage_dc(measurement_range="AUTO")` và
  `Ut8805EDriver.measure_current_dc(measurement_range="AUTO", terminals="SMALL")` trả về
  giá trị DC theo đơn vị V/A. Khi đo dòng trên 200 mA, chọn `terminals="BIG"`.
  Đo nhiệt độ có thể cấu hình bằng `configure_temperature(probe_type, sensor_type, unit)` rồi
  gọi `read()`, hoặc dùng `measure_temperature(probe_type, sensor_type, unit)` để đo trực tiếp.
  Probe/type được hỗ trợ theo command map UT8805E; unit là `C`, `F` hoặc `K`.
- `TektronixTbs2204bDriver` cung cấp `measure(channel, "VPP"|"VRMS"|"FREQ"|"MEAN")`,
  điều khiển vertical scale/timebase/edge trigger, `acquire_single(channel)` và
  `read_waveform(channel)`. Waveform trả về `time_s`, `values`, `x_unit`, `y_unit`;
  driver chuyển mã mẫu bằng preamble của scope.
- `Keithley2100Driver` hỗ trợ đo AC/DC voltage/current, resistance (2-/4-wire), frequency,
  period, temperature, continuity và diode; `measure_current_from_shunt_dc()` tính dòng từ
  điện áp shunt và `shunt_ohm` trong config. Driver theo command map được cung cấp; xác minh
  cú pháp, range và kết nối trên bench trước khi sử dụng.
- Lệnh SCPI và giới hạn được đối chiếu trong
  [`unit_ut8805e.md`](instruments/processed/unit_ut8805e.md) và
  [`tektronix_tbs2000b.md`](instruments/processed/tektronix_tbs2000b.md),
  [`keithley_2100.md`](instruments/processed/keithley_2100.md).

### Chụp ảnh màn hình scope

Dừng acquisition sau khi waveform cần lưu đã hiển thị. Cắm USB ghi được vào cổng USB host
của TBS2204B và cấu hình kết nối VISA ở role `scope`. Chạy:

```bash
python -m hpat scope-screenshot waveform.png --config config/instruments.yaml
```

Scope lưu PNG vào USB (`USB0`) với tên tự sinh. Chương trình tải ảnh đó qua VISA vào
đường dẫn đã chỉ định trên PC. Ảnh gốc vẫn nằm trên USB. Chọn một tên file PNG mới
trong thư mục đã tồn tại. Trong Python, gọi `scope.save_screenshot(Path("waveform.png"))`
trên driver đã kết nối.

## 5. Cấu hình bench

File: `config/instruments.yaml`. Sửa resource theo bench thật.

```yaml
simulation: false

instruments:
  psu:
    driver: gwinstek_gpd3303s
    resource: "ASRL3::INSTR"      # COM3 nếu dùng cổng ảo
    options:
      channel: 1
      baud_rate: 9600
      max_voltage_v: 30.0         # CH1/CH2: 0-30 V
      max_current_a: 3.0          # CH1/CH2: 3 A

  eload:
    driver: prodigit_3315g
    resource: "GPIB0::5::INSTR"   # địa chỉ GPIB đặt trên mặt máy
    options: {module: 3315G, gpib_address: 5, max_current_a: 15.0, max_power_w: 75.0}

  scope:
    driver: tektronix_tbs2204b
    resource: "USB0::0x0699::0x0000::C000000::INSTR"

  dmm_vin:  {driver: dmm_ut8805e,      resource: "USB0::...::INSTR"}
  dmm_vout: {driver: dmm_keithley2000, resource: "USB0::...::INSTR"}
  dmm_iout: {driver: dmm_keithley2100, resource: "USB0::...::INSTR", options: {shunt_ohm: 0.01}}

  ft232h:
    driver: ft232h
    resource: "FT232H-A"        # nhãn; chọn thiết bị bằng options bên dưới
    options:
      serial: ""                # serial D2XX; rỗng = dùng index
      index: 0
      i2c_frequency_hz: 100000
      clock_stretching: false   # true: bật adaptive clocking (xem mục FT232H)
      timeout_s: 2.0

safety:
  max_voltage_v: 12.0
  max_current_a: 15.0
  max_power_w: 75.0
  settle_ms_default: 200
  power_up_order: [psu, eload]
  power_down_order: [eload, psu]
```

### Các role

| Role | Bắt buộc | Ý nghĩa |
|---|---|---|
| `psu` | ✅ | Nguồn lập trình |
| `eload` | ✅ | Electronic load |
| `scope` | ✅ | Oscilloscope |
| `ft232h` | ✅ | Cầu I2C/GPIO |
| `dmm_vin` | ➖ | DMM đo điện áp vào |
| `dmm_vout` | ➖ | DMM đo điện áp ra |
| `dmm_iout` | ➖ | DMM đo dòng qua shunt |

### Khóa cấu hình

| Khóa | Ý nghĩa |
|---|---|
| `simulation` | `true` → luôn dùng thiết bị giả lập |
| `instruments.<role>.driver` | Tên driver (xem bảng role ở trên) |
| `instruments.<role>.resource` | Resource VISA / serial FTDI |
| `instruments.<role>.options` | Tham số riêng (channel, gpib_address, shunt_ohm, timeout_ms…) |
| `safety.max_voltage_v` / `max_current_a` | Giới hạn tuyệt đối cho mọi rail |
| `safety.max_power_w` | Giới hạn công suất (nếu có) |
| `safety.settle_ms_default` | Thời gian chờ mặc định sau khi đổi điều kiện |
| `safety.power_up_order` / `power_down_order` | Thứ tự bật/tắt thiết bị |

Config sai sẽ báo rõ, ví dụ:

```text
Error: Invalid config 'config/instruments.yaml':
  - safety.max_voltage_v: Input should be greater than 0
```

## 6. FT232H — đấu dây và sử dụng

### 6.1 Cài driver D2XX

1. Cài **FTDI D2XX driver (CDM)** cho Windows 11 (bản có `libftd2xx`/`ftd2xx.dll`).
2. Trong Device Manager, **gỡ VCP** (Virtual COM Port) khỏi FT232H — D2XX và VCP
   không bind cùng lúc.
3. Kiểm tra:

   ```powershell
   python -c "import ftd2xx; print(ftd2xx.listDevices())"
   ```

   Không có thiết bị → kiểm tra cáp USB và driver. Lỗi `libftd2xx` → cài D2XX.

### 6.2 Đấu dây I2C

| FT232H | Nối tới | Ghi chú |
|---|---|---|
| ADBUS0 | SCL | cần pull-up 2.2k–10k lên 3.3 V |
| ADBUS1 | SDA | **nối chung với ADBUS2** tại chân SDA của DUT |
| ADBUS2 | SDA | đường đọc SDA (TDO) |
| GND | GND | mass chung với DUT |

ADBUS1 và ADBUS2 **phải nối với nhau** ở phía DUT (ADBUS1 phát, ADBUS2 đọc).
Đường SCL/SDA dùng open-drain (Drive-Zero) nên **bắt buộc có pull-up**.

GPIO dùng **ACBUS0–ACBUS7** (8 chân), mặc định là input; `set_gpio(pin, level)`
tự chuyển chân thành output. `pin` = 0–7 tương ứng ACBUS0–7.

### 6.3 API driver

```python
ft = bench.instrument("ft232h")       # Ft232hDriver
ft.i2c_write(0x50, 0x10, 0xAB)        # 7-bit address, 8-bit register
value = ft.i2c_read(0x50, 0x10)       # -> int
ft.i2c_write_bytes(0x50, 0x10, [0x01, 0x02])
data = ft.i2c_read_bytes(0x50, 0x10, 2)
found = ft.i2c_scan()                 # [0x20, 0x50, ...]
ft.set_gpio(0, True)                  # ACBUS0 = high
level = ft.read_gpio(0)               # -> bool
```

### 6.4 Clock stretching

Đặt `clock_stretching: true` để bật adaptive clocking của MPSSE. Chỉ dùng khi
DUT thực sự kéo SCL; nếu đấu dây sai, MPSSE có thể chờ SCL mãi và giao dịch bị
timeout. Mặc định tắt.

## 7. Sử dụng

### 7.1 Kiểm tra kết nối bench

```powershell
hpat bench-check --sim                 # dùng thiết bị giả lập
hpat bench-check                       # thiết bị thật
hpat bench-check --verbose             # kèm log SCPI
```

Kết quả: bảng `Role / Driver / Resource / Status / Detail`.
Exit code `0` nếu tất cả OK, `1` nếu có thiết bị lỗi.

### 7.2 Chạy test

```powershell
hpat run <plan.csv> --config config\instruments.yaml --dut-sn SN12345
```

Hiện tại lệnh này:

1. Đọc config và validate plan CSV.
2. Tạo thư mục `runs\<timestamp>_<plan>_<SN>\`.
3. Ghi `logs\run.log`, chạy test item đã đăng ký và ghi `results\<test_item>.csv`
   cùng `results\summary.csv`.

Hiện chỉ có `dummy`, không truy cập thiết bị thật. Dùng `sim` để đánh dấu run
simulation; các test item PMIC sẽ được bổ sung ở các task sau.

### Chạy test theo module DUT

Tạo `demo-plan.csv`:

```csv
test_id,test_item,enabled,repeat,setting,value,limit_min,limit_max
MODE_1,dut_setting,1,2,MODE,2,,
```

Chạy IC mẫu mô phỏng:

```bash
python -m hpat sim demo-plan.csv --dut demo_pmic:v1 --fixture config/fixtures/demo_pmic.yaml
```

Mỗi lần lặp bật DUT, ghi và đọc lại setting, rồi tắt. Run log ghi model/revision và các
giai đoạn bật/tắt. `fixture.json` lưu ánh xạ đã dùng. Plan cũ có thể bỏ hai tùy chọn DUT.
Khi chọn DUT, dùng `dut_setting` cho thao tác theo tên thay vì `i2c_reg` ghi địa chỉ thô.

Để thêm IC, tạo package trong `hpat/dut/` và đăng ký model/revision trong registry.
Khai báo register map và giới hạn theo datasheet, rồi triển khai sequence và xử lý lỗi
qua giao diện `Dut`. Constructor xác thực fixture và giới hạn trước khi mở thiết bị.
`turn_off()` phải xử lý bật nguồn dở dang và xác nhận trạng thái an toàn trước khi trả về.
Thêm test item bằng cách triển khai `measure_dut()` trong plugin.

### 7.3 Các lệnh khác

```powershell
hpat list-tests                        # danh sách test item + cột CSV
hpat validate <plan.csv>               # kiểm tra plan, không tạo run folder
hpat sim <plan.csv> --config config\instruments.yaml
```

### 7.4 Exit code

| Code | Ý nghĩa |
|---|---|
| 0 | Thành công |
| 1 | Lỗi config/plan hoặc có phép đo FAIL |
| 2 | Dành cho lệnh chưa triển khai |

## 8. Output của một lần chạy

```text
runs/2026-11-25_143012_efficiency_buck1_SN12345/
├── plan_copy.csv        # bản sao plan đã chạy
├── results/             # CSV kết quả (mỗi lần đo 1 dòng)
├── waveforms/           # PNG waveform
└── logs/run.log         # log của run
```

- CSV: UTF-8 BOM (mở Excel không lỗi font), dấu phẩy, thập phân `.`.
- Giá trị đo **không làm tròn**; đơn vị ở cột `unit`.
- Log: `HH:MM:SS.mmm LEVEL module — message`; `--verbose` thêm SCPI TX/RX.

## 9. Test plan CSV

Các cột chung là `test_id,test_item,enabled,repeat,limit_min,limit_max`.
Test item `dummy` cần thêm `value,unit`; ví dụ:

```csv
test_id,test_item,enabled,repeat,value,unit,limit_min,limit_max
DUMMY_1,dummy,1,2,1.25,V,1.0,1.5
DUMMY_2,dummy,1,2,2.50,V,2.0,3.0
DUMMY_3,dummy,1,2,3.75,V,3.5,4.0
```

Mỗi dòng bật tạo `repeat` phép đo. `dummy` dùng `value` làm giá trị đo để kiểm
tra runner; `limit_min`/`limit_max` trống nghĩa là không áp dụng giới hạn.

Test item `i2c_reg` cần các cột `address,register,value,expected`; `address` là
slave address I2C 7-bit, `register` là register 8-bit. Ví dụ chạy hai lần:

```csv
test_id,test_item,enabled,repeat,address,register,value,expected,limit_min,limit_max
I2C_CFG1,i2c_reg,1,2,0x50,0x10,0xAB,0xAB,,
```

Mỗi lần lặp ghi `value` qua FT232H, đọc lại rồi so sánh với `expected`. Dùng
`hpat sim <plan.csv> --config config\instruments.yaml` để kiểm tra không cần bus
phần cứng; giá trị đọc sai sẽ tạo dòng FAIL và exit code `1`.

Ví dụ efficiency (schema sẽ chốt ở T10):

```csv
test_id,enabled,rail,vin_v,iout_start_a,iout_stop_a,iout_step_a,repeat,settle_ms,limit_min,limit_max,unit,register_writes
EFF_BUCK1,1,BUCK1,12.0,0.5,3.0,0.5,2,200,85.0,,%,0x21=0x1F
```

- `repeat`: số lần lặp mỗi điểm đo; kết quả có thêm `run_index`.
- `limit_min` / `limit_max`: spec để đánh giá PASS/FAIL.
- `register_writes`: ghi I2C trước khi đo, ví dụ `0x21=0x1F;0x22=0x0A`.

## 10. An toàn khi vận hành

1. Luôn set current limit trước khi bật output.
2. Output PSU và e-load luôn được tắt trong `finally` (kể cả Ctrl+C).
3. Nếu dòng vào yêu cầu > 3 A (giới hạn GPD-3303S): phần mềm **kẹp ở 3 A**,
   in WARN và ghi `notes` vào CSV. Không tự nâng limit.
4. E-load 3315G: kiểm tra cả **15 A**, **60 V** và **75 W** (P = V × I) trước khi bật.
5. Không sửa kết quả hoặc limit để test "pass".

## 11. Xử lý sự cố

| Hiện tượng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| `Config file not found` | Sai đường dẫn `--config` | Kiểm tra `config/instruments.yaml` |
| `missing required instrument roles` | Thiếu role bắt buộc | Thêm `psu`/`eload`/`scope`/`ft232h` |
| `unknown instrument roles` | Gõ sai tên role | Dùng đúng tên trong bảng role |
| `no real implementation yet` | Driver e-load thật chưa có | Dùng `--sim` cho tới khi T08 hoàn thành |
| `cannot open VISA resource` | Sai resource, thiếu NI-VISA, thiết bị đang bận | Kiểm tra NI MAX, đóng phần mềm khác |
| Keithley 2100 không đo được hoặc báo lỗi | Command map/range hoặc kết nối VISA chưa được xác minh trên thiết bị | Kiểm tra resource và manual chính thức; xác minh trên bench trước khi dùng, hoặc dùng UT8805E |
| GPIB không thấy | Thiếu NI-488.2 / sai địa chỉ | Cài NI-488.2, kiểm tra address trên e-load |
| FT232H lỗi mở | Chưa cài D2XX hoặc còn VCP | Cài D2XX, gỡ VCP cho thiết bị |
| `No module named hpat` | Chưa `pip install -e .` và không đứng ở thư mục project | Cài editable hoặc `cd` vào project |
| `No module named pyvisa` | Chưa cài requirements | `pip install -r requirements.txt` |

## 12. Phát triển

```powershell
pytest
ruff check .
ruff format .
```

Quy ước code: xem [`RULES.md`](RULES.md). Tiến độ: [`PROGRESS.md`](PROGRESS.md).

## 13. Giới hạn hiện tại

- Chưa có test item đo thông số PMIC; hiện có `dummy` và `i2c_reg`.
- `dummy` không mở thiết bị; `i2c_reg` dùng FT232H thật hoặc mô phỏng.
- Driver thật: FT232H, GPD-3303S, UT8805E và TBS2204B đã có; e-load đang chờ T08.
- DMM/scope có API điều khiển và mô phỏng; tích hợp vào test item/render waveform vẫn đang làm.
- FT232H: chỉ hỗ trợ I2C 7-bit + register 8-bit; chưa có 10-bit/SMBus PEC.
  Clock stretching phải bật thủ công và phụ thuộc đấu dây.
- Giới hạn phần cứng: PSU 30 V/3 A × 2 kênh (sequencing tối đa 2 rail);
  e-load 3315G 15 A/60 V/75 W.
- Keithley 2100: driver hỗ trợ các phép đo trong command map được cung cấp; chưa xác minh lệnh, range và kết nối trên bench.
- Nguồn SCPI chuẩn: [`instruments/processed/`](instruments/processed/);
  `instruments/raw/` chỉ để lưu trữ PDF gốc.
