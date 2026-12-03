# Keithley 2100 SCPI Command Reference

> **Source restriction:** This file is converted only from the command list supplied by the user. The supplied content does not include page numbers or a named programming-manual reference, so no page citations are invented. Commands under **Host-script helpers** are not SCPI instrument commands and are separated accordingly.

## 1. Introduction

This document lists the supplied SCPI commands for the Keithley 2100 6½-digit USB digital multimeter. It covers measurement-function selection, ranges, integration time, configuration, one-shot measurements, triggering, stored readings, calculations, display control, system functions, and IEEE 488.2 common commands.

### 1.1 SCPI syntax rules

| Notation | Meaning | Example |
|---|---|---|
| Uppercase letters | Accepted abbreviated keyword | `SENS:VOLT:DC:RANG` |
| Mixed case | Full keyword; uppercase characters form the abbreviation | `SENSe:VOLTage:DC:RANGe` |
| Case | SCPI commands are generally case-insensitive | `MEAS:VOLT:DC?` |
| `{A\|B}` | Select one required alternative | `{ON\|OFF\|ONCE}` |
| `[ ... ]` | Optional parameter or keyword | `[<range>[,<resolution>]]` |
| `<...>` | Replace with a value | `<count>` |
| `?` | Query the instrument | `SENSe:FUNCtion?` |
| `:` | Separate command hierarchy levels | `TRIGger:SOURce` |
| `;` | Combine commands in one message | `CALC:FUNC NULL;:CALC:STAT ON` |
| `*` | IEEE 488.2 common command | `*IDN?` |

### 1.2 Function names

`VOLTage:DC`, `VOLTage:AC`, `CURRent:DC`, `CURRent:AC`, `RESistance`, `FRESistance`, `FREQuency`, `PERiod`, `TEMPerature`, `CONTinuity`, and `DIODe`.

## 2. Connections

The supplied command list does not document the physical connection procedure, VISA resource format, USB driver installation, terminator, timeout, or interface settings. Those details must be taken from the official Keithley 2100 user/programming manual and must not be inferred from this command list.

The `SYSTem:REMote` and `SYSTem:LOCal` commands control remote/local mode after communication has been established.

## 3. SCPI TABLE

### 3.1 SENSe subsystem

| CMD | Range / Parameters | Function | Sample | Manual reference |
|---|---|---|---|---|
| `SENSe:FUNCtion "<function>"` | `VOLTage:DC`, `VOLTage:AC`, `CURRent:DC`, `CURRent:AC`, `RESistance`, `FRESistance`, `FREQuency`, `PERiod`, `TEMPerature`, `CONTinuity`, `DIODe` | Select active measurement function. | `SENS:FUNC "VOLT:DC"` | Not supplied |
| `SENSe:FUNCtion?` | None | Return active function as a quoted string. | `SENS:FUNC?` | Not supplied |
| `SENSe:VOLTage:DC:RANGe <range>` | `MIN`, `MAX`, `DEF`, `100mV`, `1V`, `10V`, `100V`, `1000V` | Set manual DC-voltage range. | `SENS:VOLT:DC:RANG 10V` | Not supplied |
| `SENSe:VOLTage:AC:RANGe <range>` | `MIN`, `MAX`, `DEF`, `100mV`, `1V`, `10V`, `100V`, `750V` | Set manual AC-voltage range. | `SENS:VOLT:AC:RANG 1V` | Not supplied |
| `SENSe:CURRent:DC:RANGe <range>` | `MIN`, `MAX`, `DEF`, `100uA`, `1mA`, `10mA`, `100mA`, `1A`, `3A`, `10A` | Set manual DC-current range. | `SENS:CURR:DC:RANG 100mA` | Not supplied |
| `SENSe:CURRent:AC:RANGe <range>` | `MIN`, `MAX`, `DEF`, `100uA`, `1mA`, `10mA`, `100mA`, `1A`, `3A`, `10A` | Set manual AC-current range. | `SENS:CURR:AC:RANG 1A` | Not supplied |
| `SENSe:RESistance:RANGe <range>` | `MIN`, `MAX`, `DEF`, `100`, `1E3`, `10E3`, `100E3`, `1E6`, `10E6`, `100E6`, `1E9` | Set manual two-wire resistance range. | `SENS:RES:RANG 10E3` | Not supplied |
| `SENSe:FRESistance:RANGe <range>` | Same supplied values as `RESistance` | Set manual four-wire resistance range. | `SENS:FRES:RANG 1E3` | Not supplied |
| `SENSe:VOLTage:DC:RANGe:AUTO {ON\|OFF}` | Boolean | Enable/disable DC-voltage autoranging. | `SENS:VOLT:DC:RANG:AUTO ON` | Not supplied |
| `SENSe:VOLTage:AC:RANGe:AUTO {ON\|OFF}` | Boolean | Enable/disable AC-voltage autoranging. | `SENS:VOLT:AC:RANG:AUTO ON` | Not supplied |
| `SENSe:CURRent:DC:RANGe:AUTO {ON\|OFF}` | Boolean | Enable/disable DC-current autoranging. | `SENS:CURR:DC:RANG:AUTO OFF` | Not supplied |
| `SENSe:RESistance:RANGe:AUTO {ON\|OFF}` | Boolean | Enable/disable two-wire resistance autoranging. | `SENS:RES:RANG:AUTO ON` | Not supplied |
| `SENSe:VOLTage:DC:NPLC <nplc>` | `0.02`, `0.1`, `1`, `10`, `MIN`, `MAX` | Set DC-voltage integration time in power-line cycles. | `SENS:VOLT:DC:NPLC 10` | Not supplied |
| `SENSe:CURRent:DC:NPLC <nplc>` | `0.02`, `0.1`, `1`, `10`, `MIN`, `MAX` | Set DC-current integration time. | `SENS:CURR:DC:NPLC 1` | Not supplied |
| `SENSe:RESistance:NPLC <nplc>` | `0.02`, `0.1`, `1`, `10`, `MIN`, `MAX` | Set two-wire resistance integration time. | `SENS:RES:NPLC 10` | Not supplied |
| `SENSe:FRESistance:NPLC <nplc>` | `0.02`, `0.1`, `1`, `10`, `MIN`, `MAX` | Set four-wire resistance integration time. | `SENS:FRES:NPLC 10` | Not supplied |
| `SENSe:VOLTage:DC:RESolution <resolution>` | `MIN`, `MAX`, `DEF` | Set DC-voltage measurement resolution. | `SENS:VOLT:DC:RES DEF` | Not supplied |
| `SENSe:DETector:BANDwidth <bandwidth>` | `3`, `20`, `200` Hz | Select AC filter: slow, medium, or fast. | `SENS:DET:BAND 3` | Not supplied |
| `SENSe:ZERO:AUTO <state>` | `ON`, `OFF`, `ONCE` | Set autozero mode. | `SENS:ZERO:AUTO ONCE` | Not supplied |
| `SENSe:UNIT <unit>` | `Cel`, `Far`, `K` | Select temperature unit. | `SENS:UNIT Cel` | Not supplied |

> **Validation note:** The supplied list includes 10 A current ranges and 1 GΩ resistance ranges. These exceed the ranges stated in the supplied Keithley 2100 datasheet. Verify these entries against the official Model 2100 programming manual or the actual instrument before using them.

### 3.2 CONFigure subsystem

The supplied syntax shows both range and resolution. A practical normalized form is `CONFigure:<function> [<range>[,<resolution>]]`; omission rules must be verified against the official manual.

| CMD | Range / Parameters | Function | Sample | Manual reference |
|---|---|---|---|---|
| `CONFigure:VOLTage:DC <range>,<resolution>` | Range: `AUTO`, `MIN`, `MAX`, `DEF`, `100mV`, `1V`, `10V`, `100V`, `1000V`; resolution: `MIN`, `MAX`, `DEF` | Configure DC voltage. | `CONF:VOLT:DC 10V,DEF` | Not supplied |
| `CONFigure:VOLTage:AC <range>,<resolution>` | Range through `750V`; resolution: `MIN`, `MAX`, `DEF` | Configure AC voltage. | `CONF:VOLT:AC 1V,DEF` | Not supplied |
| `CONFigure:CURRent:DC <range>,<resolution>` | Supplied current range list; resolution: `MIN`, `MAX`, `DEF` | Configure DC current. | `CONF:CURR:DC 100mA,DEF` | Not supplied |
| `CONFigure:CURRent:AC <range>,<resolution>` | Supplied current range list; resolution: `MIN`, `MAX`, `DEF` | Configure AC current. | `CONF:CURR:AC 1A,DEF` | Not supplied |
| `CONFigure:RESistance <range>,<resolution>` | Supplied resistance range list; resolution: `MIN`, `MAX`, `DEF` | Configure two-wire resistance. | `CONF:RES 10E3,DEF` | Not supplied |
| `CONFigure:FRESistance <range>,<resolution>` | Supplied resistance range list; resolution: `MIN`, `MAX`, `DEF` | Configure four-wire resistance. | `CONF:FRES 1E3,DEF` | Not supplied |
| `CONFigure:FREQuency <range>,<resolution>` | Range: `AUTO`, `MIN`, `MAX`, `DEF`; resolution: `MIN`, `MAX`, `DEF` | Configure frequency. | `CONF:FREQ AUTO,DEF` | Not supplied |
| `CONFigure:PERiod <range>,<resolution>` | Range: `AUTO`, `MIN`, `MAX`, `DEF`; resolution: `MIN`, `MAX`, `DEF` | Configure period. | `CONF:PER AUTO,DEF` | Not supplied |
| `CONFigure:TEMPerature` | None | Configure temperature. | `CONF:TEMP` | Not supplied |
| `CONFigure:CONTinuity` | None | Configure continuity. | `CONF:CONT` | Not supplied |
| `CONFigure:DIODe` | None | Configure diode test. | `CONF:DIOD` | Not supplied |
| `CONFigure?` | None | Return current function/configuration. | `CONF?` | Not supplied |

### 3.3 MEASure subsystem

| CMD | Range / Parameters | Function | Sample | Manual reference |
|---|---|---|---|---|
| `MEASure:VOLTage:DC? <range>,<resolution>` | Range: `AUTO`, `MIN`, `MAX`, `DEF`; resolution: `MIN`, `MAX`, `DEF` | Configure and return one DC-voltage reading in volts. | `MEAS:VOLT:DC? AUTO,DEF` | Not supplied |
| `MEASure:VOLTage:AC? <range>,<resolution>` | Same selectors | Return one AC-voltage reading in volts. | `MEAS:VOLT:AC? AUTO,DEF` | Not supplied |
| `MEASure:CURRent:DC? <range>,<resolution>` | Same selectors | Return one DC-current reading in amperes. | `MEAS:CURR:DC? AUTO,DEF` | Not supplied |
| `MEASure:CURRent:AC? <range>,<resolution>` | Same selectors | Return one AC-current reading in amperes. | `MEAS:CURR:AC? AUTO,DEF` | Not supplied |
| `MEASure:RESistance? <range>,<resolution>` | Same selectors | Return one two-wire resistance reading in ohms. | `MEAS:RES? AUTO,DEF` | Not supplied |
| `MEASure:FRESistance? <range>,<resolution>` | Same selectors | Return one four-wire resistance reading in ohms. | `MEAS:FRES? AUTO,DEF` | Not supplied |
| `MEASure:FREQuency? <range>,<resolution>` | Same selectors | Return one frequency reading in hertz. | `MEAS:FREQ? AUTO,DEF` | Not supplied |
| `MEASure:PERiod? <range>,<resolution>` | Same selectors | Return one period reading in seconds. | `MEAS:PER? AUTO,DEF` | Not supplied |
| `MEASure:TEMPerature?` | None | Return one temperature reading. | `MEAS:TEMP?` | Not supplied |
| `MEASure:CONTinuity?` | None | Return one continuity reading in ohms. | `MEAS:CONT?` | Not supplied |
| `MEASure:DIODe?` | None | Return one diode reading in volts. | `MEAS:DIOD?` | Not supplied |

### 3.4 CALCulate subsystem

| CMD | Range / Parameters | Function | Sample | Manual reference |
|---|---|---|---|---|
| `CALCulate:FUNCtion NULL;:CALCulate:STATe ON` | None | Select NULL calculation and enable calculation. | `CALC:FUNC NULL;:CALC:STAT ON` | Not supplied |
| `CALCulate:SCALe:STATe OFF` | None | Disable scaling math. | `CALC:SCAL:STAT OFF` | Not supplied |
| `CALCulate:SCALe:REFerence:AUTO {ON\|OFF}` | Boolean | Enable/disable automatic NULL reference acquisition. | `CALC:SCAL:REF:AUTO ON` | Not supplied |
| `CALCulate:SCALe:DBM:REFerence <resistance>` | `MIN`, `MAX`, `DEF` as supplied | Set dBm reference resistance. | `CALC:SCAL:DBM:REF DEF` | Not supplied |
| `CALCulate:AVERage:MINimum?` | None | Return minimum statistical value. | `CALC:AVER:MIN?` | Not supplied |
| `CALCulate:AVERage:MAXimum?` | None | Return maximum statistical value. | `CALC:AVER:MAX?` | Not supplied |
| `CALCulate:AVERage:AVERage?` | None | Return arithmetic average. | `CALC:AVER:AVER?` | Not supplied |
| `CALCulate:AVERage:COUNt?` | None | Return number of readings in statistics. | `CALC:AVER:COUN?` | Not supplied |
| `CALCulate:LIMit:LOWer <lower>` | `MIN`, `MAX`, `DEF` as supplied | Set lower limit. | `CALC:LIM:LOW DEF` | Not supplied |
| `CALCulate:LIMit:UPPer <upper>` | `MIN`, `MAX`, `DEF` as supplied | Set upper limit. | `CALC:LIM:UPP DEF` | Not supplied |

### 3.5 Trigger, sample, initiate, read, fetch, and data

| CMD | Range / Parameters | Function | Sample | Manual reference |
|---|---|---|---|---|
| `TRIGger:SOURce <source>` | `IMMediate`, `EXTernal`, `BUS` | Select trigger source. | `TRIG:SOUR BUS` | Not supplied |
| `TRIGger:SOURce?` | None | Return trigger source. | `TRIG:SOUR?` | Not supplied |
| `TRIGger:COUNt <count>` | `MIN`, `MAX`, `DEF`, `INF` | Set accepted trigger count. | `TRIG:COUN 10` | Not supplied |
| `TRIGger:DELay <seconds>` | `MIN`, `MAX`, `DEF` or numeric seconds | Set trigger-to-measurement delay. | `TRIG:DEL 0.1` | Not supplied |
| `TRIGger:DELay:AUTO {ON\|OFF}` | Boolean | Enable/disable automatic trigger delay. | `TRIG:DEL:AUTO ON` | Not supplied |
| `SAMPle:COUNt <count>` | `MIN`, `MAX`, `DEF` or numeric count | Set number of readings per trigger. | `SAMP:COUN 10` | Not supplied |
| `SAMPle:COUNt?` | None | Return sample count. | `SAMP:COUN?` | Not supplied |
| `INITiate` | None | Arm the trigger system and store triggered readings in memory. | `INIT` | Not supplied |
| `READ?` | None | Start a new acquisition and return reading data. | `READ?` | Not supplied |
| `FETCh?` | None | Return readings produced by an initiated acquisition. | `FETC?` | Not supplied |
| `DATA:POINts?` | None | Return number of readings in memory. | `DATA:POIN?` | Not supplied |

### 3.6 SYSTem, DISPlay, and INPut subsystems

| CMD | Range / Parameters | Function | Sample | Manual reference |
|---|---|---|---|---|
| `SYSTem:BEEPer:STATe {ON\|OFF}` | Boolean | Enable/disable beeper. | `SYST:BEEP:STAT OFF` | Not supplied |
| `SYSTem:BEEPer` | None | Sound one beep. | `SYST:BEEP` | Not supplied |
| `SYSTem:ERRor?` | None | Read and clear one queued error. | `SYST:ERR?` | Not supplied |
| `SYSTem:VERSion?` | None | Return supported SCPI version. | `SYST:VERS?` | Not supplied |
| `SYSTem:LOCal` | None | Return to front-panel control. | `SYST:LOC` | Not supplied |
| `SYSTem:REMote` | None | Enter remote control. | `SYST:REM` | Not supplied |
| `DISPlay {ON\|OFF}` | Boolean | Turn front-panel display on/off. | `DISP OFF` | Not supplied |
| `DISPlay:TEXT "<message>"` | Text | Show a message on the display. | `DISP:TEXT "TEST RUNNING"` | Not supplied |
| `DISPlay:TEXT:CLEar` | None | Clear displayed message. | `DISP:TEXT:CLE` | Not supplied |
| `INPut:IMPedance:AUTO <state>` | `ON`, `OFF` | Select automatic input impedance for DC voltage; OFF selects fixed 10 MΩ per supplied content. | `INP:IMP:AUTO ON` | Not supplied |
| `INPut:IMPedance:AUTO?` | None | Query automatic input-impedance state. | `INP:IMP:AUTO?` | Not supplied |

### 3.7 IEEE 488.2 common commands

| CMD | Range / Parameters | Function | Sample | Manual reference |
|---|---|---|---|---|
| `*IDN?` | None | Return manufacturer, model, serial number, and firmware. | `*IDN?` | Not supplied |
| `*RST` | None | Reset instrument settings. | `*RST` | Not supplied |
| `*CLS` | None | Clear event registers and error queue. | `*CLS` | Not supplied |
| `*TST?` | None | Run self-test; supplied response definition: `0` pass, `1` failure. | `*TST?` | Not supplied |
| `*OPC?` | None | Return `1` after pending operations complete. | `*OPC?` | Not supplied |
| `*TRG` | None | Generate a BUS trigger while armed. | `*TRG` | Not supplied |
| `*WAI` | None | Wait for pending operations before processing subsequent commands. | `*WAI` | Not supplied |

## 4. Host-script helpers: not SCPI

The following supplied entries appear to be commands from a web application's automation/scripting layer. They are **not standard SCPI commands sent directly to the Keithley 2100** and must not be implemented in an instrument driver as SCPI messages.

| Script syntax | Purpose |
|---|---|
| `<Output Variable>=<Equation>` | Evaluate an equation in the host script. |
| `wait(<ms>)` | Pause the host script for a number of milliseconds. |
| `save2var <Variable_name>` | Save the last measurement into a host variable. |

## 5. Practical ATE workflows

### 5.1 One-shot DC-voltage measurement

```text
*CLS
CONF:VOLT:DC 10V,DEF
READ?
SYST:ERR?
```

### 5.2 Triggered buffered acquisition

```text
*CLS
CONF:VOLT:DC 10V,DEF
TRIG:SOUR BUS
TRIG:COUN 1
SAMP:COUN 10
INIT
*TRG
*OPC?
DATA:POIN?
FETC?
SYST:ERR?
```

### 5.3 Fast DC measurement setup

```text
SENS:FUNC "VOLT:DC"
SENS:VOLT:DC:RANG 10V
SENS:VOLT:DC:NPLC 0.02
SENS:ZERO:AUTO OFF
READ?
```

Using lower NPLC improves speed but increases noise. Disabling autozero can improve throughput but may increase offset drift.

## 6. Source-quality and validation notes

1. The source is user-supplied web content, not an attached official programming manual.
2. No manual page numbers were supplied, so every table marks the manual reference as `Not supplied`.
3. The current ranges `100 uA`, `1 mA`, and `10 A`, plus the `1 GΩ` resistance range, conflict with the attached Keithley 2100 datasheet ranges. Verify them before implementation.
4. The supplied `MEASure` commands list only `AUTO`, `MIN`, `MAX`, and `DEF` for range arguments, while `CONFigure` lists explicit ranges. Confirm whether explicit numeric ranges are also accepted by `MEASure`.
5. The supplied description says `READ?` returns data without storing it in reading memory. That behavior should be checked against the official programming manual because SCPI DMM implementations commonly define `READ?` as an initiate-plus-fetch sequence.
6. The supplied `CALCulate:FUNCtion NULL;:CALCulate:STATe ON` sequence and `CALCulate:SCALe:STATe OFF` command use different hierarchy paths. Confirm the exact Model 2100 syntax.
7. Use `SYSTem:ERRor?` after setup during driver development and test each command on the actual instrument before freezing a production command map.
