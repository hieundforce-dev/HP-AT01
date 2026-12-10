# PROGRESS — HP-AT01

> Tài liệu dự án nằm trong `docs/`. File này và `TASKS.md` được cập nhật mỗi phiên.

## Trạng thái hiện tại

- Thêm package `hpat/dut/`, fixture YAML và plugin `dut_setting`. Runner gọi vòng đời DUT
  qua `BaseTest.measure()` từng lần lặp. `demo_pmic:v1` chỉ chạy mô phỏng.

- **T09:** Thêm `scope-screenshot` cho TBS2204B. Scope tạo PNG trên USB, ứng dụng tải ảnh
  về PC qua VISA. Đã kiểm tra luồng đọc nhị phân bằng VISA giả lập, chờ xác minh trên bench.

- **T07:** Hai driver VISA DMM dùng chung API chọn mode, đặt dải/NPLC và đọc trung bình theo lô.
  Giữ API đo một lần hiện có. Đọc trung bình ở máy tính từ các mẫu `READ?`.
  Chuỗi lệnh mới cần xác minh trên bench thật.

- **T04 hoàn thành (code + unit test).** FT232H I2C/GPIO qua `ftd2xx` + MPSSE; 65 test pass;
  `bench-check --sim` 7/7 OK; `bench-check` thật báo lỗi D2XX rõ ràng.
- **T05 hoàn thành:** plugin `BaseTest`/registry, CSV validation, repeat runner, result/summary CSV,
  console summary và test item `dummy`; CLI `run`/`sim`/`validate`/`list-tests`.
- **Driver thiết bị (một phần T07-T09):** đã thêm driver VISA GPD-3303S, UT8805E,
  Keithley 2100 và Tektronix TBS2204B; e-load và tích hợp test item chưa xong.
  K2100 dùng command map được cung cấp, chưa xác minh trên bench thật.
- **Đã review PR #1 (doc_upgrade)**: 7 file SCPI processed + 5 PDF; không đổi code.
- Đã đồng bộ tài liệu với phần cứng thực: e-load **Prodigit 3315G** (15 A/60 V/75 W),
  PSU **30 V/3 A**, chỉ 2 kênh lập trình; command map đo K2100 đã có nhưng cần xác minh.
- **T06 hoàn thành:** test item `i2c_reg` ghi/đọc verify trên FT232H thật hoặc sim; địa chỉ
  I2C tách biệt khỏi địa chỉ register trong simulator.
- **Tiếp theo: T07 — DMM drivers** (driver đã có, tích hợp test item tiếp tục sau).
- ⏳ Chưa có FT232H trên máy dev → scan bus thật kiểm tra ở T16.

## Đã hoàn thành

- Vòng 1 — PRD: mục tiêu, phạm vi 8 test item, DUT 1–7 rail (0.5–12 V, 1–20 A), input CSV
  (có cột `repeat`), output CSV + PNG.
- Vòng 2 — Architecture: Python 3.12/.venv, Typer+Rich, PyVISA, `ftd2xx` + MPSSE, pydantic,
  matplotlib, file-based output, sim mode.
- Vòng 3 — Design: CLI 5 lệnh, cấu trúc `runs/<timestamp>/`, CSV UTF-8 BOM không làm tròn,
  waveform lấy bằng SCPI scope, log format.
- Vòng 4 — Rules: ruff, pytest ≥70% core, safety interlocks, cấm hard-code địa chỉ thiết bị.
- **T01:** `.venv`, `requirements.txt` (8 runtime + 3 dev deps), `pyproject.toml` (ruff, pytest,
  `pythonpath`), `.gitignore`, `git init` (chưa commit), `hpat/{__init__,__main__,cli}.py`,
  3 smoke test CLI.
- **T02:** `hpat/core/{errors,config,logging_setup,runfolder}.py`; `config/instruments.yaml`
  (7 role + safety); `run` preflight tạo run folder + log; 23 test pass.
  Thêm dependency `pyyaml` (cần cho YAML config).
- **T03:** `hpat/drivers/{base,registry}.py`, `hpat/drivers/sim/`, `hpat/core/bench.py`;
  `bench-check` in bảng trạng thái, exit code 0/1; 43 test pass.
- **T04:** `hpat/drivers/ft232h_{mpsse,i2c,gpio,driver}.py`; `Ft232hDriver` đăng ký trong
  `REAL_DRIVERS`; I2C 7-bit + register 8-bit, multi-byte, repeated START, ACK/NACK, scan,
  clock stretching (tuỳ chọn), GPIO ACBUS0-7 (input mặc định); fake-transport unit tests;
  `THIRD_PARTY_NOTICES.md` (MIT, `ftdi_mpsse_python`); 65 test pass.
- **T05:** `hpat/tests/` plugin API + registry + runner; CSV plan validation; `dummy` test item;
  UTF-8 BOM result/summary CSV, console summary, repeat + limit evaluation; toàn bộ pytest pass.
- **T06:** plugin `i2c_reg`, required-instrument lifecycle trong CLI, readback so với `expected`,
  CSV kết quả ghi cả expected/read value; sim giữ register riêng theo slave address và register.
- **Tài liệu:** `docs/USER_MANUAL.md` (cài đặt, cấu hình, lệnh, output, an toàn, xử lý sự cố).
- **Review PR #1:** chuẩn hoá tên file processed (`gwinstek_gpd3303s.md`, `prodigit_3315g.md`,
  `tektronix_tbs2000b.md`, `unit_ut8805e.md`, `keithley_2100.md`…); `processed/` là nguồn SCPI
  duy nhất; cập nhật PRD/ARCHITECTURE/TASKS/config theo phần cứng thực.

## Lỗi / Blocker

1. ~~PSU GPD-3303S chỉ 3 A/kênh~~ → **đã chốt:** kẹp 3 A, WARN, ghi `notes` (ADR-12).
2. ~~FT232H dùng pyftdi/libusb~~ → **đã chốt:** dùng `ftd2xx` (D2XX) + MPSSE, sample `ftdi_mpsse_python` (ADR-11).
3. ~~Thiếu tài liệu SCPI~~ → **đã có** trong `docs/instruments/processed/`; **không đọc `raw/`**.
4. **Keithley 2100**: command map đo được cung cấp và driver đã có; cần xác minh cú pháp/range,
   resource và kết nối với thiết bị thật trước khi dùng trên bench.
5. **E-load 3315G giới hạn 75 W**: dòng khả dụng phụ thuộc Vout (12 V → 6,25 A) → validate cả P.
6. **Chỉ 2 kênh PSU**: sequencing tối đa 2 rail; không có PSU thứ 2.
7. Chưa có resource VISA / GPIB address thực tế của bench → điền vào `config/instruments.yaml` ở T16.

## Bước tiếp theo

- Làm **T05 — Plugin framework + runner + results**.

## Ghi chú môi trường

- Máy phát triển hiện tại: Linux, Python 3.10.12, không có `python3-venv`/pip hệ thống →
  đã dùng `get-pip.py --user` + `virtualenv` để tạo `.venv` (chỉ để chạy thử).
- Máy bench mục tiêu: Windows 11 + Python 3.12; dùng `python -m venv .venv` theo README.
- Code viết tương thích Python ≥ 3.10 (`from __future__ import annotations`).

## Nhật ký

| Ngày | Task | Thay đổi |
|---|---|---|
| 2026-11-25 | — | Tạo PRD, ARCHITECTURE, DESIGN, RULES, TASKS, PROGRESS |
| 2026-11-25 | — | Gom 6 file tài liệu vào `docs/`, cập nhật đường dẫn tham chiếu |
| 2026-11-25 | — | Chuyển guide vào `docs/`; tạo `docs/instruments/{raw,processed}` + README quy ước |
| 2026-11-25 | — | Chốt: kẹp PSU 3 A (ADR-12), FT232H dùng `ftd2xx`/MPSSE (ADR-11) |
| 2026-11-25 | T01 | Khung project, CLI 5 lệnh stub, cấu hình ruff/pytest, `.venv`, 3 smoke test pass |
| 2026-11-25 | T02 | Config pydantic + `instruments.yaml`, logging file, run folder, 23 test pass |
| 2026-11-25 | T03 | Driver base (retry + SCPI log), 7 sim driver, `bench-check`, 43 test pass |
| 2026-11-25 | — | Thêm `docs/USER_MANUAL.md` |
| 2026-11-26 | — | Review PR #1: chuẩn hoá docs SCPI, chốt 3315G/75 W, PSU 2 kênh, nguồn SCPI = `processed/` |
| 2026-11-26 | T04 | FT232H MPSSE: I2C (ACK/scan/clock stretching) + GPIO ACBUS, 65 test pass |
| 2026-12-03 | T08 (partial) | Thêm GPD-3303S VISA driver, giới hạn setpoint, serial settings và timing theo manual; 77 pytest pass |
