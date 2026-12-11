# Keysight 33500B Series SCPI Command Reference

**Source of truth:** *Keysight Trueform Series Waveform Generator Operating and Service Guide*, part number **33500-90901**, supplied file `usedequipment_33500b_33600a_series_manual.pdf`. All command entries below are documented in that manual. Page numbers refer to **printed manual pages** (PDF page is typically printed page + 1).

## 1. Introduction

This is a **33500B Series** command reference, emphasizing the CSV-to-arbitrary-waveform ATE workflow and including representative documented controls for other waveform modes. It is **not a claim that every model has every option**. In particular, 33509B, 33510B, 33519B, and 33520B are listed without arbitrary-waveform capability as shipped, while 33511B, 33512B, 33521B, and 33522B include arbitrary waveform capability. Some features can be enabled through upgrades. Confirm the exact instrument with `*IDN?` and installed options with `*OPT?` before using option-dependent commands (pages 20–25, 300–301).

The **33500B** name refers to a series, not a unique model. Channel 2 syntax applies only to two-channel models. IQ Player-specific dual-ARB features are **excluded** from the main command tables because they require an optional license.

### SCPI notation

| Rule | Meaning | Example |
|---|---|---|
| Uppercase letters | Minimum accepted abbreviation | `VOLT` |
| Lowercase letters | Remaining letters of long form | `VOLTage` |
| Case | Case-insensitive keywords | `Volt`, `VOLT` |
| `{A\\|B}` | Choose exactly one alternative; braces not transmitted | `{ON\\|OFF}` |
| `[ ... ]` | Optional keyword or argument | `[SOURce1:]` |
| `<value>` | Replace placeholder with a value | `<frequency>` |
| `?` | Query form | `OUTP1?` |
| `;` | Separate commands; use `;:` to restart a different hierarchy | `*RST;*CLS` |

`SOURce1:` is optional for channel 1. `SOURce2:` is only valid on two-channel models. `MINimum`, `MAXimum`, and `DEFault` are special documented numeric selectors where shown.

## 2. Connections

| Connection | Documented details | Printed pages |
|---|---|---:|
| USB | Rear USB instrument interface; front USB port supports removable storage. | 30, 33–34, 154–160 |
| LAN | Rear LAN connector; configure DHCP or manual IP address. | 33–34, 66–68, 154–160 |
| GPIB | Optional on certain models; configure address on instrument. | 20–25, 33–34 |
| SCPI TCP socket | Port **5025** for socket sessions; **5024** for Telnet. | 447–448 |
| Output | Channel BNC; fixed 50 Ω series source impedance. `OUTPut:LOAD` changes expected termination/displayed voltage, not physical series resistance. | 88, 332–333 |
| Trigger | Rear Ext Trig for external triggering or trigger output. | 33–34, 137–141 |
| Identification | `*IDN?` and `*OPT?`. | 300–301 |

## 3. SCPI TABLE

Only command forms and parameter choices explicitly described in the supplied manual are included. A row that combines a command and its query denotes two documented forms, not a literal combined SCPI message. Some rows use `... ?` as table shorthand for the query form of the **same command header**, not a string to transmit.
### 3.1 Identification, status and IEEE-488.2

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `*IDN?` | None | Read manufacturer, model, serial and firmware. | `*IDN?` | 300 |
| `*OPT?` | None | Read installed options. | `*OPT?` | 301 |
| `*RST` | None | Reset settings, not stored ARBs. | `*RST` | 304 |
| `*CLS` | None | Clear event registers and error queue. | `*CLS` | 298 |
| `*OPC` | None | Set operation-complete event when pending operations finish. | `*OPC` | 301 |
| `*OPC?` | None | Wait and return 1 when pending operations complete. | `*OPC?` | 301 |
| `*ESE <enable_value> / *ESE?` | Register mask | Set/query standard event enable. | `*ESE 48` | 299 |
| `*ESR?` | None | Read standard event status. | `*ESR?` | 299 |
| `*SRE <enable_value> / *SRE?` | Register mask | Set/query service-request enable. | `*SRE 24` | 304 |
| `*STB?` | None | Read status byte. | `*STB?` | 305 |
| `*PSC {0\|1} / *PSC?` | 0/1 | Set/query power-on status clear. | `*PSC 0` | 302 |
| `*TST?` | None | Run self-test; 0 pass, 1 fail. | `*TST?` | 306 |
| `*TRG` | None | Bus trigger for burst, sweep, list, ARB advance. | `*TRG` | 305 |
| `*WAI` | None | Wait for pending operations. | `*WAI` | 306 |
| `*SAV {0\|1\|2\|3\|4}` | State slot | Save instrument state. | `*SAV 2` | 303 |
| `*RCL {0\|1\|2\|3\|4}` | State slot | Recall instrument state. | `*RCL 2` | 303 |
| `SYSTem:ERRor?` | None | Read and remove one queued error. | `SYST:ERR?` | 448-449 |

### 3.2 Waveform function, frequency, voltage and output

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `[SOURce[1\|2]:]FUNCtion <function> / FUNCtion?` | SINusoid, SQUare, TRIangle, RAMP, PULSe, PRBS, NOISe, ARB, DC | Set/query waveform function. | `SOUR1:FUNC SIN` | 273 |
| `[SOURce[1\|2]:]FREQuency {<frequency>\|MINimum\|MAXimum\|DEFault} / FREQuency?` | 1 µHz to model/function limit | Set/query standard waveform frequency. | `SOUR1:FREQ 1000` | 261 |
| `[SOURce[1\|2]:]FREQuency:MODE {CW\|LIST\|SWEep\|FIXed} / FREQuency:MODE?` | Mode selector | Select fixed, list or sweep frequency mode. | `SOUR1:FREQ:MODE CW` | 264 |
| `[SOURce[1\|2]:]VOLTage {<amplitude>\|MINimum\|MAXimum\|DEFault}` | Vpp, Vrms, dBm according to UNIT | Set output amplitude. | `SOUR1:VOLT 2` | 410-418 |
| `[SOURce[1\|2]:]VOLTage:OFFSet {<offset>\|MINimum\|MAXimum\|DEFault}` | V; limited by amplitude/load | Set DC offset. | `SOUR1:VOLT:OFFS 1` | 410-418 |
| `[SOURce[1\|2]:]VOLTage:HIGH {<voltage>\|MINimum\|MAXimum\|DEFault}` | V | Set waveform high level. | `SOUR1:VOLT:HIGH 2` | 410-418 |
| `[SOURce[1\|2]:]VOLTage:LOW {<voltage>\|MINimum\|MAXimum\|DEFault}` | V | Set waveform low level. | `SOUR1:VOLT:LOW 0` | 410-418 |
| `[SOURce[1\|2]:]VOLTage:UNIT {VPP\|VRMS\|DBM} / VOLTage:UNIT?` | VPP, VRMS, DBM | Set/query amplitude units. | `SOUR1:VOLT:UNIT VPP` | 419 |
| `[SOURce[1\|2]:]VOLTage:RANGe:AUTO {OFF\|0\|ON\|1\|ONCE} / ...?` | Boolean or ONCE | Set/query output autoranging. | `SOUR1:VOLT:RANG:AUTO ON` | 418 |
| `OUTPut[1\|2] {ON\|1\|OFF\|0} / OUTPut[1\|2]?` | Boolean | Enable/query output connector. | `OUTP1 ON` | 332 |
| `OUTPut[1\|2]:LOAD {<ohms>\|INFinity\|MINimum\|MAXimum\|DEFault} / ...?` | 1 Ω–10 kΩ or INF; default 50 Ω | Set/query expected load impedance (does not change fixed 50 Ω series resistance). | `OUTP1:LOAD INF` | 333 |
| `OUTPut[1\|2]:POLarity {NORMal\|INVerted} / ...?` | Normal/inverted | Invert waveform about offset. | `OUTP1:POL INV` | 334 |
| `OUTPut[1\|2]:MODE {NORMal\|GATed} / ...?` | Normal/gated | Select output gating mode. | `OUTP1:MODE NORM` | 334 |
| `OUTPut:SYNC {ON\|1\|OFF\|0} / OUTPut:SYNC?` | Boolean | Enable/query front-panel sync. | `OUTP:SYNC ON` | 335 |
| `OUTPut[1\|2]:SYNC:MODE {NORMal\|CARRier\|MARKer} / ...?` | Sync mode | Select sync behavior. | `OUTP1:SYNC:MODE MARK` | 336 |
| `[SOURce[1\|2]:]FUNCtion:SQUare:DCYCle {<percent>\|MINimum\|MAXimum} / ...?` | 0.01–99.99%; frequency-limited | Set square duty cycle. | `SOUR1:FUNC:SQU:DCYC 30` | 291 |
| `[SOURce[1\|2]:]FUNCtion:RAMP:SYMMetry {<percent>\|MINimum\|MAXimum\|DEFault} / ...?` | 0–100% | Set ramp symmetry. | `SOUR1:FUNC:RAMP:SYMM 50` | 290 |
| `[SOURce[1\|2]:]FUNCtion:PULSe:WIDTh {<seconds>\|MINimum\|MAXimum\|DEFault} / ...?` | 33500 minimum 16 ns | Set pulse width. | `SOUR1:FUNC:PULS:WIDT 5E-6` | 289 |
| `[SOURce[1\|2]:]FUNCtion:PULSe:DCYCle {<percent>\|MINimum\|MAXimum\|DEFault} / ...?` | Period/edge limited | Set pulse duty cycle. | `SOUR1:FUNC:PULS:DCYC 20` | 285 |
| `[SOURce[1\|2]:]FUNCtion:PULSe:TRANsition[:BOTH] {<seconds>\|MINimum\|MAXimum\|DEFault}` | 33500: 8.4 ns to 1 µs | Set both pulse transition times. | `SOUR1:FUNC:PULS:TRAN 20E-9` | 288 |
| `[SOURce[1\|2]:]FUNCtion:PULSe:TRANsition:LEADing {<seconds>\|MINimum\|MAXimum\|DEFault} / ...?` | Seconds | Set leading edge time. | `SOUR1:FUNC:PULS:TRAN:LEAD 20E-9` | 288 |
| `[SOURce[1\|2]:]FUNCtion:PULSe:TRANsition:TRAiling {<seconds>\|MINimum\|MAXimum\|DEFault} / ...?` | Seconds | Set trailing edge time. | `SOUR1:FUNC:PULS:TRAN:TRA 20E-9` | 288 |
| `[SOURce[1\|2]:]FUNCtion:PRBS:DATA <sequence_type> / ...?` | 33500: PN7, PN9, PN11, PN15, PN20, PN23 | Select PRBS polynomial. | `SOUR1:FUNC:PRBS:DATA PN7` | 282 |
| `[SOURce[1\|2]:]FUNCtion:PRBS:BRATe {<bit_rate>\|MINimum\|MAXimum\|DEFault} / ...?` | Bit/s | Set PRBS bit rate. | `SOUR1:FUNC:PRBS:BRAT 19200` | 281 |
| `[SOURce[1\|2]:]FUNCtion:NOISe:BANDwidth {<bandwidth>\|MINimum\|MAXimum\|DEFault} / ...?` | 1 mHz to instrument limit | Set noise bandwidth. | `SOUR1:FUNC:NOIS:BAND 20000` | 281 |

### 3.3 Arbitrary waveform transfer and playback

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `[SOURce[1\|2]:]DATA:ARBitrary <arb_name>,<values_or_binary_block>` | Name ≤12 chars; floats −1..+1; ASCII 8–65,536 points; binary up to memory limit | Download normalized samples to volatile ARB memory. | `DATA:ARB MYWAVE,-1,-.5,0,.5,1,.5,0,-.5` | 240-241 |
| `[SOURce[1\|2]:]DATA:ARBitrary:DAC <arb_name>,<values_or_binary_block>` | Integer DAC codes ±32767 for data | Download 16-bit integer DAC samples. | `DATA:ARB:DAC MYDAC,-32767,-16384,0,16384,32767,16384,0,-16384` | 240-241 |
| `FORMat:BORDer {NORMal\|SWAPped} / FORMat:BORDer?` | MSB-first / LSB-first | Choose binary block byte order. | `FORM:BORD SWAP` | 260 |
| `[SOURce[1\|2]:]DATA:ATTRibute:AVERage? [<arb_name>]` | Optional name | Read mean sample value. | `DATA:ATTR:AVER? MYWAVE` | 242 |
| `[SOURce[1\|2]:]DATA:ATTRibute:CFACtor? [<arb_name>]` | Optional name | Read crest factor. | `DATA:ATTR:CFAC? MYWAVE` | 242 |
| `[SOURce[1\|2]:]DATA:ATTRibute:POINts? [<arb_name>]` | Optional name | Read point count. | `DATA:ATTR:POIN? MYWAVE` | 243 |
| `[SOURce[1\|2]:]DATA:ATTRibute:PTPeak? [<arb_name>]` | Optional name | Read peak-to-peak of normalized samples. | `DATA:ATTR:PTP? MYWAVE` | 243 |
| `[SOURce[1\|2]:]DATA:VOLatile:CATalog?` | None | List loaded ARBs and sequences. | `DATA:VOL:CAT?` | 246 |
| `[SOURce[1\|2]:]DATA:VOLatile:FREE?` | None | Read available volatile waveform memory. | `DATA:VOL:FREE?` | 246 |
| `[SOURce[1\|2]:]DATA:VOLatile:CLEar` | None; destructive to loaded waveforms | Clear volatile ARB memory. | `DATA:VOL:CLE` | 246 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary <arb_name_or_file> / ...?` | Previously loaded ARB or sequence | Select ARB for playback. | `FUNC:ARB MYWAVE` | 274 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:ADVance {TRIGger\|SRATe} / ...?` | TRIG or SRAT | Select trigger-step or sample-clock playback. | `FUNC:ARB:ADV SRAT` | 275 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:FILTer {NORMal\|STEP\|OFF} / ...?` | Normal, step, off | Select ARB interpolation filter. | `FUNC:ARB:FILT STEP` | 275 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:SRATe {<sample_rate>\|MINimum\|MAXimum\|DEFault} / ...?` | 33500 up to 250 MSa/s; OFF filter ≤62.5 MSa/s | Set ARB sample rate. | `FUNC:ARB:SRAT 1000` | 279 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:FREQuency {<frequency>\|MINimum\|MAXimum\|DEFault} / ...?` | Hz; depends on point count | Set ARB repetition frequency. | `FUNC:ARB:FREQ 1000` | 276 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:PERiod {<period>\|MINimum\|MAXimum\|DEFault} / ...?` | Seconds | Set ARB cycle period. | `FUNC:ARB:PER 0.01` | 276 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:POINts?` | None | Read current ARB sample count. | `FUNC:ARB:POIN?` | 277 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:PTPeak {<voltage>\|MINimum\|MAXimum\|DEFault} / ...?` | Up to 10 Vpp at 50 Ω / 20 Vpp high-Z | Set ARB peak-to-peak amplitude. | `FUNC:ARB:PTP 2` | 278 |
| `[SOURce[1\|2]:]FUNCtion:ARBitrary:SYNChronize` | Two-channel models only | Restart two channel ARBs at first sample. | `FUNC:ARB:SYNC` | 280 |
| `[SOURce[1\|2]:]DATA:SEQuence <block_descriptor>` | IEEE definite-length block | Define an ARB sequence from loaded segments. | `DATA:SEQ #3158...` | 244-245 |

### 3.4 File and nonvolatile waveform storage

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `MMEMory:DOWNload:FNAMe <filename>` | INT:\ or USB:\ path | Select/create destination file. | `MMEM:DOWN:FNAM "INT:\MyWave.arb"` | 328 |
| `MMEMory:DOWNload:DATA <binary_block>` | IEEE block | Write file bytes supplied by PC; overwrites file. | `MMEM:DOWN:DATA #15Hello` | 328 |
| `MMEMory:LOAD:DATA[1\|2] <filename>` | ARB, BARB or SEQ | Load stored waveform into volatile memory. | `MMEM:LOAD:DATA "INT:\MyWave.arb"` | 329 |
| `MMEMory:STORe:DATA[1\|2] <filename>` | ARB, BARB or SEQ | Save loaded waveform and settings. | `MMEM:STOR:DATA "INT:\MYWAVE.arb"` | 330 |
| `MMEMory:CATalog[:ALL]? [<folder>]` | Optional folder | List stored files. | `MMEM:CAT? "INT:\"` | 323 |
| `MMEMory:CATalog:DATA:ARBitrary? [<folder>]` | Optional folder | List stored ARBs and sequences. | `MMEM:CAT:DATA:ARB? "INT:\BuiltIn"` | 324 |
| `MMEMory:CDIRectory <folder> / MMEMory:CDIRectory?` | INT:\ or USB:\ | Set/query default directory. | `MMEM:CDIR "INT:\"` | 326 |
| `MMEMory:MDIRectory <folder>` | Folder path | Create folder. | `MMEM:MDIR "MyData"` | 326 |
| `MMEMory:RDIRectory <folder>` | Empty folder | Remove folder. | `MMEM:RDIR "MyData"` | 326 |
| `MMEMory:DELete <filename>` | Filename/wildcard; destructive | Delete file. | `MMEM:DEL "INT:\old.arb"` | 327 |
| `MMEMory:UPLoad? <filename>` | File path | Read file back as IEEE binary block. | `MMEM:UPL? "INT:\MyWave.arb"` | 330 |

### 3.5 Trigger, burst, sweep, list and synchronization

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `TRIGger[1\|2]:SOURce {IMMediate\|EXTernal\|TIMer\|BUS}` | Trigger mode | Select trigger source. | `TRIG1:SOUR BUS` | 404-407 |
| `TRIGger[1\|2]:SLOPe {POSitive\|NEGative}` | Edge | Select external trigger edge. | `TRIG1:SLOP POS` | 404-407 |
| `INITiate[1\|2]:CONTinuous {ON\|1\|OFF\|0} / ...?` | Boolean | Control continuous rearming. | `INIT1:CONT OFF` | 308 |
| `INITiate[1\|2][:IMMediate]` | None | Arm trigger system. | `INIT1` | 309 |
| `ABORt` | None | Abort pending operation. | `ABOR` | 200 |
| `[SOURce[1\|2]:]BURSt:STATe {ON\|1\|OFF\|0}` | Boolean | Enable burst. | `BURS:STAT ON` | 225-230 |
| `[SOURce[1\|2]:]BURSt:MODE {TRIGgered\|GATed}` | Burst mode | Select triggered/gated burst. | `BURS:MODE TRIG` | 225-230 |
| `[SOURce[1\|2]:]BURSt:NCYCles {<num_cycles>\|INFinity\|MINimum\|MAXimum}` | 1–100,000,000 or INF | Set cycles per burst. | `BURS:NCYC 3` | 134, 225-230 |
| `[SOURce[1\|2]:]BURSt:INTernal:PERiod {<seconds>\|MINimum\|MAXimum}` | 33500: 1 µs–8000 s | Set internal burst repetition period. | `BURS:INT:PER 0.02` | 135, 225-230 |
| `[SOURce[1\|2]:]FREQuency:STARt {<frequency>\|MINimum\|MAXimum\|DEFault}` | Hz | Set sweep start. | `FREQ:STAR 50` | 265 |
| `[SOURce[1\|2]:]FREQuency:STOP {<frequency>\|MINimum\|MAXimum\|DEFault}` | Hz | Set sweep stop. | `FREQ:STOP 5000` | 265 |
| `[SOURce[1\|2]:]SWEep:SPACing {LINear\|LOGarithmic}` | Linear/log | Set sweep spacing. | `SWE:SPAC LIN` | 379-381 |
| `[SOURce[1\|2]:]SWEep:TIME {<seconds>\|MINimum\|MAXimum\|DEFault}` | 1 ms–250000 s, mode-dependent | Set sweep duration. | `SWE:TIME 1` | 126, 379-381 |
| `[SOURce[1\|2]:]SWEep:STATe {ON\|1\|OFF\|0}` | Boolean | Enable/disable sweep. | `SWE:STAT ON` | 379-381 |
| `[SOURce[1\|2]:]LIST:FREQuency <freq1>[,<freq2>...] / ...?` | 1–128 frequencies | Set frequency list. | `LIST:FREQ 100,1000,5000` | 311 |
| `[SOURce[1\|2]:]LIST:DWELl {<seconds>\|MINimum\|MAXimum} / ...?` | 1 µs–1000 s | Set list dwell time. | `LIST:DWEL 0.005` | 310 |
| `[SOURce[1\|2]:]MARKer:POINt {<sample_number>\|MINimum\|MAXimum} / ...?` | 4 through N−3 | Set ARB sync marker point. | `MARK:POIN 10` | 315 |

### 3.6 Modulation and display

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `[SOURce[1\|2]:]AM:STATe {ON\|1\|OFF\|0} / ...?` | Boolean | Enable AM. | `AM:STAT ON` | 258 |
| `[SOURce[1\|2]:]FM:STATe {ON\|1\|OFF\|0} / ...?` | Boolean | Enable FM. | `FM:STAT ON` | 258 |
| `[SOURce[1\|2]:]PM:STATe {ON\|1\|OFF\|0} / ...?` | Boolean | Enable PM. | `PM:STAT ON` | 258 |
| `[SOURce[1\|2]:]FSKey:STATe {ON\|1\|OFF\|0} / ...?` | Boolean | Enable FSK. | `FSK:STAT ON` | 258 |
| `[SOURce[1\|2]:]BPSK:STATe {ON\|1\|OFF\|0} / ...?` | Boolean | Enable BPSK. | `BPSK:STAT ON` | 258 |
| `[SOURce[1\|2]:]PWM:STATe {ON\|1\|OFF\|0} / ...?` | Boolean; pulse only | Enable PWM. | `PWM:STAT ON` | 258 |
| `[SOURce[1\|2]:]AM:SOURce {INTernal\|EXTernal\|CH1\|CH2} / ...?` | Source; CH2 only on two-channel models | Set AM modulation source. | `AM:SOUR INT` | 255 |
| `[SOURce[1\|2]:]FM:SOURce {INTernal\|EXTernal\|CH1\|CH2} / ...?` | Source | Set FM modulation source. | `FM:SOUR EXT` | 255 |
| `[SOURce[1\|2]:]FSKey:SOURce {INTernal\|EXTernal} / ...?` | Source | Set FSK source. | `FSK:SOUR INT` | 267 |
| `[SOURce[1\|2]:]FSKey:FREQuency {<frequency>\|MINimum\|MAXimum\|DEFault} / ...?` | Hz | Set FSK hop frequency. | `FSK:FREQ 10000` | 266 |
| `[SOURce[1\|2]:]FSKey:INTernal:RATE {<rate>\|MINimum\|MAXimum} / ...?` | 0.125 mHz–1 MHz | Set FSK rate. | `FSK:INT:RATE 1000` | 267 |
| `DISPlay {ON\|1\|OFF\|0} / DISPlay?` | Boolean | Enable/disable display. | `DISP ON` | 247 |
| `DISPlay:TEXT "<string>" / DISPlay:TEXT?` | Up to 40 characters | Show front-panel text. | `DISP:TEXT "TEST RUNNING"` | 248 |
| `DISPlay:TEXT:CLEar` | None | Clear display message. | `DISP:TEXT:CLE` | 248 |
| `DISPlay:UNIT:ARBRate {SRATe\|FREQuency\|PERiod}` | Display mode | Set ARB rate display units. | `DISP:UNIT:ARBR SRAT` | 249 |
## 4. CSV to ARB waveform: documented workflow

**CSV is a PC-side source format, not the input syntax of `DATA:ARB`.** Parse the file and transmit ordered normalized samples or binary DAC samples. If the CSV has a time column, samples should be equally spaced or resampled. For N points spaced by Δt, sample rate = 1/Δt, waveform period = N × Δt, and repetition frequency = sample rate/N. The manual specifies **8 points minimum** for 33500 Series and **8–65,536 points for ASCII comma-separated download**, while binary transfers can support larger waveforms subject to installed memory (pages 178, 240–241).

### 4.1 Normalized ASCII example

The following is an eight-point **normalized** example, not raw volt values. It spans −1 to +1 and is configured for 2 Vpp centered at 1 V, giving an expected 0–2 V waveform at the correctly configured load.

```text
*CLS
OUTP1 OFF
DATA:ARB MYWAVE,-1,-0.5,0,0.5,1,0.5,0,-0.5
FUNC:ARB MYWAVE
FUNC ARB
FUNC:ARB:ADV SRAT
FUNC:ARB:SRAT 1000
OUTP1:LOAD INF
VOLT:UNIT VPP
VOLT 2
VOLT:OFFS 1
SYST:ERR?
OUTP1 ON
```

**Safety:** `OUTP1 ON` is shown as the final command for an explicitly verified load and output voltage. In automated production tests, do not enable output until the preceding error query returns no error, the DUT voltage limit is checked, and the connected load is known. The above example assumes high-impedance load. Changing load setting alone does not physically change the 50 Ω source resistance.

### 4.2 Binary transfer

Use `DATA:ARB` for 32-bit floating point values in [−1, +1], or `DATA:ARB:DAC` for signed 16-bit DAC codes. The manual requires an IEEE 488.2 definite-length binary block, with `FORMat:BORDer` determining byte order. For 8,000 samples, 16-bit transfer uses 16,000 bytes and float transfer uses 32,000 bytes (pages 240–241, 260). A PyVISA driver should build and send a correctly sized binary block, not encode binary data as a plain comma-separated string.

### 4.3 Persist the waveform

After downloading a named ARB, `MMEMory:STORe:DATA "INT:\MYWAVE.arb"` saves it to internal storage. On a later session, `MMEMory:LOAD:DATA "INT:\MYWAVE.arb"` loads it into volatile memory; select it using `FUNCtion:ARBitrary` and then `FUNCtion ARB`. A stored ARB can contain voltage/sample-rate/filter settings which are restored on selection (pages 274, 329–330).

## 5. Model/option and safety notes

1. Do not send ARB commands to a model lacking arbitrary waveform capability until the relevant upgrade is installed (pages 20–25).
2. A 33500 Series standard volatile ARB memory is 1 MSa/channel; extended memory option raises it to 16 MSa/channel. Actual available memory is queried with `DATA:VOLatile:FREE?` (pages 29, 241, 246).
3. `DATA:VOLatile:CLEar` clears all currently loaded waveform segments for a channel, not only the selected name (page 246).
4. If a waveform name already exists in volatile memory, downloading it again can cause error **+786** (pages 241, 460).
5. `FUNCtion:ARBitrary:FILTer OFF` restricts 33500 sample rate to 62.5 MSa/s, versus the documented maximum 250 MSa/s with an appropriate filter (pages 275, 279).
6. Output voltage depends on actual termination; a 50 Ω load setting with an open-circuit load can produce twice the displayed amplitude/offset (pages 88, 333).
7. The instrument may adjust amplitude, offset, frequency, or timing to stay within limits and issue a settings-conflict error. Read `SYSTem:ERRor?` after configuration (pages 84–88, 448–449).
8. The main tables omit IQP-only balance/skew and dual-file ARB commands. The manual documents those separately on pages 240–241 and 292–295.
9. The command tables are a **documented, task-oriented 33500B reference**, not an exhaustive transcription of the manual's entire SCPI quick reference (pages 425–441). This avoids incorrectly treating all optional or 33600A-specific commands as universally available.

## 6. Manual reference

- **Manufacturer:** Keysight Technologies
- **Document:** *Trueform Series Waveform Generator Operating and Service Guide*
- **Part number:** 33500-90901
- **Models:** 33500 and 33600 Series, with this file filtered for 33500B
- **SCPI language:** 192–196
- **DATA:** 237–246
- **FUNCtion:** 271–295
- **MMEMory:** 319–331
- **OUTPut:** 331–338
- **Trigger:** 404–407
- **Voltage:** 410–418
- **Quick reference:** 425–441
- **Errors:** 448–463
