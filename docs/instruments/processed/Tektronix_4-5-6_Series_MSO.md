# Tektronix 4/5/6 Series MSO SCPI Command Reference

**Source:** *4/5/6 Series MSO Programmer Manual*, document **077-1898-05**, September 2026, supplied PDF `4-5-6-Series-MSO_Programmer_077189805.pdf`. Only this PDF was used. Page numbers below are the **printed manual pages**.

## 1. Introduction

This command reference applies to the model families listed on the manual cover: **MSO4XB, MSO5XB, MSO58LP, MSO6XB, and LPD64**. Availability of individual features can depend on model, channel count, installed probes, licenses, and options. The tables record commands with identifiable syntax in the manual; **they do not imply every command is available on every model**. For a production driver, check model/options and error status.

### SCPI syntax conventions

| Rule | Meaning | Example |
|---|---|---|
| Uppercase letters | Short form of command keyword | `ACQ` |
| Mixed case | Full form of keyword | `ACQuire` |
| Case-insensitive | Keyword case does not matter | `ACQ:MODE` |
| `{A\|B}` | Required choice; braces not transmitted | `{SAMple\|AVErage}` |
| `[ ]` | Optional component | `[CH<x>]` |
| `< >` | Required placeholder | `<NR3>` |
| `?` | Query form | `ACQuire:MODe?` |
| `;` | Separate commands in a message | `*CLS;*OPC?` |

The **Sample** column illustrates a command shape, and `<value>` is a placeholder rather than a tested value. Where the original manual uses complex arguments, enumerations, model-specific specifiers or binary blocks, **the sample is illustrative and must be checked against the detailed manual entry before sending**. Do not interpret placeholder substitutions as validated device settings. The exact documented syntax is preserved in **CMD**.

## 2. Connections

The manual documents remote control through **Ethernet and USB**. It describes setting up the communications hardware and the instrument's remote interface in **Getting Started, pages 7–16**, with Ethernet connection starting on page 7 and USB on page 8. The supported connection protocol and message terminator must follow those sections and the controller interface; no generic VISA address is invented here.

## 3. SCPI TABLE

Commands below are organized by the first mnemonic. A command is included only when the manual's alphabetical command entry supplies a **Syntax** block. **Range / Parameters** reproduces the explicitly visible alternatives or argument placeholders; numeric limits often require reading the cited detailed entry's Arguments section.

### 3.1 ACQUIRE (13 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `ACQuire?` | `None (query)` | Queries the current acquisition state. | `ACQuire?` | 214 |
| `ACQuire:CURRAVg?` | `None (query)` | Queries the current number of averages when the acquisition mode is Average. | `ACQuire:CURRAVg?` | 214 |
| `ACQuire:FASTAcq:PALEtte {NORMal\|TEMPerature\|SPECtral\|INVErted}` | `{NORMal\|TEMPerature\|SPECtral\|INVErted}` | Sets or queries the waveform grading for fast acquisition mode. | `ACQuire:FASTAcq:PALEtte NORMal` | 214 |
| `ACQuire:FASTAcq:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the state of fast acquisition mode. | `ACQuire:FASTAcq:STATE <value>` | 215 |
| `ACQuire:FASTAVerage:LIMit <NR1>` | `<NR1>` | Limits the number of averages performed in hardware at 16-bit resolution. | `ACQuire:FASTAVerage:LIMit <value>` | 215 |
| `ACQuire:FASTAVerage:STATE {0\|1\|OFF\|ON}` | `{0\|1\|OFF\|ON}` | Sets or queries the state of HW accelerated averaging. | `ACQuire:FASTAVerage:STATE 0` | 216 |
| `ACQuire:FASTAVerage:STOPafter <NR1>` | `<NR1>` | Limits the total number of averages that will be accumulated. | `ACQuire:FASTAVerage:STOPafter <value>` | 216 |
| `ACQuire:MODe {SAMple\|PEAKdetect\|HIRes\|AVErage\|ENVelope}` | `{SAMple\|PEAKdetect\|HIRes\|AVErage\|ENVelope}` | Sets or queries the acquisition mode. | `ACQuire:MODe SAMple` | 217 |
| `ACQuire:NUMAVg <NR1>` | `<NR1>` | Sets or queries number of acquisitions for an averaged waveform. | `ACQuire:NUMAVg <value>` | 218 |
| `ACQuire:SEQuence:MODe NUMACQs` | `See manual` | In single sequence acquisition, the single sequence stop after count is based | `ACQuire:SEQuence:MODe NUMACQs` | 219 |
| `ACQuire:SEQuence:NUMSEQuence <NR1>` | `<NR1>` | In single sequence acquisition mode, specify the number of acquisitions or | `ACQuire:SEQuence:NUMSEQuence <value>` | 219 |
| `ACQuire:STATE {<NR1>\|OFF\|ON\|RUN\|STOP}` | `{<NR1>\|OFF\|ON\|RUN\|STOP}` | Starts, stops, or returns acquisition state. | `ACQuire:STATE <value>` | 220 |
| `ACQuire:STOPAfter {RUNSTop\|SEQuence}` | `{RUNSTop\|SEQuence}` | Sets or queries whether the acquisition is continuous or single sequence. | `ACQuire:STOPAfter RUNSTop` | 220 |

### 3.2 ACTONEVENT (18 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `ACTONEVent:ENable <NR1>` | `<NR1>` | Enables or disables actions on event (AOE). | `ACTONEVent:ENable <value>` | 221 |
| `ACTONEVent:LIMit {UNLIMITED \|SPECIFY_MAXIMUM}` | `{UNLIMITED \|SPECIFY_MAXIMUM}` | Sets whether the act on event should limit the number of | `ACTONEVent:LIMit UNLIMITED ` | 221 |
| `ACTONEVent:LIMITCount <NR1>` | `<NR1>` | If the number of act on event saves is limited, this command | `ACTONEVent:LIMITCount <value>` | 222 |
| `ACTONEVent:MASKFail:ACTION:SAVEIMAGe:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Save a screen capture when a mask test fails. | `ACTONEVent:MASKFail:ACTION:SAVEIMAGe:STATE ON` | 222 |
| `ACTONEVent:MASKFail:ACTION:SRQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Generates an SRQ event when a mask fails. | `ACTONEVent:MASKFail:ACTION:SRQ:STATE ON` | 223 |
| `ACTONEVent:MASKFail:ACTION:STOPACQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Stops acquisitions when a mask test fails. | `ACTONEVent:MASKFail:ACTION:STOPACQ:STATE ON` | 224 |
| `ACTONEVent:MASKHit:ACTION:SAVEIMAGe:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Saves a screen capture when a mask hit occurs. | `ACTONEVent:MASKHit:ACTION:SAVEIMAGe:STATE ON` | 224 |
| `ACTONEVent:MASKHit:ACTION:SRQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Generates an SRQ event when a mask hit occurs. | `ACTONEVent:MASKHit:ACTION:SRQ:STATE ON` | 225 |
| `ACTONEVent:MASKHit:ACTION:STOPACQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Stops acquisitions when a mask hit occurs. | `ACTONEVent:MASKHit:ACTION:STOPACQ:STATE ON` | 226 |
| `ACTONEVent:MASKPass:ACTION:SRQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Generates an SRQ event when a mask passes. | `ACTONEVent:MASKPass:ACTION:SRQ:STATE ON` | 228 |
| `ACTONEVent:MASKPass:ACTION:STOPACQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Stops acquisitions when a mask test passes. | `ACTONEVent:MASKPass:ACTION:STOPACQ:STATE ON` | 228 |
| `ACTONEVent:MEASUrement:ACTION:SRQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Generates an SRQ event when any measurement triggers | `ACTONEVent:MEASUrement:ACTION:SRQ:STATE ON` | 230 |
| `ACTONEVent:SEARCH:ACTION:SAVEIMAGe:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Saves a screen capture when a search event is found. | `ACTONEVent:SEARCH:ACTION:SAVEIMAGe:STATE ON` | 231 |
| `ACTONEVent:SEARCH:ACTION:SRQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Generates an SRQ event when any search event is found. | `ACTONEVent:SEARCH:ACTION:SRQ:STATE ON` | 232 |
| `ACTONEVent:SEARCH:ACTION:STOPACQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Stops acquisitions when a search event is found. | `ACTONEVent:SEARCH:ACTION:STOPACQ:STATE ON` | 233 |
| `ACTONEVent:TRIGger:ACTION:SAVEIMAGe:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Saves a screen capture on a trigger event from a single | `ACTONEVent:TRIGger:ACTION:SAVEIMAGe:STATE ON` | 233 |
| `ACTONEVent:TRIGger:ACTION:SRQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Generates an SRQ event when a trigger event occurs. | `ACTONEVent:TRIGger:ACTION:SRQ:STATE ON` | 234 |
| `ACTONEVent:TRIGger:ACTION:STOPACQ:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Stops acquisitions on a trigger event from a single sequence | `ACTONEVent:TRIGger:ACTION:STOPACQ:STATE ON` | 235 |

### 3.3 AFG (16 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `AFG:AMPLitude <NR3>` | `<NR3>` | Sets or queries the AFG amplitude in volts, peak to peak. | `AFG:AMPLitude <value>` | 235 |
| `AFG:ARBitrary:SOUrce <QString>` | `<QString>` | Sets or queries the source name for the Arbitrary Waveform. | `AFG:ARBitrary:SOUrce <value>` | 236 |
| `AFG:BURSt:CCOUnt <NR1>` | `<NR1>` | Sets or returns the cycle count for AFG burst mode. | `AFG:BURSt:CCOUnt <value>` | 236 |
| `AFG:FREQuency <NR3>` | `<NR3>` | Sets or queries the AFG frequency, in Hz. | `AFG:FREQuency <value>` | 237 |
| `AFG:FUNCtion {SINE\|SQUare\|PULSe\|RAMP\|NOISe\|DC\|SINC\|GAUSsian\|LORENtz\|ERISe\|EDECAy\|HAVERSINe\|CARDIac\|` | `See manual` | Sets or queries which AFG function to execute. | `AFG:FUNCtion {SINESQUarePULSeRAMPNOISeDCSINCGAUSsianLORENtzERISeEDECAyHAVERSINeCARDIac` | 237 |
| `AFG:HIGHLevel <NR3>` | `<NR3>` | Sets or queries the high level value of the output waveform, in volts. | `AFG:HIGHLevel <value>` | 238 |
| `AFG:LOWLevel <NR3>` | `<NR3>` | Sets or queries the low level value of the output waveform, in volts. | `AFG:LOWLevel <value>` | 239 |
| `AFG:NOISEAdd:PERCent <NR3>` | `<NR3>` | Sets or queries the AFG additive noise level as a percentage. | `AFG:NOISEAdd:PERCent <value>` | 239 |
| `AFG:NOISEAdd:STATE {0\|1\|OFF\|ON}` | `{0\|1\|OFF\|ON}` | Sets or queries the AFG additive noise state. | `AFG:NOISEAdd:STATE 0` | 239 |
| `AFG:OFFSet <NR3>` | `<NR3>` | Sets or queries the AFG offset value, in volts. | `AFG:OFFSet <value>` | 240 |
| `AFG:OUTPut:MODe {OFF\|CONTinuous\|BURSt}` | `{OFF\|CONTinuous\|BURSt}` | Sets or returns the AFG output mode. | `AFG:OUTPut:MODe OFF` | 241 |
| `AFG:OUTPut:STATE {0\|1\|OFF\|ON}` | `{0\|1\|OFF\|ON}` | Sets or queries the AFG output state. | `AFG:OUTPut:STATE 0` | 241 |
| `AFG:PERIod <NR3>` | `<NR3>` | Sets or queries the period of the AFG waveform, in seconds. | `AFG:PERIod <value>` | 242 |
| `AFG:PULse:WIDth <NR3>` | `<NR3>` | Sets or queries the AFG pulse width, in seconds. | `AFG:PULse:WIDth <value>` | 242 |
| `AFG:RAMP:SYMmetry <NR3>` | `<NR3>` | Sets or queries the AFG ramp symmetry as a percentage. | `AFG:RAMP:SYMmetry <value>` | 243 |
| `AFG:SQUare:DUty <NR3>` | `<NR3>` | Sets or queries the AFG duty cycle, as a percentage. | `AFG:SQUare:DUty <value>` | 243 |

### 3.4 ALIAS (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `ALIas {OFF\|ON\|<NR1>}` | `{OFF\|ON\|<NR1>}` | Sets or queries the alias state. | `ALIas OFF` | 244 |
| `ALIas:DEFine <QString>` | `<QString>` | Assigns a sequence of program messages to an alias label. | `ALIas:DEFine <value>` | 245 |
| `ALIas:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the alias state. | `ALIas:STATE <value>` | 246 |

### 3.5 AUTOSAVEPITIMEOUT (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `AUTOSAVEPITIMEOUT <NR1>` | `<NR1>` | Sets or queries the idle time from the programmable interface before auto-save | `AUTOSAVEPITIMEOUT <value>` | 248 |

### 3.6 AUTOSAVEUITIMEOUT (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `AUTOSAVEUITIMEOUT <NR1>` | `<NR1>` | Sets or queries the idle time from the user interface before auto-save occurs. | `AUTOSAVEUITIMEOUT <value>` | 248 |

### 3.7 AUTOSET (6 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `AUTOSet:ACQuisition:ENAble {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries the Autoset acquisition setting adjustment. | `AUTOSet:ACQuisition:ENAble ON` | 249 |
| `AUTOSet:ENAble {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries the Autoset enable/disable mode. | `AUTOSet:ENAble ON` | 249 |
| `AUTOSet:HORizontal:ENAble {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries Autoset's adjustment of horizontal settings. | `AUTOSet:HORizontal:ENAble ON` | 250 |
| `AUTOSet:TRIGger:ENAble {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries Autoset's adjustment of trigger settings. | `AUTOSet:TRIGger:ENAble ON` | 250 |
| `AUTOSet:VERTical:ENAble {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | sets or queries Autoset's adjustment of vertical settings. | `AUTOSet:VERTical:ENAble ON` | 251 |
| `AUTOSet:VERTical:OPTIMize {RESOlution\|VISIBility}` | `{RESOlution\|VISIBility}` | Sets or queries which vertical settings Autoset will optimize when the display | `AUTOSet:VERTical:OPTIMize RESOlution` | 251 |

### 3.8 AUXOUT (2 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `AUXout:EDGE {RISing\|FALling}` | `{RISing\|FALling}` | Sets or queries the direction in which the trigger output signal will transition | `AUXout:EDGE RISing` | 252 |
| `AUXout:SOUrce {ATRIGger\|REFOUT\|AFG}` | `{ATRIGger\|REFOUT\|AFG}` | Sets or queries the source at the Auxiliary Output BNC connection. | `AUXout:SOUrce ATRIGger` | 252 |

### 3.9 BUS (325 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `BUS:B<x>:ARINC429A:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the source for the specified ARINC429 bus. | `BUS:B<value>:ARINC429A:SOUrce CH<value>` | 255 |
| `BUS:B<x>:ARINC429A:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the ARINC429 upper threshold for the specified | `BUS:B<value>:ARINC429A:THRESHold <value>` | 256 |
| `BUS:B<x>:ARINC429A:POLARITY {NORMal\|INVERTed}` | `{NORMal\|INVERTed}` | Sets or queries the source polarity for the specified ARINC429 | `BUS:B<value>:ARINC429A:POLARITY NORMal` | 255 |
| `BUS:B<x>:ARINC429A:DATAFORmat {DATA\|SDIDATA\|SDIDATASSM}` | `{DATA\|SDIDATA\|SDIDATASSM}` | Sets or queries the format of the DATA field for the specified | `BUS:B<value>:ARINC429A:DATAFORmat DATA` | 254 |
| `BUS:B<x>:AUDio:BITDelay <NR1>` | `<x>, <NR1>` | Sets or queries the number of delay bits for the specified AUDIO | `BUS:B<value>:AUDio:BITDelay <value>` | 256 |
| `BUS:B<x>:AUDio:BITOrder {MSB\|LSB}` | `{MSB\|LSB}` | Specifies the bit order for the specified AUDIO bus. | `BUS:B<value>:AUDio:BITOrder MSB` | 257 |
| `BUS:B<x>:ARINC429A:BITRate {LOW\|HI\|CUSTom}` | `{LOW\|HI\|CUSTom}` | Sets or queries the ARINC429 bit rate for the specified bus. | `BUS:B<value>:ARINC429A:BITRate LOW` | 253 |
| `BUS:B<x>:ARINC429A:BITRate:CUSTom <NR1>` | `<x>, <NR1>` | Sets or queries the ARINC429 custom bit rate for the specified | `BUS:B<value>:ARINC429A:BITRate:CUSTom <value>` | 254 |
| `BUS:B<x>:AUDio:CLOCk:POLarity {FALL\|RISE}` | `{FALL\|RISE}` | Sets or queries the clock polarity for the specified AUDIO bus. | `BUS:B<value>:AUDio:CLOCk:POLarity FALL` | 257 |
| `BUS:B<x>:AUDio:CLOCk:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the clock source waveform for the specified | `BUS:B<value>:AUDio:CLOCk:SOUrce CH<value>` | 258 |
| `BUS:B<x>:AUDio:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the Audio Clock source threshold for the specified | `BUS:B<value>:AUDio:CLOCk:THReshold <value>` | 258 |
| `BUS:B<x>:AUDio:DATa:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Specifies the data polarity for the specified AUDIO bus. | `BUS:B<value>:AUDio:DATa:POLarity HIGH` | 259 |
| `BUS:B<x>:AUDio:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the number of bits per word for the specified AUDIO | `BUS:B<value>:AUDio:DATa:SIZe <value>` | 259 |
| `BUS:B<x>:AUDio:DATa:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Specifies the audio data source waveform for the specified | `BUS:B<value>:AUDio:DATa:SOUrce CH<value>` | 260 |
| `BUS:B<x>:AUDio:DATa:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the Audio Data source threshold for the specified | `BUS:B<value>:AUDio:DATa:THReshold <value>` | 260 |
| `BUS:B<x>:AUDio:DATa:WORDSize <NR1>` | `<x>, <NR1>` | Sets or queries the Audio bits per word for the specified bus. | `BUS:B<value>:AUDio:DATa:WORDSize <value>` | 261 |
| `BUS:B<x>:AUDio:FRAME:SIZe <NR1>` | `<x>, <NR1>` | Specifies the number of channels in each frame for the specified | `BUS:B<value>:AUDio:FRAME:SIZe <value>` | 262 |
| `BUS:B<x>:AUDio:TYPe {I2S\|LJ\|RJ\|TDM}` | `{I2S\|LJ\|RJ\|TDM}` | Specifies the audio format (type) for the specified AUDIO bus. | `BUS:B<value>:AUDio:TYPe I2S` | 262 |
| `BUS:B<x>:AUDio:WORDSel:POLarity {NORMal\|INVERTed}` | `{NORMal\|INVERTed}` | Sets or queries the word select polarity for the specified AUDIO | `BUS:B<value>:AUDio:WORDSel:POLarity NORMal` | 263 |
| `BUS:B<x>:AUDio:WORDSel:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Specifies the word select source waveform for the AUDIO bus. | `BUS:B<value>:AUDio:WORDSel:SOUrce CH<value>` | 263 |
| `BUS:B<x>:AUDio:WORDSel:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the Audio Word Select source threshold for the | `BUS:B<value>:AUDio:WORDSel:THReshold <value>` | 264 |
| `BUS:B<x>:AUTOETHERnet:CNTRLROLe {MASTer \| SLAVe}` | `{MASTer \| SLAVe}` | Sets or queries the Auto Ethernet signal type for the specified | `BUS:B<value>:AUTOETHERnet:CNTRLROLe MASTer ` | 265 |
| `BUS:B<x>:AUTOETHERnet:LOWDATAMINus <NR3>` | `<x>, <NR3>` | Sets or queries the AutoEthernet D– source low threshold level | `BUS:B<value>:AUTOETHERnet:LOWDATAMINus <value>` | 267 |
| `BUS:B<x>:AUTOETHERnet:LOWDATAPLUS<NR3>` | `<x>, <NR3>` | Sets or queries the AutoEthernet D+ source low threshold level | `BUS:B<value>:AUTOETHERnet:LOWDATAPLUS<value>` | 267 |
| `BUS:B<x>:AUTOETHERnet:LOWTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the AutoEthernet Data source Low threshold level | `BUS:B<value>:AUTOETHERnet:LOWTHRESHold <value>` | 268 |
| `BUS:B<x>:AUTOETHERnet:MODe {DATa \| TRAining}` | `{DATa \| TRAining}` | Sets or queries the Auto Ethernet 1000BaseT1 mode for the | `BUS:B<value>:AUTOETHERnet:MODe DATa ` | 268 |
| `BUS:B<x>:AUTOETHERnet:PACKetview{ON\|OFF}` | `{ON\|OFF}` | Sets or queries the Auto Ethernet bus Packet View speed is | `BUS:B<value>:AUTOETHERnet:PACKetviewON` | 269 |
| `BUS:B<x>:AUTOETHERnet:RSFecmode {1 \| 0}` | `{1 \| 0}` | Sets or queries the Auto Ethernet bus RSFEC correction. | `BUS:B<value>:AUTOETHERnet:RSFecmode 1 ` | 269 |
| `BUS:B<x>:AUTOETHERnet:SIGNALTYpe {SINGLE\|DIFF}` | `{SINGLE\|DIFF}` | Sets or queries the AutoEthernet signal type for the specified bus. | `BUS:B<value>:AUTOETHERnet:SIGNALTYpe SINGLE` | 270 |
| `BUS:B<x>:AUTOETHERnet:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the AutoEthernet data (SDATA) source for the | `BUS:B<value>:AUTOETHERnet:SOUrce CH<value>` | 270 |
| `BUS:B<x>:AUTOETHERnet:SOUrce:DMINus {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the AutoEthernet D– source for the specified bus. | `BUS:B<value>:AUTOETHERnet:SOUrce:DMINus CH<value>` | 271 |
| `BUS:B<x>:AUTOETHERnet:SOUrce:DPLUs {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the AutoEthernet D+ source for the specified bus. | `BUS:B<value>:AUTOETHERnet:SOUrce:DPLUs CH<value>` | 271 |
| `BUS:B<x>:AUTOETHERnet:TBT1s:MTHReshold <NR3>` | `<x>, <NR3>` | Sets or queries Auto Ethernet Bus with speed 10 Base-T1S math | `BUS:B<value>:AUTOETHERnet:TBT1s:MTHReshold <value>` | 272 |
| `BUS:B<x>:AUTOETHERnet:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the AutoEthernet DATA source High threshold | `BUS:B<value>:AUTOETHERnet:THRESHold <value>` | 273 |
| `BUS:B<x>:AUTOETHERnet:TYPe {HUNDREDBASET1}` | `{HUNDREDBASET1}` | Sets or queries the AutoEthernet standard speed. | `BUS:B<value>:AUTOETHERnet:TYPe HUNDREDBASET1` | 274 |
| `BUS:B<x>:CAN:BITRate {RATE10K\| RATE100K\| RATE1M\| RATE125K\|RATE153K\| RATE20K\| RATE25K\| RATE250K\|` | `<x>` | Sets or queries the CAN bit rate. | `BUS:B<value>:CAN:BITRate {RATE10K RATE100K RATE1M RATE125KRATE153K RATE20K RATE25K RATE250K` | 275 |
| `BUS:B<x>:CAN:BITRate:VALue <NR3>` | `<x>, <NR3>` | Sets or queries CAN bit rate. | `BUS:B<value>:CAN:BITRate:VALue <value>` | 276 |
| `BUS:B<x>:CAN:FD:BITRate {RATE1M\| RATE2M\| RATE3M\| RATE4M\|RATE5M\| RATE6M\| RATE7M\| RATE8M\| RATE9M\|` | `<x>` | Sets or queries the increased data phase bit rate used by CAN | `BUS:B<value>:CAN:FD:BITRate {RATE1M RATE2M RATE3M RATE4MRATE5M RATE6M RATE7M RATE8M RATE9M` | 276 |
| `BUS:B<x>:CAN:FD:BITRate:CUSTom <NR1>` | `<x>, <NR1>` | Sets or queries the custom bit rate for the increased data phase | `BUS:B<value>:CAN:FD:BITRate:CUSTom <value>` | 277 |
| `BUS:B<x>:CAN:SAMPLEpoint <NR1>` | `<x>, <NR1>` | Sets or queries the sample point for the specified CAN bus. | `BUS:B<value>:CAN:SAMPLEpoint <value>` | 278 |
| `BUS:B<x>:CAN:SIGNal {DIFFerential\|CANH\|CANL\|RX\|TX}` | `{DIFFerential\|CANH\|CANL\|RX\|TX}` | Sets or queries the signal type for the specified CAN bus. | `BUS:B<value>:CAN:SIGNal DIFFerential` | 278 |
| `BUS:B<x>:CAN:SOUrce{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the CAN source channel. | `BUS:B<value>:CAN:SOUrceCH<value>` | 279 |
| `BUS:B<x>:CAN:STANDard {CAN2X\| CAN2X_FDISO_XL\| CAN_XL\| FDISO \| FDNONISO}` | `{CAN2X\| CAN2X_FDISO_XL\| CAN_XL\| FDISO \| FDNONISO}` | Sets or queries which CAN standard specification to analyze the | `BUS:B<value>:CAN:STANDard CAN2X` | 279 |
| `BUS:B<x>:CAN:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the source channel threshold for the specified | `BUS:B<value>:CAN:THReshold <value>` | 280 |
| `BUS:B<x>:CAN:XL:BITRate <NR1>` | `<x>, <NR1>` | Sets or queries the bit rate for the CAN XL bus. | `BUS:B<value>:CAN:XL:BITRate <value>` | 280 |
| `BUS:B<x>:CAN:XL:BITRate:CUSTom <NR1>` | `<x>, <NR1>` | Sets or queries the custom bit rate for the CAN XL bus. | `BUS:B<value>:CAN:XL:BITRate:CUSTom <value>` | 281 |
| `BUS:B<x>:CPHY:A:DATA:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY Single Ended A source threshold for | `BUS:B<value>:CPHY:A:DATA:THRESHold <value>` | 282 |
| `BUS:B<x>:CPHY:A:LP:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY Single Ended A LP threshold for the | `BUS:B<value>:CPHY:A:LP:THRESHold <value>` | 284 |
| `BUS:B<x>:CPHY:A:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY Single Ended A source for the specified | `BUS:B<value>:CPHY:A:SOUrce CH<value>` | 284 |
| `BUS:B<x>:CPHY:AB:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY differential AB source for the specified | `BUS:B<value>:CPHY:AB:SOUrce CH<value>` | 281 |
| `BUS:B<x>:CPHY:AB:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY differential AB source threshold for the | `BUS:B<value>:CPHY:AB:THReshold <value>` | 282 |
| `BUS:B<x>:CPHY:AGND:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY differential AGND source for the | `BUS:B<value>:CPHY:AGND:SOUrce CH<value>` | 283 |
| `BUS:B<x>:CPHY:AGND:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY differential AGND source threshold for | `BUS:B<value>:CPHY:AGND:THReshold <value>` | 283 |
| `BUS:B<x>:CPHY:B:DATA:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY Single Ended B source threshold for | `BUS:B<value>:CPHY:B:DATA:THRESHold <value>` | 286 |
| `BUS:B<x>:CPHY:B:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY Single Ended B source for the specified | `BUS:B<value>:CPHY:B:SOUrce CH<value>` | 287 |
| `BUS:B<x>:CPHY:BC:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY differential BC source for the specified | `BUS:B<value>:CPHY:BC:SOUrce CH<value>` | 285 |
| `BUS:B<x>:CPHY:BC:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY differential BC source threshold for the | `BUS:B<value>:CPHY:BC:THReshold <value>` | 285 |
| `BUS:B<x>:CPHY:BITRate <NR1>` | `<x>, <NR1>` | Sets or queries the bit rate for the specified CPHY bus. | `BUS:B<value>:CPHY:BITRate <value>` | 286 |
| `BUS:B<x>:CPHY:C:DATA:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY Single Ended C source threshold for | `BUS:B<value>:CPHY:C:DATA:THRESHold <value>` | 288 |
| `BUS:B<x>:CPHY:C:LP:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY Single Ended C LP threshold for the | `BUS:B<value>:CPHY:C:LP:THRESHold <value>` | 290 |
| `BUS:B<x>:CPHY:C:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY Single Ended C source for the | `BUS:B<value>:CPHY:C:SOUrce CH<value>` | 290 |
| `BUS:B<x>:CPHY:CA:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY differential CA source for the specified | `BUS:B<value>:CPHY:CA:SOUrce CH<value>` | 287 |
| `BUS:B<x>:CPHY:CA:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY differential CA source threshold for the | `BUS:B<value>:CPHY:CA:THReshold <value>` | 288 |
| `BUS:B<x>:CPHY:CGND:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the CPHY differential CGND source for the | `BUS:B<value>:CPHY:CGND:SOUrce CH<value>` | 289 |
| `BUS:B<x>:CPHY:CGND:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the CPHY differential CGND source threshold for | `BUS:B<value>:CPHY:CGND:THReshold <value>` | 289 |
| `BUS:B<x>:CPHY:LP:DIRection {forward\|reverse}` | `{forward\|reverse}` | Sets or queries the CPHY bus direction in low power. | `BUS:B<value>:CPHY:LP:DIRection forward` | 291 |
| `BUS:B<x>:CPHY:SIGNALTYpe {SINGLE\|DIFF}` | `{SINGLE\|DIFF}` | Sets or queries the signal type for CPHY bus decode. | `BUS:B<value>:CPHY:SIGNALTYpe SINGLE` | 291 |
| `BUS:B<x>:CPHY:SUBTYPe {CSI\|DSI\|Word\|Symbol}` | `{CSI\|DSI\|Word\|Symbol}` | Sets or queries the sub type for CPHY bus decode. | `BUS:B<value>:CPHY:SUBTYPe CSI` | 292 |
| `BUS:B<x>:CXPI:BITRate <NR1>` | `<x>, <NR1>` | Sets or queries the bit rate for the specified CXPI bus. | `BUS:B<value>:CXPI:BITRate <value>` | 292 |
| `BUS:B<x>:CXPI:REC:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the source channel recessive threshold for the | `BUS:B<value>:CXPI:REC:THReshold <value>` | 293 |
| `BUS:B<x>:CXPI:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the source channel for the specified CXPI bus. | `BUS:B<value>:CXPI:SOUrce CH<value>` | 293 |
| `BUS:B<x>:DISplay:FORMat {HEX\|BINARY\|MIXEDASCII\|MIXEDHEX\|ASCII\|DECIMAL\|MIXED}` | `{HEX\|BINARY\|MIXEDASCII\|MIXEDHEX\|ASCII\|DECIMAL\|MIXED}` | Sets or queries how the data is represented in the busform for the | `BUS:B<value>:DISplay:FORMat HEX` | 294 |
| `BUS:B<x>:DISplay:LAYout {BUS\|BUSANDWAVEFORM}` | `{BUS\|BUSANDWAVEFORM}` | This command sets or queries the format a bus layer should use. | `BUS:B<value>:DISplay:LAYout BUS` | 294 |
| `BUS:B<x>:DPHY:CLOCk:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the DPHY Clock source for the specified bus line. | `BUS:B<value>:DPHY:CLOCk:SOUrce CH<value>` | 295 |
| `BUS:B<x>:DPHY:CLOCk:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the DPHY Clock source threshold for the specified | `BUS:B<value>:DPHY:CLOCk:THRESHold <value>` | 295 |
| `BUS:B<x>:DPHY:DMINus:DATATHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the DPHY D- source data threshold for the | `BUS:B<value>:DPHY:DMINus:DATATHRESHold <value>` | 296 |
| `BUS:B<x>:DPHY:DMINus:LPTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the DPHY D- source low power threshold for the | `BUS:B<value>:DPHY:DMINus:LPTHRESHold <value>` | 296 |
| `BUS:B<x>:DPHY:DMINus:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the DPHY D- source for the specified bus line. | `BUS:B<value>:DPHY:DMINus:SOUrce CH<value>` | 296 |
| `BUS:B<x>:DPHY:DPlus:DATATHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the D+ source data threshold for the specified | `BUS:B<value>:DPHY:DPlus:DATATHRESHold <value>` | 297 |
| `BUS:B<x>:DPHY:DPlus:LPTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the DPHY D+ source low power threshold for the | `BUS:B<value>:DPHY:DPlus:LPTHRESHold <value>` | 297 |
| `BUS:B<x>:DPHY:DPlus:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the DPHY D+ source for the specified bus line. | `BUS:B<value>:DPHY:DPlus:SOUrce CH<value>` | 298 |
| `BUS:B<x>:DPHY:LP:DIRection {forward\|reverse}` | `{forward\|reverse}` | Sets or queries the DPHY bus direction in low power. | `BUS:B<value>:DPHY:LP:DIRection forward` | 298 |
| `BUS:B<x>:DPHY:PROTocol:TYPe {CSI\|DSI}` | `{CSI\|DSI}` | Sets or queries the protocol type for DPHY bus decode. | `BUS:B<value>:DPHY:PROTocol:TYPe CSI` | 299 |
| `BUS:B<x>:DPHY:SIGNal:ENCoding {false\|true}` | `{false\|true}` | Sets or queries the 8b9b encoding for DPHY bus decode. | `BUS:B<value>:DPHY:SIGNal:ENCoding false` | 299 |
| `BUS:B<x>:ESPI:ALERt:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Sets or queries the ESPI alert polarity for the specified bus. | `BUS:B<value>:ESPI:ALERt:POLarity HIGH` | 300 |
| `BUS:B<x>:ESPI:ALERt:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the alert source for the specified bus. | `BUS:B<value>:ESPI:ALERt:SOUrce CH<value>` | 300 |
| `BUS:B<x>:ESPI:ALERt:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the alert source threshold for the specified bus. | `BUS:B<value>:ESPI:ALERt:THReshold <value>` | 301 |
| `BUS:B<x>:ESPI:ALERTVIEW {ON\|OFF}` | `{ON\|OFF}` | Sets or queries the ESPI alert view for the specified bus. | `BUS:B<value>:ESPI:ALERTVIEW ON` | 301 |
| `BUS:B<x>:ESPI:CHIPSELect:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Sets or queries the ESPI chip select polarity for the specified bus. | `BUS:B<value>:ESPI:CHIPSELect:POLarity HIGH` | 302 |
| `BUS:B<x>:ESPI:CHIPSELect:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the chip select source for the specified bus. | `BUS:B<value>:ESPI:CHIPSELect:SOUrce CH<value>` | 302 |
| `BUS:B<x>:ESPI:CHIPSELect:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the chip select source threshold for the specified | `BUS:B<value>:ESPI:CHIPSELect:THReshold <value>` | 303 |
| `BUS:B<x>:ESPI:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the clock source threshold for the specified bus. | `BUS:B<value>:ESPI:CLOCk:THReshold <value>` | 304 |
| `BUS:B<x>:ESPI:DATAONE:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Sets or queries the ESPI command (single mode)/ IO[0] (dual | `BUS:B<value>:ESPI:DATAONE:POLarity HIGH` | 305 |
| `BUS:B<x>:ESPI:DATAONE:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the command (single mode)/ IO[0] (dual mode) | `BUS:B<value>:ESPI:DATAONE:THReshold <value>` | 306 |
| `BUS:B<x>:ESPI:DATATWO:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Sets or queries the ESPI response (single mode)/ IO[1] (dual | `BUS:B<value>:ESPI:DATATWO:POLarity HIGH` | 306 |
| `BUS:B<x>:ESPI:DATATWO:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the response (single mode)/ IO[1] (dual mode) | `BUS:B<value>:ESPI:DATATWO:SOUrce CH<value>` | 307 |
| `BUS:B<x>:ESPI:DATATWO:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the response (single mode)/ IO[1] (dual mode) | `BUS:B<value>:ESPI:DATATWO:THReshold <value>` | 307 |
| `BUS:B<x>:ESPI:IOMODe {SINGle\|DUAL}` | `{SINGle\|DUAL}` | Sets or queries the ESPI Input/Output mode for the specified bus. | `BUS:B<value>:ESPI:IOMODe SINGle` | 308 |
| `BUS:B<x>:ETHERCAT:DATAPLUSTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the DATA Plus source threshold for the specified | `BUS:B<value>:ETHERCAT:DATAPLUSTHRESHold <value>` | 309 |
| `BUS:B<x>:ETHERCAT:SIGNALTYpe {SINGLE\|DIFF}` | `{SINGLE\|DIFF}` | Sets or queries the signal type for the specified EtherCAT bus. | `BUS:B<value>:ETHERCAT:SIGNALTYpe SINGLE` | 309 |
| `BUS:B<x>:ETHERCAT:SOUrce:DIFF {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the differential source for the specified EtherCAT | `BUS:B<value>:ETHERCAT:SOUrce:DIFF CH<value>` | 310 |
| `BUS:B<x>:ETHERCAT:SOUrce:DMINus {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the DataMinus (SDATAMINUS) source for the | `BUS:B<value>:ETHERCAT:SOUrce:DMINus CH<value>` | 310 |
| `BUS:B<x>:ETHERCAT:SOUrce:DPLUs {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the DataPlus (SDATAPLUS) source for the | `BUS:B<value>:ETHERCAT:SOUrce:DPLUs CH<value>` | 311 |
| `BUS:B<x>:ETHERCAT:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the EtherCAT Differential source threshold for the | `BUS:B<value>:ETHERCAT:THRESHold <value>` | 311 |
| `BUS:B<x>:ETHERnet:DATAMINUSTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the Ethernet DATA Minus source threshold for the | `BUS:B<value>:ETHERnet:DATAMINUSTHRESHold <value>` | 312 |
| `BUS:B<x>:ETHERnet:DATAPLUSTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the Ethernet DATA Plus source threshold for the | `BUS:B<value>:ETHERnet:DATAPLUSTHRESHold <value>` | 312 |
| `BUS:B<x>:ETHERnet:IPVFOUR {YES\|NO}` | `{YES\|NO}` | Sets or queries whether IPV4 packets are available for triggering | `BUS:B<value>:ETHERnet:IPVFOUR YES` | 313 |
| `BUS:B<x>:ETHERnet:LOWTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the Ethernet DATA source Low threshold for the | `BUS:B<value>:ETHERnet:LOWTHRESHold <value>` | 314 |
| `BUS:B<x>:ETHERnet:QTAGGING {YES\|NO}` | `{YES\|NO}` | Sets or queries whether Q-Tagging packets are available for | `BUS:B<value>:ETHERnet:QTAGGING YES` | 314 |
| `BUS:B<x>:ETHERnet:SIGNALTYpe {SINGLE\|DIFF}` | `{SINGLE\|DIFF}` | Sets or queries the Ethernet signal type for the specified bus. | `BUS:B<value>:ETHERnet:SIGNALTYpe SINGLE` | 315 |
| `BUS:B<x>:ETHERnet:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Specifies the Ethernet data source for differential input. | `BUS:B<value>:ETHERnet:SOUrce CH<value>` | 315 |
| `BUS:B<x>:ETHERnet:SOUrce:DMINus {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the Ethernet DMINus source. | `BUS:B<value>:ETHERnet:SOUrce:DMINus CH<value>` | 316 |
| `BUS:B<x>:ETHERnet:SOUrce:DPLUs {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the Ethernet DPLUs source. | `BUS:B<value>:ETHERnet:SOUrce:DPLUs CH<value>` | 316 |
| `BUS:B<x>:ETHERnet:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the Ethernet DATA source High threshold for the | `BUS:B<value>:ETHERnet:THRESHold <value>` | 317 |
| `BUS:B<x>:ETHERnet:TYPe {TENBASET\|HUNDREDBASETX}` | `{TENBASET\|HUNDREDBASETX}` | Specifies the Ethernet standard type: 10Base-T or 100Base-T. | `BUS:B<value>:ETHERnet:TYPe TENBASET` | 317 |
| `BUS:B<x>:EUSB:BITRate {HIGH\|FULL\|LOW}` | `{HIGH\|FULL\|LOW}` | Sets or queries the eUSB data rate for the specified bus. | `BUS:B<value>:EUSB:BITRate HIGH` | 318 |
| `BUS:B<x>:EUSB:DATAMINUS:DATA:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the eUSB D- Input Source Data Threshold for | `BUS:B<value>:EUSB:DATAMINUS:DATA:THRESHold <value>` | 318 |
| `BUS:B<x>:EUSB:DATAMINUSTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the eUSB DATA Minus source threshold for the | `BUS:B<value>:EUSB:DATAMINUSTHRESHold <value>` | 319 |
| `BUS:B<x>:EUSB:DATAPLUS:DATA:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the eUSB D+ Input Source Data Threshold for | `BUS:B<value>:EUSB:DATAPLUS:DATA:THRESHold <value>` | 319 |
| `BUS:B<x>:EUSB:DATAPLUSTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the eUSB DATA Plus source threshold for the | `BUS:B<value>:EUSB:DATAPLUSTHRESHold <value>` | 320 |
| `BUS:B<x>:EUSB:LOWTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the eUSB source Low threshold for the specified | `BUS:B<value>:EUSB:LOWTHRESHold <value>` | 320 |
| `BUS:B<x>:EUSB:OPERating:MODe {NATive\|REPEATERHOSt\|REPEATERPERIPHERAL}` | `{NATive\|REPEATERHOSt\|REPEATERPERIPHERAL}` | Sets or queries the eUSB mode for the specified bus. | `BUS:B<value>:EUSB:OPERating:MODe NATive` | 320 |
| `BUS:B<x>:EUSB:SIGNALTYpe {SINGLE\|DIFF}` | `{SINGLE\|DIFF}` | Sets or queries the eUSB signal type for the specified bus. | `BUS:B<value>:EUSB:SIGNALTYpe SINGLE` | 321 |
| `BUS:B<x>:EUSB:SOUrce:DIFF {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the eUSB Diff source for the specified bus when | `BUS:B<value>:EUSB:SOUrce:DIFF CH<value>` | 321 |
| `BUS:B<x>:EUSB:SOUrce:DMINus {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the eUSB DataMinus (SDATAMINUS) source for | `BUS:B<value>:EUSB:SOUrce:DMINus CH<value>` | 322 |
| `BUS:B<x>:EUSB:SOUrce:DPLUs {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the eUSB dataPlus (SDATAPLUS) source for the | `BUS:B<value>:EUSB:SOUrce:DPLUs CH<value>` | 322 |
| `BUS:B<x>:EUSB:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the eUSB source High threshold for the specified | `BUS:B<value>:EUSB:THRESHold <value>` | 323 |
| `BUS:B<x>:FLEXray:BITRate {CUSTOM\|RATE2M\|RATE5M\|RATE10M}` | `{CUSTOM\|RATE2M\|RATE5M\|RATE10M}` | Sets or queries the FlexRay bus bit rate. | `BUS:B<value>:FLEXray:BITRate CUSTOM` | 323 |
| `BUS:B<x>:FLEXray:BITRate:CUSTom <NR1>` | `<x>, <NR1>` | Sets or queries the FlexRay custom bit rate for the specified bus. | `BUS:B<value>:FLEXray:BITRate:CUSTom <value>` | 324 |
| `BUS:B<x>:FLEXray:CHannel {A\|B}` | `{A\|B}` | Sets or queries the FlexRay bus channel. | `BUS:B<value>:FLEXray:CHannel A` | 324 |
| `BUS:B<x>:FLEXray:LOWTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the FlexRay data source low threshold for the | `BUS:B<value>:FLEXray:LOWTHRESHold <value>` | 325 |
| `BUS:B<x>:FLEXray:SIGnal {BDIFFBP\|BM\|TXRX}` | `{BDIFFBP\|BM\|TXRX}` | Sets or queries the FlexRay probe. | `BUS:B<value>:FLEXray:SIGnal BDIFFBP` | 325 |
| `BUS:B<x>:FLEXray:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the FlexRay bus source. | `BUS:B<value>:FLEXray:SOUrce CH<value>` | 326 |
| `BUS:B<x>:FLEXray:SOUrce:TXRX {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the FlexRay TxRx data source for the specified | `BUS:B<value>:FLEXray:SOUrce:TXRX CH<value>` | 326 |
| `BUS:B<x>:FLEXray:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the FlexRay data source threshold for the | `BUS:B<value>:FLEXray:THRESHold <value>` | 327 |
| `BUS:B<x>:FLEXray:TXRXTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the FlexRay data source TxRx threshold for the | `BUS:B<value>:FLEXray:TXRXTHRESHold <value>` | 327 |
| `BUS:B<x>:I2C:CLOCk:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the I2C clock (SCLK) source for the specified bus. | `BUS:B<value>:I2C:CLOCk:SOUrce CH<value>` | 328 |
| `BUS:B<x>:I2C:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the I2C Clock (SCLK) source threshold for the | `BUS:B<value>:I2C:CLOCk:THReshold <value>` | 329 |
| `BUS:B<x>:I2C:DATa:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the I2C data (SDA) source for the specified bus. | `BUS:B<value>:I2C:DATa:SOUrce CH<value>` | 329 |
| `BUS:B<x>:I2C:DATa:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the I2C Data (SDA) source threshold for the | `BUS:B<value>:I2C:DATa:THReshold <value>` | 330 |
| `BUS:B<x>:I2C:RWINADDR {0\|1}` | `{0\|1}` | Determines whether decoded I2C slave addresses are pure | `BUS:B<value>:I2C:RWINADDR 0` | 330 |
| `BUS:B<x>:I3C:CLOCk:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the I3C clock (SCLK) source for the specified bus. | `BUS:B<value>:I3C:CLOCk:SOUrce CH<value>` | 331 |
| `BUS:B<x>:I3C:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the I3C clock (SCLK) source threshold level for | `BUS:B<value>:I3C:CLOCk:THReshold <value>` | 331 |
| `BUS:B<x>:I3C:DATa:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the I3C data clock (SDA) source for the specified | `BUS:B<value>:I3C:DATa:SOUrce CH<value>` | 332 |
| `BUS:B<x>:I3C:DATa:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the I3C clock (SDA) data threshold level for the | `BUS:B<value>:I3C:DATa:THReshold <value>` | 332 |
| `BUS:B<x>:I3C:VERSion {VR10\|VR11}` | `{VR10\|VR11}` | Sets or queries the version for the specified bus. | `BUS:B<value>:I3C:VERSion VR10` | 333 |
| `BUS:B<x>:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the specified bus label. | `BUS:B<value>:LABel:COLor <value>` | 333 |
| `BUS:B<x>:LABel:FONT:BOLD {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the bold state of the specified bus label. | `BUS:B<value>:LABel:FONT:BOLD ON` | 334 |
| `BUS:B<x>:LABel:FONT:ITALic {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the italic state of the specified bus label. | `BUS:B<value>:LABel:FONT:ITALic ON` | 334 |
| `BUS:B<x>:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the specified bus label. | `BUS:B<value>:LABel:FONT:SIZE <value>` | 335 |
| `BUS:B<x>:LABel:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the specified bus label, such as | `BUS:B<value>:LABel:FONT:TYPE <value>` | 335 |
| `BUS:B<x>:LABel:FONT:UNDERline {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the underline state of the specified bus label. | `BUS:B<value>:LABel:FONT:UNDERline ON` | 336 |
| `BUS:B<x>:LABel:XPOS <NR3>` | `<x>, <NR3>` | Sets or queries the x-position of the specified bus label. | `BUS:B<value>:LABel:XPOS <value>` | 337 |
| `BUS:B<x>:LABel:YPOS <NR3>` | `<x>, <NR3>` | Sets or queries the y-position of the specified bus label. | `BUS:B<value>:LABel:YPOS <value>` | 337 |
| `BUS:B<x>:LIN:BITRate {RATE10K\|RATE1K\|RATE19K\|RATE2K\|RATE4K\|RATE9K\|CUSTom}` | `{RATE10K\|RATE1K\|RATE19K\|RATE2K\|RATE4K\|RATE9K\|CUSTom}` | Sets or queries the LIN bus bit rate. | `BUS:B<value>:LIN:BITRate RATE10K` | 337 |
| `BUS:B<x>:LIN:IDFORmat {NOPARity\|PARity}` | `{NOPARity\|PARity}` | Sets or queries LIN bus id format. | `BUS:B<value>:LIN:IDFORmat NOPARity` | 339 |
| `BUS:B<x>:LIN:POLarity {INVerted\|NORmal}` | `{INVerted\|NORmal}` | Sets or queries the LIN bus polarity. | `BUS:B<value>:LIN:POLarity INVerted` | 339 |
| `BUS:B<x>:LIN:SAMPLEpoint <NR1>` | `<x>, <NR1>` | Specifies the point to sample during each bit period, as a percent, | `BUS:B<value>:LIN:SAMPLEpoint <value>` | 339 |
| `BUS:B<x>:LIN:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries sets the LIN bus source. | `BUS:B<value>:LIN:SOUrce CH<value>` | 340 |
| `BUS:B<x>:LIN:SOUrce:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the LIN source threshold for the specified bus. | `BUS:B<value>:LIN:SOUrce:THReshold <value>` | 340 |
| `BUS:B<x>:LIN:STANDard {MIXed\|V1X\|V2X}` | `{MIXed\|V1X\|V2X}` | Sets or queries the LIN bus standard. | `BUS:B<value>:LIN:STANDard MIXed` | 341 |
| `BUS:B<x>:LIN:BITRate:CUSTom <NR1>` | `<x>, <NR1>` | Sets or queries LIN custom bit rate for the specified bus. | `BUS:B<value>:LIN:BITRate:CUSTom <value>` | 338 |
| `BUS:B<x>:MANChester:BITORDer {LSB\|MSB}` | `{LSB\|MSB}` | Sets or queries the Manchester bus Bit Order. | `BUS:B<value>:MANChester:BITORDer LSB` | 341 |
| `BUS:B<x>:MANChester:BITRate <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester bus bit rate. | `BUS:B<value>:MANChester:BITRate <value>` | 342 |
| `BUS:B<x>:MANChester:DISplaymode {BITS\|PACKET}` | `{BITS\|PACKET}` | Sets or queries the Manchester bus Packet View. | `BUS:B<value>:MANChester:DISplaymode BITS` | 342 |
| `BUS:B<x>:MANChester:HEADer:LENGth <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester header length in bits. | `BUS:B<value>:MANChester:HEADer:LENGth <value>` | 343 |
| `BUS:B<x>:MANChester:IDLE:BITS <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester idle bit size in bits. | `BUS:B<value>:MANChester:IDLE:BITS <value>` | 344 |
| `BUS:B<x>:MANChester:parity {ODD\|EVEN\|NONE}` | `{ODD\|EVEN\|NONE}` | Sets or queries the Manchester bus Parity. | `BUS:B<value>:MANChester:parity ODD` | 344 |
| `BUS:B<x>:MANChester:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the Manchester source for the specified bus. | `BUS:B<value>:MANChester:SOUrce CH<value>` | 345 |
| `BUS:B<x>:MANChester:START:INDex <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester start Index in bits. | `BUS:B<value>:MANChester:START:INDex <value>` | 345 |
| `BUS:B<x>:MANChester:SYNC:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester sync Bit Size in bits. | `BUS:B<value>:MANChester:SYNC:SIZe <value>` | 346 |
| `BUS:B<x>:MANChester:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the Manchester threshold for the specified bus. | `BUS:B<value>:MANChester:THReshold <value>` | 346 |
| `BUS:B<x>:MANChester:TOLerance <NR3>` | `<x>, <NR3>` | Sets or queries the Tolerance bus parameter. | `BUS:B<value>:MANChester:TOLerance <value>` | 347 |
| `BUS:B<x>:MANChester:TRAiler:LENGth <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester trailer length in bits. | `BUS:B<value>:MANChester:TRAiler:LENGth <value>` | 347 |
| `BUS:B<x>:MANChester:TRANstion:ZERo {FALLing\|RISing}` | `{FALLing\|RISing}` | Sets or queries the Manchester bus for zero falling or rising. | `BUS:B<value>:MANChester:TRANstion:ZERo FALLing` | 348 |
| `BUS:B<x>:MANChester:WORD:COUNt <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester word count in bits. | `BUS:B<value>:MANChester:WORD:COUNt <value>` | 348 |
| `BUS:B<x>:MANChester:WORDSIZe <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester word size in bits. | `BUS:B<value>:MANChester:WORDSIZe <value>` | 349 |
| `BUS:B<x>:MDIO:CLOCk:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the MDIO Clock source for the specified bus. | `BUS:B<value>:MDIO:CLOCk:SOUrce CH<value>` | 349 |
| `BUS:B<x>:MDIO:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the MDIO Clock source threshold for the specified | `BUS:B<value>:MDIO:CLOCk:THReshold <value>` | 350 |
| `BUS:B<x>:MDIO:DATA:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the MDIO Data source for the specified bus. | `BUS:B<value>:MDIO:DATA:SOUrce CH<value>` | 350 |
| `BUS:B<x>:MDIO:DATA:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the MDIO Data source threshold for the specified | `BUS:B<value>:MDIO:DATA:THReshold <value>` | 351 |
| `BUS:B<x>:MIL1553B:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the source for the specified MIL-STD-1553 bus. | `BUS:B<value>:MIL1553B:SOUrce CH<value>` | 353 |
| `BUS:B<x>:MIL1553B:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the MIL-STD-1553 upper threshold for the | `BUS:B<value>:MIL1553B:THRESHold <value>` | 354 |
| `BUS:B<x>:MIL1553B:LOWTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the MIL-STD-1553 lower threshold for the | `BUS:B<value>:MIL1553B:LOWTHRESHold <value>` | 351 |
| `BUS:B<x>:MIL1553B:POLarity {NORMal\|INVERTed}` | `{NORMal\|INVERTed}` | Sets or queries the source polarity for the specified MIL- | `BUS:B<value>:MIL1553B:POLarity NORMal` | 352 |
| `BUS:B<x>:MIL1553B:RESPonsetime:MINimum <NR3>` | `<x>, <NR3>` | Sets or queries the minimum response time to a valid command | `BUS:B<value>:MIL1553B:RESPonsetime:MINimum <value>` | 353 |
| `BUS:B<x>:MIL1553B:RESPonsetime:MAXimum <NR3>` | `<x>, <NR3>` | Sets or queries the maximum response time to a valid command | `BUS:B<value>:MIL1553B:RESPonsetime:MAXimum <value>` | 352 |
| `BUS:B<x>:NFC:APPLYDEMod {1\|0}` | `{1\|0}` | Sets or queries the demodulation application for the specified bus. | `BUS:B<value>:NFC:APPLYDEMod 1` | 354 |
| `BUS:B<x>:NFC:BITRate <NR1>` | `<x>, <NR1>` | Sets or queries the bit rate for the specified NFC bus on the | `BUS:B<value>:NFC:BITRate <value>` | 355 |
| `BUS:B<x>:NFC:CMD:STARTINDex <NR1>` | `<x>, <NR1>` | Sets or queries the Manchester start index for NFC command | `BUS:B<value>:NFC:CMD:STARTINDex <value>` | 355 |
| `BUS:B<x>:NFC:CMD:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the command threshold for the specified NFC | `BUS:B<value>:NFC:CMD:THReshold <value>` | 356 |
| `BUS:B<x>:NFC:CMD:TRANsition:ZERo {RISing\| FALLing}` | `{RISing\| FALLing}` | Sets or queries the Manchester type for NFC command signal | `BUS:B<value>:NFC:CMD:TRANsition:ZERo RISing` | 357 |
| `BUS:B<x>:NFC:COMMand:POLarity {NORMal\|INVerted}` | `{NORMal\|INVerted}` | Sets or queries the polarity for NFC Type B command signal type | `BUS:B<value>:NFC:COMMand:POLarity NORMal` | 357 |
| `BUS:B<x>:NFC:RESPonse:POLarity {NORMal\|INVerted}` | `{NORMal\|INVerted}` | Sets or queries the polarity for NFC Type B response signal type | `BUS:B<value>:NFC:RESPonse:POLarity NORMal` | 358 |
| `BUS:B<x>:NFC:RSP:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the response threshold for the specified NFC bus. | `BUS:B<value>:NFC:RSP:THReshold <value>` | 358 |
| `BUS:B<x>:NFC:SOUrce {CH<x>}` | `{CH<x>}` | Sets or queries the source for the specified NFC bus. | `BUS:B<value>:NFC:SOUrce CH<value>` | 359 |
| `BUS:B<x>:NFC:START:INDex <NR1>` | `<x>, <NR1>` | Sets or queries the start index for the specified NFC bus on the | `BUS:B<value>:NFC:START:INDex <value>` | 359 |
| `BUS:B<x>:NFC:STD {NFC15693\| NFC14443A\| NFC14443B\| NFCFELica}` | `{NFC15693\| NFC14443A\| NFC14443B\| NFCFELica}` | Sets or queries the standard for the specified NFC bus. | `BUS:B<value>:NFC:STD NFC15693` | 360 |
| `BUS:B<x>:NFC:TRANsition:ZERo {ge\|ieee}` | `{ge\|ieee}` | Sets or queries the Manchester standard convention for the | `BUS:B<value>:NFC:TRANsition:ZERo ge` | 361 |
| `BUS:B<x>:NRZ:BITOrder {LSB\|MSB}` | `{LSB\|MSB}` | Sets or queries the NRZ bit order for the specified bus. | `BUS:B<value>:NRZ:BITOrder LSB` | 361 |
| `BUS:B<x>:NRZ:BITRate <NR1>` | `<x>, <NR1>` | Sets or queries the NRZ bus bit rate. | `BUS:B<value>:NRZ:BITRate <value>` | 362 |
| `BUS:B<x>:NRZ:POLarity {INVerted\|NORmal}` | `{INVerted\|NORmal}` | Sets or queries the NRZ source polarity for the specified bus. | `BUS:B<value>:NRZ:POLarity INVerted` | 362 |
| `BUS:B<x>:NRZ:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the NRZ source for the specified bus. | `BUS:B<value>:NRZ:SOUrce CH<value>` | 363 |
| `BUS:B<x>:NRZ:SPMI:VERsion v<x>` | `<x>` | Sets or queries the Version for the specified bus. | `BUS:B<value>:NRZ:SPMI:VERsion v<value>` | 363 |
| `BUS:B<x>:NRZ:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the NRZ threshold for the specified bus. | `BUS:B<value>:NRZ:THReshold <value>` | 364 |
| `BUS:B<x>:ONEWIRe:DATA:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the source for the specified ONEWIRe bus. | `BUS:B<value>:ONEWIRe:DATA:SOUrce CH<value>` | 364 |
| `BUS:B<x>:ONEWIRe:DATA:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the ONEWIRe data source threshold for the | `BUS:B<value>:ONEWIRe:DATA:THReshold <value>` | 365 |
| `BUS:B<x>:ONEWIRe:MODe {STAndard\|OVErdrive}` | `{STAndard\|OVErdrive}` | Sets or queries the mode for the specified ONEWIRe bus. | `BUS:B<value>:ONEWIRe:MODe STAndard` | 366 |
| `BUS:B<x>:PARallel:ALLTHResholds <NR3>` | `<x>, <NR3>` | Sets or queries the threshold for all sources for the parallel bus. | `BUS:B<value>:PARallel:ALLTHResholds <value>` | 366 |
| `BUS:B<x>:PARallel:BIT<x>SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>\|NONE}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>\|NONE}` | Sets or queries the specified bit source for specified parallel bus. | `BUS:B<value>:PARallel:BIT<value>SOUrce CH<value>` | 367 |
| `BUS:B<x>:PARallel:BIT<x>SOUrce:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the specified bit source threshold for the specified | `BUS:B<value>:PARallel:BIT<value>SOUrce:THReshold <value>` | 368 |
| `BUS:B<x>:PARallel:CLOCk:EDGE {FALLING\|RISING\|EITHER}` | `{FALLING\|RISING\|EITHER}` | Determines which edges of its clock signal cause a clocked | `BUS:B<value>:PARallel:CLOCk:EDGE FALLING` | 368 |
| `BUS:B<x>:PARallel:CLOCk:ISCLOCKED {OFF\|ON\|<NR1>}` | `{OFF\|ON\|<NR1>}` | Determines whether the bus operates in a clocked or | `BUS:B<value>:PARallel:CLOCk:ISCLOCKED OFF` | 369 |
| `BUS:B<x>:PARallel:CLOCKSOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>\|NONE}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>\|NONE}` | Sets or queries the Parallel clock source for the specified bus. | `BUS:B<value>:PARallel:CLOCKSOUrce CH<value>` | 369 |
| `BUS:B<x>:PARallel:CLOCKSOUrce:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the bit source threshold for the parallel bus. | `BUS:B<value>:PARallel:CLOCKSOUrce:THReshold <value>` | 370 |
| `BUS:B<x>:PCIE:DATAMinus:THRESHold:HIGh <NR3>` | `<x>, <NR3>` | Sets or queries the PCIe DATA Minus source threshold for the | `BUS:B<value>:PCIE:DATAMinus:THRESHold:HIGh <value>` | 370 |
| `BUS:B<x>:PCIE:DATAPlus:THRESHold:HIGh <NR3>` | `<x>, <NR3>` | Sets or queries the PCIe DATA Plus source threshold for the | `BUS:B<value>:PCIE:DATAPlus:THRESHold:HIGh <value>` | 371 |
| `BUS:B<x>:PCIE:Link <QString>` | `<x>, <QString>` | Sets or queries the PCIe DATA Plus source threshold for the | `BUS:B<value>:PCIE:Link <value>` | 371 |
| `BUS:B<x>:PCIE:MTHReshold <NR3>` | `<x>, <NR3>` | Sets or queries the PCIe link value for the specified bus. | `BUS:B<value>:PCIE:MTHReshold <value>` | 371 |
| `BUS:B<x>:PCIE:SIGNALTYpe {SINGLE\|DIFF}` | `{SINGLE\|DIFF}` | Sets or queries the PCIe signal type for the specified bus. | `BUS:B<value>:PCIE:SIGNALTYpe SINGLE` | 372 |
| `BUS:B<x>:PCIE:SOUrce:DMINus {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the PCIe DataMinus (SDATAMINUS) source for | `BUS:B<value>:PCIE:SOUrce:DMINus CH<value>` | 372 |
| `BUS:B<x>:PCIE:SOUrce:DPLUs {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the PCIe dataPlus (SDATAPLUS) source for the | `BUS:B<value>:PCIE:SOUrce:DPLUs CH<value>` | 373 |
| `BUS:B<x>:PCIE:SSC {1 \| 0}` | `{1 \| 0}` | Sets or queries the state of Spread Spectrum Clocking (SSC) for | `BUS:B<value>:PCIE:SSC 1 ` | 373 |
| `BUS:B<x>:PSIFIVe:BITPERiod <NR1>` | `<x>, <NR1>` | Sets or queries the PSI5 Bit period bus parameter. | `BUS:B<value>:PSIFIVe:BITPERiod <value>` | 374 |
| `BUS:B<x>:PSIFIVe:BITRate {RATE125K\|RATE189K\|RATE83K}` | `{RATE125K\|RATE189K\|RATE83K}` | Sets or queries the PSI5 bitrate. | `BUS:B<value>:PSIFIVe:BITRate RATE125K` | 374 |
| `BUS:B<x>:PSIFIVe:COMM:DIRection {SENSORECU\|ECUSENSor}` | `{SENSORECU\|ECUSENSor}` | Sets or queries the PSI5 bus communication direction. | `BUS:B<value>:PSIFIVe:COMM:DIRection SENSORECU` | 375 |
| `BUS:B<x>:PSIFIVe:DATAA <NR1>` | `<x>, <NR1>` | Sets or queries the PSI5 frame mandatory data region A. | `BUS:B<value>:PSIFIVe:DATAA <value>` | 375 |
| `BUS:B<x>:PSIFIVe:DATAB <NR1>` | `<x>, <NR1>` | Sets or queries the PSI5 frame optional bits of data region B. | `BUS:B<value>:PSIFIVe:DATAB <value>` | 376 |
| `BUS:B<x>:PSIFIVe:DATAFORMat {NIBBLe\|BYTe}` | `{NIBBLe\|BYTe}` | Sets or queries the data format in PSI5 Frame2 packet. | `BUS:B<value>:PSIFIVe:DATAFORMat NIBBLe` | 376 |
| `BUS:B<x>:PSIFIVe:ECUSOURce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the ECU to sensor source channel for the | `BUS:B<value>:PSIFIVe:ECUSOURce CH<value>` | 377 |
| `BUS:B<x>:PSIFIVe:FRAMECONTrol <NR1>` | `<x>, <NR1>` | Sets or queries the PSI5 frame optional control bits. | `BUS:B<value>:PSIFIVe:FRAMECONTrol <value>` | 377 |
| `BUS:B<x>:PSIFIVe:MESSaging {OFF\|ON}` | `{OFF\|ON}` | Sets or queries the PSI5 optional messaging bits. | `BUS:B<value>:PSIFIVe:MESSaging OFF` | 378 |
| `BUS:B<x>:PSIFIVe:STATus <NR1>` | `<x>, <NR1>` | Sets or queries the optional status bits of PSI5. | `BUS:B<value>:PSIFIVe:STATus <value>` | 379 |
| `BUS:B<x>:PSIFIVe:SYNCMODe {PULSEWIDTh\|TOOTHGAP}` | `{PULSEWIDTh\|TOOTHGAP}` | Sets or queries the PSI5 Sync Mode. | `BUS:B<value>:PSIFIVe:SYNCMODe PULSEWIDTh` | 379 |
| `BUS:B<x>:PSIFIVe:SYNCTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the PSI5 threshold for the ECU To Sensor | `BUS:B<value>:PSIFIVe:SYNCTHRESHold <value>` | 380 |
| `BUS:B<x>:PSIFIVe:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the PSI5 threshold for the Sensor To ECU | `BUS:B<value>:PSIFIVe:THRESHold <value>` | 380 |
| `BUS:B<x>:RS232C:BITORDer {LSB\|MSB}` | `{LSB\|MSB}` | Sets or queries the bit order for the specified RS-232 bus. | `BUS:B<value>:RS232C:BITORDer LSB` | 381 |
| `BUS:B<x>:RS232C:BITRate {CUSTOM\|RATE300\|RATE1K\|RATE2K\|RATE9K\|RATE19K\|RATE38K\|RATE115K\|RATE921K}` | `{CUSTOM\|RATE300\|RATE1K\|RATE2K\|RATE9K\|RATE19K\|RATE38K\|RATE115K\|RATE921K}` | Sets or queries the RS-232 bit rate for the specified bus. | `BUS:B<value>:RS232C:BITRate CUSTOM` | 381 |
| `BUS:B<x>:RS232C:BITRate:CUSTom <NR1>` | `<x>, <NR1>` | Sets or queries the RS-232 custom bit rate for the specified bus. | `BUS:B<value>:RS232C:BITRate:CUSTom <value>` | 382 |
| `BUS:B<x>:RS232C:DATABits {7\|8\|9}` | `{7\|8\|9}` | Sets or queries the number of RS-232 data bits for the specified | `BUS:B<value>:RS232C:DATABits 7` | 382 |
| `BUS:B<x>:RS232C:DELIMiter {NULl\|CR\|LF\|SPace\|XFF}` | `{NULl\|CR\|LF\|SPace\|XFF}` | Sets or queries the RS-232 delimiting value for a packet on the | `BUS:B<value>:RS232C:DELIMiter NULl` | 383 |
| `BUS:B<x>:RS232C:DISplaymode {FRame\|PACKET}` | `{FRame\|PACKET}` | Sets or queries the display mode for the specified bus. | `BUS:B<value>:RS232C:DISplaymode FRame` | 384 |
| `BUS:B<x>:RS232C:PARity {NONe\|EVEN\|ODD}` | `{NONe\|EVEN\|ODD}` | Sets or queries the RS-232 parity for the specified bus. | `BUS:B<value>:RS232C:PARity NONe` | 384 |
| `BUS:B<x>:RS232C:POLarity {NORmal\|INVERTed}` | `{NORmal\|INVERTed}` | Sets or queries the RS-232 polarity for the specified bus. | `BUS:B<value>:RS232C:POLarity NORmal` | 385 |
| `BUS:B<x>:RS232C:SOUrce {CH<x>\|CH<x>_D<x>\|REF<x>\|MATH<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|REF<x>\|MATH<x>\|REF<x>_D<x>}` | Sets or queries the RS-232 polarity for the specified bus. | `BUS:B<value>:RS232C:SOUrce CH<value>` | 385 |
| `BUS:B<x>:RS232C:SOUrce:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the RS232 source threshold for the specified bus. | `BUS:B<value>:RS232C:SOUrce:THReshold <value>` | 386 |
| `BUS:B<x>:S8B10B:BITRate` | `<x>` | Sets or queries the 8B10B bit rate for the specified bus. | `BUS:B<value>:S8B10B:BITRate` | 386 |
| `BUS:B<x>:S8B10B:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the 8B10B source for the specified bus. Specifies | `BUS:B<value>:S8B10B:SOUrce CH<value>` | 387 |
| `BUS:B<x>:S8B10B:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the 8B10B threshold for the specified bus. | `BUS:B<value>:S8B10B:THReshold <value>` | 387 |
| `BUS:B<x>:SDLC:BITRate <NR1>` | `<x>, <NR1>` | Sets or queries the bit rate for the specified SDLC bus. | `BUS:B<value>:SDLC:BITRate <value>` | 388 |
| `BUS:B<x>:SDLC:DATA:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the source for the specified bus. | `BUS:B<value>:SDLC:DATA:SOUrce CH<value>` | 388 |
| `BUS:B<x>:SDLC:DATA:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SDLC data source threshold for the specified | `BUS:B<value>:SDLC:DATA:THReshold <value>` | 389 |
| `BUS:B<x>:SDLC:ENCoding {DISCrete\|INVert}` | `{DISCrete\|INVert}` | Sets or queries the SDLC Bus Encoding. | `BUS:B<value>:SDLC:ENCoding DISCrete` | 389 |
| `BUS:B<x>:SDLC:MODulo {8\|128}` | `{8\|128}` | Sets or queries the SDLC Bus Modulo. | `BUS:B<value>:SDLC:MODulo 8` | 390 |
| `BUS:B<x>:SENT:CHANWidth {TWELVEtwelve\|FOURTEENten\|SIXTEENeight}` | `{TWELVEtwelve\|FOURTEENten\|SIXTEENeight}` | Sets or queries SENT fast channel bit widths for the specified | `BUS:B<value>:SENT:CHANWidth TWELVEtwelve` | 390 |
| `BUS:B<x>:SENT:NIBBLECount {THREE\|FOUR\|SIX}` | `{THREE\|FOUR\|SIX}` | Sets or queries SENT data nibbles for the specified bus. | `BUS:B<value>:SENT:NIBBLECount THREE` | 391 |
| `BUS:B<x>:SENT:NUMCHANnel {ONE\|TWO}` | `{ONE\|TWO}` | Sets or queries SENT fast data channels for the specified bus. | `BUS:B<value>:SENT:NUMCHANnel ONE` | 391 |
| `BUS:B<x>:SENT:PAUSEPULSe {NO\|YES}` | `{NO\|YES}` | Sets or queries SENT pause pulse for the specified bus. | `BUS:B<value>:SENT:PAUSEPULSe NO` | 392 |
| `BUS:B<x>:SENT:POLARITY {INVerted\|NORmal}` | `{INVerted\|NORmal}` | Sets or queries SENT Idle State signal polarity for the specified | `BUS:B<value>:SENT:POLARITY INVerted` | 392 |
| `BUS:B<x>:SENT:SLOW {NOne\|ENHANCED4\|ENHANCED8\|SHOrt}` | `{NOne\|ENHANCED4\|ENHANCED8\|SHOrt}` | Sets or queries the SENT slow channel configuration for the | `BUS:B<value>:SENT:SLOW NOne` | 393 |
| `BUS:B<x>:SENT:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the SENT DATA source for the specified bus. | `BUS:B<value>:SENT:SOUrce CH<value>` | 393 |
| `BUS:B<x>:SENT:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the SENT DATA source threshold for the specified | `BUS:B<value>:SENT:THRESHold <value>` | 394 |
| `BUS:B<x>:SENT:TICKTIME <NR3>` | `<x>, <NR3>` | Sets or queries the SENT bus Clock Tick parameter for the | `BUS:B<value>:SENT:TICKTIME <value>` | 394 |
| `BUS:B<x>:SENT:TICKTOLerance <NR3>` | `<x>, <NR3>` | Sets or queries the SENT bus Tick Tolerance percent parameter | `BUS:B<value>:SENT:TICKTOLerance <value>` | 395 |
| `BUS:B<x>:SMBUS:CLOCk:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the clock source for the specified bus. | `BUS:B<value>:SMBUS:CLOCk:SOUrce CH<value>` | 395 |
| `BUS:B<x>:SMBUS:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SMBUS clock source threshold for the | `BUS:B<value>:SMBUS:CLOCk:THReshold <value>` | 396 |
| `BUS:B<x>:SMBUS:DATA:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the data source for the specified bus. | `BUS:B<value>:SMBUS:DATA:SOUrce CH<value>` | 396 |
| `BUS:B<x>:SMBUS:DATA:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SMBUS data source threshold for the | `BUS:B<value>:SMBUS:DATA:THReshold <value>` | 397 |
| `BUS:B<x>:SMBUS:PEC:VALUe {TRUe\|FALSe}` | `{TRUe\|FALSe}` | Sets or queries the SMBUS PEC selection for the specified bus. | `BUS:B<value>:SMBUS:PEC:VALUe TRUe` | 397 |
| `BUS:B<x>:SPACEWIRe:BITRate <NR3>` | `<x>, <NR3>` | Sets or queries the SpaceWire bit rate. | `BUS:B<value>:SPACEWIRe:BITRate <value>` | 398 |
| `BUS:B<x>:SPACEWIRe:DATa:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the source of the SpaceWire Data signal for the | `BUS:B<value>:SPACEWIRe:DATa:SOUrce CH<value>` | 398 |
| `BUS:B<x>:SPACEWIRe:DATa:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the threshold of the SpaceWire Data signal for the | `BUS:B<value>:SPACEWIRe:DATa:THReshold <value>` | 399 |
| `BUS:B<x>:SPACEWIRe:DECode:TYPe {STRObe\|DATARate}` | `{STRObe\|DATARate}` | Sets or queries the decode type for SpaceWire bus decode. | `BUS:B<value>:SPACEWIRe:DECode:TYPe STRObe` | 399 |
| `BUS:B<x>:SPACEWIRe:STRobe:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the source of the SpaceWire Strobe signal for the | `BUS:B<value>:SPACEWIRe:STRobe:SOUrce CH<value>` | 400 |
| `BUS:B<x>:SPACEWIRe:SYNC {DATA\|NULL\|AUTO\|CUSTom}` | `{DATA\|NULL\|AUTO\|CUSTom}` | Sets or queries sync for SpaceWire decoding. | `BUS:B<value>:SPACEWIRe:SYNC DATA` | 401 |
| `BUS:B<x>:SPACEWIRe:SYNC:COUnt <NR1>` | `<x>, <NR1>` | Sets or queries the length of the data string in bytes to be used for | `BUS:B<value>:SPACEWIRe:SYNC:COUnt <value>` | 401 |
| `BUS:B<x>:SPACEWIRe:SYNC:PATTern <NR3>` | `<x>, <NR3>` | Sets or queries sync pattern for SpaceWire decoding. | `BUS:B<value>:SPACEWIRe:SYNC:PATTern <value>` | 402 |
| `BUS:B<x>:SPACEWIRe:SYNC:VALUe <NR3>` | `<x>, <NR3>` | Sets or queries sync value for sync option data. | `BUS:B<value>:SPACEWIRe:SYNC:VALUe <value>` | 402 |
| `BUS:B<x>:SPI:BITOrder {LSB\|MSB}` | `{LSB\|MSB}` | Sets or queries the shift direction used to de-serialize data for the | `BUS:B<value>:SPI:BITOrder LSB` | 403 |
| `BUS:B<x>:SPI:CLOCk:POLarity {FALL\|RISE}` | `{FALL\|RISE}` | Sets or queries the SPI clock (SCLK) polarity for the specified | `BUS:B<value>:SPI:CLOCk:POLarity FALL` | 403 |
| `BUS:B<x>:SPI:CLOCk:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the SPI clock (SCLK) source for the specified bus. | `BUS:B<value>:SPI:CLOCk:SOUrce CH<value>` | 404 |
| `BUS:B<x>:SPI:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SPI Clock (SCLK) source threshold for the | `BUS:B<value>:SPI:CLOCk:THReshold <value>` | 405 |
| `BUS:B<x>:SPI:DATa:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Sets or queries the SPI data (DATA) polarity for the specified bus. | `BUS:B<value>:SPI:DATa:POLarity HIGH` | 405 |
| `BUS:B<x>:SPI:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the number of bits per word for the specified bus. | `BUS:B<value>:SPI:DATa:SIZe <value>` | 406 |
| `BUS:B<x>:SPI:DATa:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the SPI data (DATA) source for the specified bus. | `BUS:B<value>:SPI:DATa:SOUrce CH<value>` | 406 |
| `BUS:B<x>:SPI:DATa:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SPI Data (DATA) source threshold for the | `BUS:B<value>:SPI:DATa:THReshold <value>` | 407 |
| `BUS:B<x>:SPI:FRAMING {IDLE\|SS}` | `{IDLE\|SS}` | Sets or queries the SPI bus framing. | `BUS:B<value>:SPI:FRAMING IDLE` | 407 |
| `BUS:B<x>:SPI:IDLETime <NR3>` | `<x>, <NR3>` | Sets or queries the SPI bus idle time. | `BUS:B<value>:SPI:IDLETime <value>` | 408 |
| `BUS:B<x>:SPI:MISo:DATa:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Sets or queries the SPI MISo Data source polarity for the | `BUS:B<value>:SPI:MISo:DATa:POLarity HIGH` | 408 |
| `BUS:B<x>:SPI:MISo:INPut {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the SPI MISo source for the specified bus. | `BUS:B<value>:SPI:MISo:INPut CH<value>` | 408 |
| `BUS:B<x>:SPI:MISo:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SPI MISo Data source threshold for the | `BUS:B<value>:SPI:MISo:THReshold <value>` | 409 |
| `BUS:B<x>:SPI:MOSi:DATa:POLarity {HIGH\|LOW}` | `{HIGH\|LOW}` | Sets or queries the SPI MOSI source polarity for the specified | `BUS:B<value>:SPI:MOSi:DATa:POLarity HIGH` | 409 |
| `BUS:B<x>:SPI:MOSi:INPut {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the SPI MOSI source for the specified bus. | `BUS:B<value>:SPI:MOSi:INPut CH<value>` | 410 |
| `BUS:B<x>:SPI:MOSi:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SPI MOSI source threshold for the specified | `BUS:B<value>:SPI:MOSi:THReshold <value>` | 410 |
| `BUS:B<x>:SPI:NUMBer:INputs {ONE\|TWO}` | `{ONE\|TWO}` | Sets or queries the number of inputs for the specified bus. | `BUS:B<value>:SPI:NUMBer:INputs ONE` | 411 |
| `BUS:B<x>:SPI:SELect:POLarity {LOW\|HIGH}` | `{LOW\|HIGH}` | Sets or queries the SPI Slave Select (SS) polarity for the specified | `BUS:B<value>:SPI:SELect:POLarity LOW` | 411 |
| `BUS:B<x>:SPI:SELect:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the SPI Slave Select (SS) source for the specified | `BUS:B<value>:SPI:SELect:SOUrce CH<value>` | 412 |
| `BUS:B<x>:SPI:SELect:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the SPI Select (SS) source threshold for the | `BUS:B<value>:SPI:SELect:THReshold <value>` | 413 |
| `BUS:B<x>:SPMI:SCLk:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | This command sets or queries the SPMI Clock (SCLK) source for | `BUS:B<value>:SPMI:SCLk:SOUrce CH<value>` | 413 |
| `BUS:B<x>:SPMI:SCLk:THReshold <NR3>` | `<x>, <NR3>` | This command sets or queries the SPMI Clock (SCLK) source | `BUS:B<value>:SPMI:SCLk:THReshold <value>` | 414 |
| `BUS:B<x>:SPMI:SDATa:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | This command sets or queries the SPMI Data (SDATA) source for | `BUS:B<value>:SPMI:SDATa:SOUrce CH<value>` | 414 |
| `BUS:B<x>:SPMI:SDATa:THReshold <NR3>` | `<x>, <NR3>` | This command sets or queries the SPMI Data (SDATA) source | `BUS:B<value>:SPMI:SDATa:THReshold <value>` | 415 |
| `BUS:B<x>:SVID:ALERT:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries alert source channel for the specified SVID bus. | `BUS:B<value>:SVID:ALERT:SOUrce CH<value>` | 415 |
| `BUS:B<x>:SVID:ALERT:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the alert threshold for the specified SVID bus. | `BUS:B<value>:SVID:ALERT:THReshold <value>` | 416 |
| `BUS:B<x>:SVID:CLOCk:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries clock source channel for the specified SVID bus. | `BUS:B<value>:SVID:CLOCk:SOUrce CH<value>` | 416 |
| `BUS:B<x>:SVID:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the clock threshold for the specified SVID bus. | `BUS:B<value>:SVID:CLOCk:THReshold <value>` | 417 |
| `BUS:B<x>:SVID:DATA:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the data threshold for the specified SVID bus. | `BUS:B<value>:SVID:DATA:THReshold <value>` | 418 |
| `BUS:B<x>:TYPe {ARINC429\| AUDio\| CAN\| ETHernet\| EUSB\| FLEXRAY\| I2C\| I3C\| LIN\| MDIO\| MIL1553B\|` | `<x>` | Sets or queries the bus type specified. | `BUS:B<value>:TYPe {ARINC429 AUDio CAN ETHernet EUSB FLEXRAY I2C I3C LIN MDIO MIL1553B` | 418 |
| `BUS:B<x>:USB:BITRate {FULL\| HIGH\| LOW\| USB3O\| USB31G1\| USB32G1\| USB31G2\| USB32G2\| USB4G2\| USB4G3}` | `{FULL\| HIGH\| LOW\| USB3O\| USB31G1\| USB32G1\| USB31G2\| USB32G2\| USB4G2\| USB4G3}` | Sets or queries the USB bit rate for the specified bus. | `BUS:B<value>:USB:BITRate FULL` | 419 |
| `BUS:B<x>:USB:DATAMINUSTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the USB DATA Minus source threshold for the | `BUS:B<value>:USB:DATAMINUSTHRESHold <value>` | 420 |
| `BUS:B<x>:USB:DATAPLUSTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the USB DATA Plus source threshold for the | `BUS:B<value>:USB:DATAPLUSTHRESHold <value>` | 420 |
| `BUS:B<x>:USB:DISplaymode {ON\|OFF}` | `{ON\|OFF}` | Sets or queries the USB bus packet view. | `BUS:B<value>:USB:DISplaymode ON` | 421 |
| `BUS:B<x>:USB:LANEONE:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the USB data (SDATA) of the Lane 1 source for | `BUS:B<value>:USB:LANEONE:SOUrce CH<value>` | 421 |
| `BUS:B<x>:USB:LANEONE:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the USB data (SDATA) of the Lane 1 threshold for | `BUS:B<value>:USB:LANEONE:THRESHold <value>` | 422 |
| `BUS:B<x>:USB:LANES {SINGLe\|DUAL}` | `{SINGLe\|DUAL}` | Sets or queries the number of lanes for the specified bus. | `BUS:B<value>:USB:LANES SINGLe` | 422 |
| `BUS:B<x>:USB:LANEZERO:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the USB data (SDATA) of the Lane 0 source for | `BUS:B<value>:USB:LANEZERO:SOUrce CH<value>` | 423 |
| `BUS:B<x>:USB:LANEZERO:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the USB data (SDATA) of the Lane 0 threshold for | `BUS:B<value>:USB:LANEZERO:THRESHold <value>` | 423 |
| `BUS:B<x>:USB:LOWTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the USB DATA source Low threshold for the | `BUS:B<value>:USB:LOWTHRESHold <value>` | 424 |
| `BUS:B<x>:USB:SEMATHTHRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the single ended source threshold for the | `BUS:B<value>:USB:SEMATHTHRESHold <value>` | 424 |
| `BUS:B<x>:USB:SIGNALTYpe {SINGLE\|DIFF}` | `{SINGLE\|DIFF}` | Sets or queries the USB signal type for the specified bus. | `BUS:B<value>:USB:SIGNALTYpe SINGLE` | 425 |
| `BUS:B<x>:USB:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the USB Data Source for the specified bus. | `BUS:B<value>:USB:SOUrce CH<value>` | 425 |
| `BUS:B<x>:USB:SOUrce:DMINus {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the USB Data Source for D- input for the specified | `BUS:B<value>:USB:SOUrce:DMINus CH<value>` | 426 |
| `BUS:B<x>:USB:SOUrce:DPLUs {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the USB Data Source for D+ input for the | `BUS:B<value>:USB:SOUrce:DPLUs CH<value>` | 426 |
| `BUS:B<x>:USB:THRESHold <NR3>` | `<x>, <NR3>` | Sets or queries the USB DATA source High threshold for the | `BUS:B<value>:USB:THRESHold <value>` | 427 |
| `BUS:B<x>:USB:TYPe {USB}` | `{USB}` | Sets or queries the bus type or standard for the specified bus. | `BUS:B<value>:USB:TYPe USB` | 428 |

### 3.10 BUSY (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `BUSY?` | `None (query)` | This query-only command returns the status of the instrument. | `BUSY?` | 430 |

### 3.11 CALIBRATE (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `CALibrate:FACtory:STATus?` | `None (query)` | Returns the calibration status. | `CALibrate:FACtory:STATus?` | 431 |
| `CALibrate:INTERNal:STATus?` | `None (query)` | Returns the status of the signal path calibration. | `CALibrate:INTERNal:STATus?` | 432 |
| `CALibrate:PWRUpstatus?` | `None (query)` | Returns the current status of the power-up calibration. | `CALibrate:PWRUpstatus?` | 433 |

### 3.12 CALLOUTS (12 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `CALLOUTS:CALLOUT<x>:BOOKMark:SOURCE CH<x>` | `<x>` | Sets or queries the source of the Bookmark callout type. | `CALLOUTS:CALLOUT<value>:BOOKMark:SOURCE CH<value>` | 434 |
| `CALLOUTS:CALLOUT<x>:BOOKMark:XPOS <NR1>` | `<x>, <NR1>` | Sets or queries the X-Position of the Bookmark callout type. | `CALLOUTS:CALLOUT<value>:BOOKMark:XPOS <value>` | 434 |
| `CALLOUTS:CALLOUT<x>:COLOR <QString>` | `<x>, <QString>` | Sets or queries the text color of the callout. | `CALLOUTS:CALLOUT<value>:COLOR <value>` | 435 |
| `CALLOUTS:CALLOUT<x>:DISPLAYPOSition:X <NR1>` | `<x>, <NR1>` | Sets or queries horizontal display position of the callout text. | `CALLOUTS:CALLOUT<value>:DISPLAYPOSition:X <value>` | 435 |
| `CALLOUTS:CALLOUT<x>:DISPLAYPOSition:Y <NR1>` | `<x>, <NR1>` | Sets or queries vertical display position of the callout text. | `CALLOUTS:CALLOUT<value>:DISPLAYPOSition:Y <value>` | 435 |
| `CALLOUTS:CALLOUT<x>:FONT:BOLD {1\|0}` | `{1\|0}` | Sets or queries the bold state of the callout text. | `CALLOUTS:CALLOUT<value>:FONT:BOLD 1` | 436 |
| `CALLOUTS:CALLOUT<x>:FONT:ITALIC {1\|0}` | `{1\|0}` | Sets or queries the italic state of the callout text. | `CALLOUTS:CALLOUT<value>:FONT:ITALIC 1` | 436 |
| `CALLOUTS:CALLOUT<x>:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the callout text. | `CALLOUTS:CALLOUT<value>:FONT:SIZE <value>` | 436 |
| `CALLOUTS:CALLOUT<x>:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the callout. | `CALLOUTS:CALLOUT<value>:FONT:TYPE <value>` | 437 |
| `CALLOUTS:CALLOUT<x>:FONT:UNDERLine {1\|0}` | `{1\|0}` | Sets or queries the underline state of the callout text. | `CALLOUTS:CALLOUT<value>:FONT:UNDERLine 1` | 437 |
| `CALLOUTS:CALLOUT<x>:TEXT <QString>` | `<x>, <QString>` | Sets or queries the callout text. | `CALLOUTS:CALLOUT<value>:TEXT <value>` | 438 |
| `CALLOUTS:CALLOUT<x>:TYPE {NOTE\|ARROW\|RECTANGLE\|BOOKMARK}` | `{NOTE\|ARROW\|RECTANGLE\|BOOKMARK}` | Sets or queries type of the callout. | `CALLOUTS:CALLOUT<value>:TYPE NOTE` | 438 |

### 3.13 CH<X> (45 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `CH<x>:SV:CENTERFrequency <NR3>` | `<x>, <NR3>` | Sets or queries the center frequency of the specified spectrum trace | `CH<value>:SV:CENTERFrequency <value>` | 465 |
| `CH<x>:SV:POSition <NR3>` | `<x>, <NR3>` | Sets or queries the Spectrum Time setting of the specified spectrum | `CH<value>:SV:POSition <value>` | 465 |
| `CH<x>:SV:SPANABovebw?` | `<x>` | Queries whether the stop frequency for the specified spectrum trace | `CH<value>:SV:SPANABovebw?` | 466 |
| `CH<x>:SV:SPANBELowdc?` | `<x>` | Queries whether the start frequency for the specified spectrum trace | `CH<value>:SV:SPANBELowdc?` | 466 |
| `CH<x>:SV:STARTFrequency?` | `<x>` | Queries the start frequency for the specified spectrum trace channel in | `CH<value>:SV:STARTFrequency?` | 466 |
| `CH<x>:SV:STATE {ON\|OFF}` | `{ON\|OFF}` | Sets or queries the on/off setting of data acquisition for the specified | `CH<value>:SV:STATE ON` | 467 |
| `CH<x>:SV:STOPFrequency?` | `<x>` | Queries the stop frequency of the specified spectrum trace channel for | `CH<value>:SV:STOPFrequency?` | 467 |
| `CH<x>:BANdwidth {<NR3>\|FULl}` | `{<NR3>\|FULl}` | Returns vertical parameters for the specified channel. | `CH<value>:BANdwidth <value>` | 445 |
| `CH<x>:BANdwidth {<NR3>\|FULl}` | `{<NR3>\|FULl}` | Sets or queries the bandwidth of the specified channel. | `CH<value>:BANdwidth <value>` | 445 |
| `CH<x>:COUPling {AC\|DC\|DCR}` | `{AC\|DC\|DCR}` | Sets or queries the coupling setting for the specified channel. | `CH<value>:COUPling AC` | 446 |
| `CH<x>:DESKew <NR3>` | `<x>, <NR3>` | Sets or queries the deskew time for the specified channel. | `CH<value>:DESKew <value>` | 447 |
| `CH<x>:DITHERrange <NR3>` | `<x>, <NR3>` | Sets or queries the amount of dithering for the specified analog | `CH<value>:DITHERrange <value>` | 447 |
| `CH<x>:INVert {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries invert state of the specified channel. | `CH<value>:INVert ON` | 448 |
| `CH<x>:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the specified channel label. | `CH<value>:LABel:COLor <value>` | 448 |
| `CH<x>:LABel:FONT:BOLD {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the bold state of the specified channel label. | `CH<value>:LABel:FONT:BOLD ON` | 448 |
| `CH<x>:LABel:FONT:ITALic {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the italic state of the specified channel label. | `CH<value>:LABel:FONT:ITALic ON` | 449 |
| `CH<x>:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the specified channel label. | `CH<value>:LABel:FONT:SIZE <value>` | 449 |
| `CH<x>:LABel:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the specified channel label. | `CH<value>:LABel:FONT:TYPE <value>` | 450 |
| `CH<x>:LABel:FONT:UNDERline {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the underline state of the specified channel label. | `CH<value>:LABel:FONT:UNDERline ON` | 450 |
| `CH<x>:LABel:NAMe <QString>` | `<x>, <QString>` | Defines or queries the label for the channel waveform. | `CH<value>:LABel:NAMe <value>` | 450 |
| `CH<x>:LABel:XPOS <NR3>` | `<x>, <NR3>` | Sets or queries the X display coordinate for the channel waveform | `CH<value>:LABel:XPOS <value>` | 451 |
| `CH<x>:LABel:YPOS <NR3>` | `<x>, <NR3>` | Sets or queries the Y display coordinate for the channel waveform | `CH<value>:LABel:YPOS <value>` | 451 |
| `CH<x>:OFFSet <NR3>` | `<x>, <NR3>` | Sets or queries the channel offset. | `CH<value>:OFFSet <value>` | 452 |
| `CH<x>:POSition <NR1>` | `<x>, <NR1>` | Sets or queries the vertical position for the specified analog | `CH<value>:POSition <value>` | 452 |
| `CH<x>:PRObe:AUTOZero EXECute` | `<x>` | Returns all information concerning the probe that is attached to | `CH<value>:PRObe:AUTOZero EXECute` | 453 |
| `CH<x>:PRObe:FORCEDRange <NR3>` | `<x>, <NR3>` | Sets the attached probe to its default range, or it queries the | `CH<value>:PRObe:FORCEDRange <value>` | 455 |
| `CH<x>:PRObe:ID:SERnumber?` | `<x>` | Returns the type and serial number of the probe that is attached | `CH<value>:PRObe:ID:SERnumber?` | 458 |
| `CH<x>:PRObe:ID:SERnumber?` | `<x>` | Returns the serial number of the probe that is attached to the | `CH<value>:PRObe:ID:SERnumber?` | 458 |
| `CH<x>:PRObe:ID:TYPe?` | `<x>` | Returns the type of probe that is attached to the specified | `CH<value>:PRObe:ID:TYPe?` | 459 |
| `CH<x>:PRObe:INPUTMode {A\|B\|COMMONMODE\|DIFFERENTIAL}` | `{A\|B\|COMMONMODE\|DIFFERENTIAL}` | Sets or queries the input mode of the probe that is attached to the | `CH<value>:PRObe:INPUTMode A` | 459 |
| `CH<x>:PRObe:INPUTMode:AOFFSet <NR3>` | `<x>, <NR3>` | Sets or queries the A mode offset value of the probe that is | `CH<value>:PRObe:INPUTMode:AOFFSet <value>` | 459 |
| `CH<x>:PRObe:INPUTMode:BOFFSet <NR3>` | `<x>, <NR3>` | Sets or queries the B mode offset value of the probe that is | `CH<value>:PRObe:INPUTMode:BOFFSet <value>` | 460 |
| `CH<x>:PRObe:INPUTMode:COFFSet <NR3>` | `<x>, <NR3>` | Sets or queries the common mode offset value of the probe that is | `CH<value>:PRObe:INPUTMode:COFFSet <value>` | 460 |
| `CH<x>:PRObe:INPUTMode:DOFFSet <NR3>` | `<x>, <NR3>` | Sets or queries the differential mode offset value of the probe that | `CH<value>:PRObe:INPUTMode:DOFFSet <value>` | 461 |
| `CH<x>:PRObe:SET <QString>` | `<x>, <QString>` | Sets or queries aspects of probe accessory user interfaces, for | `CH<value>:PRObe:SET <value>` | 462 |
| `CH<x>:PROBECOntrol {AUTO\|MANual}` | `{AUTO\|MANual}` | Sets or queries the probe range. | `CH<value>:PROBECOntrol AUTO` | 454 |
| `CH<x>:PROBEFunc:EXTAtten <NR3>` | `<x>, <NR3>` | Sets the attenuation value for the specified channel to the | `CH<value>:PROBEFunc:EXTAtten <value>` | 456 |
| `CH<x>:PROBEFunc:EXTDBatten <NR3>` | `<x>, <NR3>` | Sets the attenuation value for the specified channel to the | `CH<value>:PROBEFunc:EXTDBatten <value>` | 456 |
| `CH<x>:PROBEFunc:EXTUnits <QString>` | `<x>, <QString>` | Sets or queries the alternate unit for the external attenuator of the | `CH<value>:PROBEFunc:EXTUnits <value>` | 457 |
| `CH<x>:PROBEFunc:EXTUnits:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the custom units enable state for the specified | `CH<value>:PROBEFunc:EXTUnits:STATE ON` | 457 |
| `CH<x>:PROBETYPE?` | `<x>` | Queries the probe type connected to a specified channel. | `CH<value>:PROBETYPE?` | 463 |
| `CH<x>:SCAle <NR3>` | `<x>, <NR3>` | Sets or returns the vertical scale for the specified analog channel. | `CH<value>:SCAle <value>` | 464 |
| `CH<x>:SCALERATio <NR2>` | `<x>, <NR2>` | Sets or returns the scale ratio for the specified analog channel. | `CH<value>:SCALERATio <value>` | 464 |
| `CH<x>:TERmination <NR3>` | `<x>, <NR3>` | Sets channel input termination. | `CH<value>:TERmination <value>` | 468 |
| `CH<x>:VTERm:BIAS <NR3>` | `<x>, <NR3>` | Sets or queries the termination voltage for the specified channel | `CH<value>:VTERm:BIAS <value>` | 468 |

### 3.14 CH<X>_D<X> (6 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `CH<x>_D<x>:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the label of the specified digital bit. | `CH<value>_D<value>:LABel:COLor <value>` | 442 |
| `CH<x>_D<x>:LABel:FONT:BOLD {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the bold state of the label of the specified digital bit. | `CH<value>_D<value>:LABel:FONT:BOLD ON` | 442 |
| `CH<x>_D<x>:LABel:FONT:ITALic {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the italic state of the label of the specified digital bit. | `CH<value>_D<value>:LABel:FONT:ITALic ON` | 442 |
| `CH<x>_D<x>:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the label of the specified digital bit. | `CH<value>_D<value>:LABel:FONT:SIZE <value>` | 443 |
| `CH<x>_D<x>:LABel:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the label of the specified digital bit, | `CH<value>_D<value>:LABel:FONT:TYPE <value>` | 443 |
| `CH<x>_D<x>:LABel:NAMe <QString>` | `<x>, <QString>` | Sets or queries the label of the specified digital bit. | `CH<value>_D<value>:LABel:NAMe <value>` | 444 |

### 3.15 CH<X>_DALL (6 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `CH<x>_DALL:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the specified digital group label. | `CH<value>_DALL:LABel:COLor <value>` | 439 |
| `CH<x>_DALL:LABel:FONT:BOLD {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the bold state of the specified digital group. | `CH<value>_DALL:LABel:FONT:BOLD ON` | 439 |
| `CH<x>_DALL:LABel:FONT:ITALic {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the italic state of the specified digital group. | `CH<value>_DALL:LABel:FONT:ITALic ON` | 440 |
| `CH<x>_DALL:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the specified digital group. | `CH<value>_DALL:LABel:FONT:SIZE <value>` | 440 |
| `CH<x>_DALL:LABel:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the specified digital group, such as Arial or | `CH<value>_DALL:LABel:FONT:TYPE <value>` | 440 |
| `CH<x>_DALL:LABel:NAMe <QString>` | `<x>, <QString>` | Sets or queries the label of the specified digital group. | `CH<value>_DALL:LABel:NAMe <value>` | 441 |

### 3.16 CURSOR (21 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `CURSor:CUSTom:HCHange:MAINtain {SCReenposition \| XPOSition}` | `{SCReenposition \| XPOSition}` | Sets or queries the On Horizontal Change, Maintain | `CURSor:CUSTom:HCHange:MAINtain SCReenposition ` | 472 |
| `CURSor:CUSTom:HORizontal<x>:DELTa:TOCursor {NONe \| H<x>}` | `{NONe \| H<x>}` | Sets or queries the Delta To cursor for the specified | `CURSor:CUSTom:HORizontal<value>:DELTa:TOCursor NONe ` | 473 |
| `CURSor:CUSTom:HORizontal<x>:DELTa:VALue?` | `<x>` | Queries the delta voltage (or alternate units) value | `CURSor:CUSTom:HORizontal<value>:DELTa:VALue?` | 473 |
| `CURSor:CUSTom:HORizontal<x>:SOURce {CH<x> \| CH<x>_FREQ_VS_TIME \| CH<x>_MAG_VS_TIME \|` | `<x>` | Sets or queries the source for horizontal specified cursor. | `CURSor:CUSTom:HORizontal<value>:SOURce {CH<value>  CH<value>_FREQ_VS_TIME  CH<value>_MAG_VS_TIME ` | 474 |
| `CURSor:CUSTom:HORizontal<x>:UNITs?` | `<x>` | Sets or queries the units of the Y-Position of the | `CURSor:CUSTom:HORizontal<value>:UNITs?` | 474 |
| `CURSor:CUSTom:HORizontal<x>:YPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the Y-Position of the specified horizontal | `CURSor:CUSTom:HORizontal<value>:YPOSition <value>` | 475 |
| `CURSor:CUSTom:LIST?` | `None (query)` | Lists all active custom cursors, horizontal and vertical. | `CURSor:CUSTom:LIST?` | 475 |
| `CURSor:CUSTom:VERTical<x>:DELTa:TOCursor {NONe \| V<x>}` | `{NONe \| V<x>}` | Sets or queries the Delta to cursor for the specified | `CURSor:CUSTom:VERTical<value>:DELTa:TOCursor NONe ` | 476 |
| `CURSor:CUSTom:VERTical<x>:DELTa:VALue?` | `<x>` | Queries the delta voltage (or alternate units) value | `CURSor:CUSTom:VERTical<value>:DELTa:VALue?` | 477 |
| `CURSor:CUSTom:VERTical<x>:DIGital:VALue?` | `<x>` | Queries the digital data value for the indicated cursor. | `CURSor:CUSTom:VERTical<value>:DIGital:VALue?` | 477 |
| `CURSor:CUSTom:VERTical<x>:DVDTime:STATe {ON \| OFF \| 1 \| 0}` | `{ON \| OFF \| 1 \| 0}` | Sets or queries the display state of the specified cursor | `CURSor:CUSTom:VERTical<value>:DVDTime:STATe ON ` | 478 |
| `CURSor:CUSTom:VERTical<x>:DVDTime:VALue?` | `<x>` | Queries the deltaV/deltaT value for the specified cursor | `CURSor:CUSTom:VERTical<value>:DVDTime:VALue?` | 478 |
| `CURSor:CUSTom:VERTical<x>:IDTime:STATe {ON \| OFF \| 1 \| 0}` | `{ON \| OFF \| 1 \| 0}` | Sets or queries the display state of the specified cursor | `CURSor:CUSTom:VERTical<value>:IDTime:STATe ON ` | 479 |
| `CURSor:CUSTom:VERTical<x>:IDTime:VALue?` | `<x>` | Queries the 1/deltaT value for the specified cursor and | `CURSor:CUSTom:VERTical<value>:IDTime:VALue?` | 479 |
| `CURSor:CUSTom:VERTical<x>:SOURce {CH<x> \| CH<x>_DALL \| CH<x>_FREQ_VS_TIME \| CH<x>_MAG_VS_TIME \|` | `<x>` | Sets or queries the source for vertical specified cursor. | `CURSor:CUSTom:VERTical<value>:SOURce {CH<value>  CH<value>_DALL  CH<value>_FREQ_VS_TIME  CH<value>_MAG_VS_TIME ` | 480 |
| `CURSor:CUSTom:VERTical<x>:UNITs?` | `<x>` | Sets or queries the units of the vertical value for the | `CURSor:CUSTom:VERTical<value>:UNITs?` | 480 |
| `CURSor:CUSTom:VERTical<x>:VDELta:VALue?` | `<x>` | Queries the delta voltage value between the indicated | `CURSor:CUSTom:VERTical<value>:VDELta:VALue?` | 481 |
| `CURSor:CUSTom:VERTical<x>:VOLTage:STATe {ON \| OFF \| 1 \| 0}` | `{ON \| OFF \| 1 \| 0}` | Sets or queries the display state of the vertical voltage | `CURSor:CUSTom:VERTical<value>:VOLTage:STATe ON ` | 481 |
| `CURSor:CUSTom:VERTical<x>:VOLTage:VALue?` | `<x>` | Queries the current voltage value for the specified | `CURSor:CUSTom:VERTical<value>:VOLTage:VALue?` | 482 |
| `CURSor:CUSTom:VERTical<x>:XPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the X-Position of the specified vertical | `CURSor:CUSTom:VERTical<value>:XPOSition <value>` | 482 |
| `CURSor:VBArs:POSITIONA <NR3>` | `<NR3>` | Sets or returns the horizontal cursor A position of the | `CURSor:VBArs:POSITIONA <value>` | 483 |

### 3.17 CUSTOMTABLE (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `CUSTOMTABle:LIST? <QString>` | `<QString>` | Queries the list of custom result tables have been added. | `CUSTOMTABle:LIST? <value>` | 486 |

### 3.18 DATA (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `DATa {INIT\|SNAp}` | `{INIT\|SNAp}` | Sets the format and location of the waveform data that is transferred with | `DATa INIT` | 487 |

### 3.19 DESE (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `DESE <NR1>` | `<NR1>` | Sets or queries the bits in the Device Event Status Enable Register. | `DESE <value>` | 495 |

### 3.20 DIAG (4 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `DIAg:LOOP:OPTion {FAIL\|ONCE\|ALWAYS\|ONFAIL\|NTIMES}` | `{FAIL\|ONCE\|ALWAYS\|ONFAIL\|NTIMES}` | Sets or queries the type of looping desired. | `DIAg:LOOP:OPTion FAIL` | 496 |
| `DIAg:LOOP:OPTion:NTIMes <NR1>` | `<NR1>` | Sets or queries how many loops to run. | `DIAg:LOOP:OPTion:NTIMes <value>` | 496 |
| `DIAg:MODe {POST\|EXTENDED\|SERVICE}` | `{POST\|EXTENDED\|SERVICE}` | Sets or queries the diagnostics mode. | `DIAg:MODe POST` | 497 |
| `DIAg:RESUlt?` | `None (query)` | Returns the diagnostics results. | `DIAg:RESUlt?` | 497 |

### 3.21 DIGGRP<X> (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `DIGGRP<x>:D<x>:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the threshold level in volts for specified digital channel. | `DIGGRP<value>:D<value>:THReshold <value>` | 499 |

### 3.22 DISPLAY (121 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `DISplay:MATHFFTView<x>:CURSor:FUNCtion {WAVEform\|VBArs\|HBArs\|SCREEN}` | `{WAVEform\|VBArs\|HBArs\|SCREEN}` | Sets or queries the cursor typein the specified Math-FFT | `DISplay:MATHFFTView<value>:CURSor:FUNCtion WAVEform` | 507 |
| `DISplay:MATHFFTView<x>:CURSor:HBArs:APOSition <NR3>` | `<x>, <NR3>` | Sets or returns the horizontal cursor A position in the | `DISplay:MATHFFTView<value>:CURSor:HBArs:APOSition <value>` | 507 |
| `DISplay:MATHFFTView<x>:CURSor:HBArs:BPOSition <NR3>` | `<x>, <NR3>` | Sets or returns the vertical cursor B position in the | `DISplay:MATHFFTView<value>:CURSor:HBArs:BPOSition <value>` | 508 |
| `DISplay:MATHFFTView<x>:CURSor:MODe {INDEPENDENT\|TRACK}` | `{INDEPENDENT\|TRACK}` | Sets or returns the cursor tracking mode in the specified | `DISplay:MATHFFTView<value>:CURSor:MODe INDEPENDENT` | 509 |
| `DISplay:MATHFFTView<x>:CURSor:ROLOCATION {GRATICULE\|BADGE}` | `{GRATICULE\|BADGE}` | Sets or queries the location to display the specified Math | `DISplay:MATHFFTView<value>:CURSor:ROLOCATION GRATICULE` | 510 |
| `DISplay:MATHFFTView<x>:CURSor:SCREEN:AXPOSition <NR3>` | `<x>, <NR3>` | Sets or returns the horizontal cursor A position in the | `DISplay:MATHFFTView<value>:CURSor:SCREEN:AXPOSition <value>` | 510 |
| `DISplay:MATHFFTView<x>:CURSor:SCREEN:AYPOSition <NR3>` | `<x>, <NR3>` | Sets or returns the vertical cursor A position in the | `DISplay:MATHFFTView<value>:CURSor:SCREEN:AYPOSition <value>` | 511 |
| `DISplay:MATHFFTView<x>:CURSor:SCREEN:BXPOSition <NR3>` | `<x>, <NR3>` | Sets or returns the horizontal cursor B position of the | `DISplay:MATHFFTView<value>:CURSor:SCREEN:BXPOSition <value>` | 511 |
| `DISplay:MATHFFTView<x>:CURSor:SCREEN:BYPOSition <NR3>` | `<x>, <NR3>` | Sets or returns the vertical cursor B position in the | `DISplay:MATHFFTView<value>:CURSor:SCREEN:BYPOSition <value>` | 512 |
| `DISplay:MATHFFTView<x>:CURSor:STATE {ON\|OFF\|0\|1}` | `{ON\|OFF\|0\|1}` | Sets or queries the visible state of cursors in the | `DISplay:MATHFFTView<value>:CURSor:STATE ON` | 512 |
| `DISplay:MATHFFTView<x>:CURSor:VBArs:APOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor A position in the | `DISplay:MATHFFTView<value>:CURSor:VBArs:APOSition <value>` | 513 |
| `DISplay:MATHFFTView<x>:CURSor:VBArs:BPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor B positionin the | `DISplay:MATHFFTView<value>:CURSor:VBArs:BPOSition <value>` | 513 |
| `DISplay:MATHFFTView<x>:CURSor:WAVEform:APOSition <NR3>` | `<x>, <NR3>` | Sets or queries the waveform cursor A position in the | `DISplay:MATHFFTView<value>:CURSor:WAVEform:APOSition <value>` | 514 |
| `DISplay:MATHFFTView<x>:CURSor:WAVEform:BPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the waveform cursor B position in the | `DISplay:MATHFFTView<value>:CURSor:WAVEform:BPOSition <value>` | 515 |
| `DISplay:PLOTView<x>:CURSor:FUNCtion {WAVEFORM\|VBArs\|HBArs\|SCREEN}` | `{WAVEFORM\|VBArs\|HBArs\|SCREEN}` | Sets or queries the cursor mode of the specified cursor | `DISplay:PLOTView<value>:CURSor:FUNCtion WAVEFORM` | 521 |
| `DISplay:PLOTView<x>:CURSor:HBArs:APOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor A position of the | `DISplay:PLOTView<value>:CURSor:HBArs:APOSition <value>` | 522 |
| `DISplay:PLOTView<x>:CURSor:HBArs:BPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor B position of the | `DISplay:PLOTView<value>:CURSor:HBArs:BPOSition <value>` | 523 |
| `DISplay:PLOTView<x>:CURSor:MODe {INDEPENDENT\|TRACK}` | `{INDEPENDENT\|TRACK}` | Sets or queries the cursor tracking mode of the specified | `DISplay:PLOTView<value>:CURSor:MODe INDEPENDENT` | 524 |
| `DISplay:PLOTView<x>:CURSor:ROLOCATION {GRATICULE\|BADGE}` | `{GRATICULE\|BADGE}` | Sets or queries the location to display the specified Plot | `DISplay:PLOTView<value>:CURSor:ROLOCATION GRATICULE` | 525 |
| `DISplay:PLOTView<x>:CURSor:SCREEN:AXPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor A position of the | `DISplay:PLOTView<value>:CURSor:SCREEN:AXPOSition <value>` | 525 |
| `DISplay:PLOTView<x>:CURSor:SCREEN:AYPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor A position of the | `DISplay:PLOTView<value>:CURSor:SCREEN:AYPOSition <value>` | 526 |
| `DISplay:PLOTView<x>:CURSor:SCREEN:BXPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor B position of the | `DISplay:PLOTView<value>:CURSor:SCREEN:BXPOSition <value>` | 526 |
| `DISplay:PLOTView<x>:CURSor:SCREEN:BYPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor B position of the | `DISplay:PLOTView<value>:CURSor:SCREEN:BYPOSition <value>` | 526 |
| `DISplay:PLOTView<x>:CURSor:SPLITMODE {SAME\|SPLIT}` | `{SAME\|SPLIT}` | Sets or queries the cursor source mode in the specified | `DISplay:PLOTView<value>:CURSor:SPLITMODE SAME` | 527 |
| `DISplay:PLOTView<x>:CURSor:STATE {OFF\|ON\|<NR1>}` | `{OFF\|ON\|<NR1>}` | Sets or queries the visible state of the cursor of the | `DISplay:PLOTView<value>:CURSor:STATE OFF` | 527 |
| `DISplay:PLOTView<x>:CURSor:VBArs:APOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor A position of the | `DISplay:PLOTView<value>:CURSor:VBArs:APOSition <value>` | 528 |
| `DISplay:PLOTView<x>:CURSor:VBArs:BPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor B position of the | `DISplay:PLOTView<value>:CURSor:VBArs:BPOSition <value>` | 528 |
| `DISplay:PLOTView<x>:CURSor:WAVEform:APOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor A position of the | `DISplay:PLOTView<value>:CURSor:WAVEform:APOSition <value>` | 529 |
| `DISplay:PLOTView<x>:CURSor:WAVEform:BPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor B position of the | `DISplay:PLOTView<value>:CURSor:WAVEform:BPOSition <value>` | 530 |
| `DISplay:REFFFTView<x>:CURSor:FUNCtion {WAVEform\|VBArs\|HBArs\|SCREEN}` | `{WAVEform\|VBArs\|HBArs\|SCREEN}` | Sets or queries the cursor type of the specified cursor in | `DISplay:REFFFTView<value>:CURSor:FUNCtion WAVEform` | 535 |
| `DISplay:REFFFTView<x>:CURSor:HBArs:APOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor A position of the | `DISplay:REFFFTView<value>:CURSor:HBArs:APOSition <value>` | 535 |
| `DISplay:REFFFTView<x>:CURSor:HBArs:BPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor B position of the | `DISplay:REFFFTView<value>:CURSor:HBArs:BPOSition <value>` | 536 |
| `DISplay:REFFFTView<x>:CURSor:MODe {INDEPENDENT\|TRACK}` | `{INDEPENDENT\|TRACK}` | Sets or queries the cursor tracking mode of the specified | `DISplay:REFFFTView<value>:CURSor:MODe INDEPENDENT` | 537 |
| `DISplay:REFFFTView<x>:CURSor:ROLOCATION {GRATICULE\|BADGE}` | `{GRATICULE\|BADGE}` | Sets or queries the location to display the specified | `DISplay:REFFFTView<value>:CURSor:ROLOCATION GRATICULE` | 538 |
| `DISplay:REFFFTView<x>:CURSor:SCREEN:AXPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor A position of the | `DISplay:REFFFTView<value>:CURSor:SCREEN:AXPOSition <value>` | 539 |
| `DISplay:REFFFTView<x>:CURSor:SCREEN:AYPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor A position of the | `DISplay:REFFFTView<value>:CURSor:SCREEN:AYPOSition <value>` | 539 |
| `DISplay:REFFFTView<x>:CURSor:SCREEN:BXPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor B position of the | `DISplay:REFFFTView<value>:CURSor:SCREEN:BXPOSition <value>` | 540 |
| `DISplay:REFFFTView<x>:CURSor:SCREEN:BYPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical cursor B position of the | `DISplay:REFFFTView<value>:CURSor:SCREEN:BYPOSition <value>` | 540 |
| `DISplay:REFFFTView<x>:CURSor:SPLITMODE {SAME\|SPLIT}` | `{SAME\|SPLIT}` | Sets or queries whether both cursors have same or | `DISplay:REFFFTView<value>:CURSor:SPLITMODE SAME` | 540 |
| `DISplay:REFFFTView<x>:CURSor:STATE {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the visible state of the cursor of the | `DISplay:REFFFTView<value>:CURSor:STATE OFF` | 541 |
| `DISplay:REFFFTView<x>:CURSor:VBArs:APOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor A position of the | `DISplay:REFFFTView<value>:CURSor:VBArs:APOSition <value>` | 541 |
| `DISplay:REFFFTView<x>:CURSor:VBArs:BPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal cursor B position of the | `DISplay:REFFFTView<value>:CURSor:VBArs:BPOSition <value>` | 542 |
| `DISplay:REFFFTView<x>:CURSor:WAVEform:APOSition <NR3>` | `<x>, <NR3>` | Sets or returns the waveform cursor A position in the | `DISplay:REFFFTView<value>:CURSor:WAVEform:APOSition <value>` | 543 |
| `DISplay:REFFFTView<x>:CURSor:WAVEform:BPOSition <NR3>` | `<x>, <NR3>` | Sets or returns the waveform cursor B position in the | `DISplay:REFFFTView<value>:CURSor:WAVEform:BPOSition <value>` | 545 |
| `DISplay:SPECView<x>:CURSor:CURSOR:ASOUrce {AUTO\|CH<x>}` | `{AUTO\|CH<x>}` | Sets or queries the Cursor A source in the Spectrum | `DISplay:SPECView<value>:CURSor:CURSOR:ASOUrce AUTO` | 553 |
| `DISplay:SPECView<x>:CURSor:CURSOR:BSOUrce {AUTO\|CH<x>}` | `{AUTO\|CH<x>}` | Sets or queries the Cursor B source in the Spectrum | `DISplay:SPECView<value>:CURSor:CURSOR:BSOUrce AUTO` | 554 |
| `DISplay:SPECView<x>:CURSor:CURSOR:READout {ABSOLUTE\|DELTA}` | `{ABSOLUTE\|DELTA}` | Sets or queries the Cursor B readout type in the | `DISplay:SPECView<value>:CURSor:CURSOR:READout ABSOLUTE` | 556 |
| `DISplay:SPECView<x>:CURSor:CURSOR:SPLITMODE {SAME\|SPLIT}` | `{SAME\|SPLIT}` | Sets or queries whether both Spectrum View cursors | `DISplay:SPECView<value>:CURSor:CURSOR:SPLITMODE SAME` | 556 |
| `DISplay:SPECView<x>:CURSor:CURSOR:STATE {ON\|OFF}` | `{ON\|OFF}` | Sets or queries the visibility state of the cursors in the | `DISplay:SPECView<value>:CURSor:CURSOR:STATE ON` | 557 |
| `DISplay:WAVEView<x>:CURSor:CURSOR<x>:ASOUrce{AUTO\|CH<x>\|BUS<x>\|MATH<x>\|REF<x>\|PLOT<x>}` | `{AUTO\|CH<x>\|BUS<x>\|MATH<x>\|REF<x>\|PLOT<x>}` | Sets or queries the cursor A source of the specified | `DISplay:WAVEView<value>:CURSor:CURSOR<value>:ASOUrceAUTO` | 568 |
| `DISplay:WAVEView<x>:CURSor:CURSOR<x>:BSOUrce{CH<x>\|BUS<x>\|MATH<x>\|REF<x>\|PLOT<x>}` | `{CH<x>\|BUS<x>\|MATH<x>\|REF<x>\|PLOT<x>}` | Sets or queries the cursor B source of the specified | `DISplay:WAVEView<value>:CURSor:CURSOR<value>:BSOUrceCH<value>` | 569 |
| `DISplay:WAVEView<x>:CURSor:CURSOR<x>:FUNCtion{SCREEN\|WAVEFORM\|VBArs\|HBArs}` | `{SCREEN\|WAVEFORM\|VBArs\|HBArs}` | Sets or queries the cursor mode (SCREEN or DATA) of | `DISplay:WAVEView<value>:CURSor:CURSOR<value>:FUNCtionSCREEN` | 570 |
| `DISplay:WAVEView<x>:CURSor:CURSOR<x>:MODe{INDEPENDENT\|TRACK}` | `{INDEPENDENT\|TRACK}` | Sets or queries the cursor tracking mode of the specified | `DISplay:WAVEView<value>:CURSor:CURSOR<value>:MODeINDEPENDENT` | 572 |
| `DISplay:WAVEView:CURSor:CURSOR1:ROLOCATION {GRATICULE\|BADGE}` | `{GRATICULE\|BADGE}` | Sets or queries the location to display the Waveform | `DISplay:WAVEView:CURSor:CURSOR1:ROLOCATION GRATICULE` | 563 |
| `DISplay:WAVEView<x>:CURSor:CURSOR<x>:SPLITMODE {SAME\|SPLIT}` | `{SAME\|SPLIT}` | Sets or queries the cursor source mode in the specified | `DISplay:WAVEView<value>:CURSor:CURSOR<value>:SPLITMODE SAME` | 575 |
| `DISplay:WAVEView<x>:CURSor:CURSOR<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the visible state of the cursor of the | `DISplay:WAVEView<value>:CURSor:CURSOR<value>:STATE <value>` | 576 |
| `DISplay:COLors {NORMal\|INVERTed}` | `{NORMal\|INVERTed}` | Sets or queries the color mode for the graticule and waveform | `DISplay:COLors NORMal` | 501 |
| `DISplay:GLObal:B<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the display mode (on or off) of the specified bus. | `DISplay:GLObal:B<value>:STATE <value>` | 501 |
| `DISplay:GLObal:CH<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the display mode (on or off) of the specified | `DISplay:GLObal:CH<value>:STATE <value>` | 502 |
| `DISplay:GLObal:MATH<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the display mode (on or off) of the specified math. | `DISplay:GLObal:MATH<value>:STATE <value>` | 502 |
| `DISplay:GLObal:PLOT<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the display mode (on or off) of the specified time | `DISplay:GLObal:PLOT<value>:STATE <value>` | 503 |
| `DISplay:GLObal:REF<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the display mode (on or off) of the specified | `DISplay:GLObal:REF<value>:STATE <value>` | 503 |
| `DISplay:INTENSITy?` | `None (query)` | Returns the waveform and graticule saturation levels. | `DISplay:INTENSITy?` | 504 |
| `DISplay:INTENSITy:BACKLight {LOW\|MEDium\|HIGH}` | `{LOW\|MEDium\|HIGH}` | Sets or queries the waveform backlight intensity settings. | `DISplay:INTENSITy:BACKLight LOW` | 504 |
| `DISplay:INTENSITy:BACKLight:AUTODim:ENAble {ON\|OFF}` | `{ON\|OFF}` | Sets or queries the state of the display auto-dim feature. | `DISplay:INTENSITy:BACKLight:AUTODim:ENAble ON` | 504 |
| `DISplay:INTENSITy:BACKLight:AUTODim:TIMe <NR1>` | `<NR1>` | Sets or queries the amount of time, in minutes, to wait for no user | `DISplay:INTENSITy:BACKLight:AUTODim:TIMe <value>` | 505 |
| `DISplay:MATHFFTView<x>:AUTOScale {OFF\|ON\|<NR1>}` | `{OFF\|ON\|<NR1>}` | Sets or returns the enabled state of autoscale for plots. | `DISplay:MATHFFTView<value>:AUTOScale OFF` | 505 |
| `DISplay:MATHFFTView<x>:GRIDlines {HORizontal\|VERTical\|BOTH}` | `{HORizontal\|VERTical\|BOTH}` | Sets or queries the gridlines setting for the specified Math-FFT | `DISplay:MATHFFTView<value>:GRIDlines HORizontal` | 515 |
| `DISplay:MATHFFTView<x>:ZOOM:XAXIS:FROM <NR3>` | `<x>, <NR3>` | This command sets or queries the top edge value of the zoom x- | `DISplay:MATHFFTView<value>:ZOOM:XAXIS:FROM <value>` | 517 |
| `DISplay:MATHFFTView<x>:ZOOM:XAXIS:TO <NR3>` | `<x>, <NR3>` | This command sets or queries the top edge value of the zoom x- | `DISplay:MATHFFTView<value>:ZOOM:XAXIS:TO <value>` | 517 |
| `DISplay:MATHFFTView<x>:ZOOM:YAXIS:FROM <NR3>` | `<x>, <NR3>` | This command sets or queries the top edge value of the zoom y- | `DISplay:MATHFFTView<value>:ZOOM:YAXIS:FROM <value>` | 518 |
| `DISplay:MATHFFTView<x>:ZOOM:YAXIS:TO <NR3>` | `<x>, <NR3>` | This command sets or queries the top edge value of the zoom y- | `DISplay:MATHFFTView<value>:ZOOM:YAXIS:TO <value>` | 518 |
| `DISplay:MATHFFTView<x>:XAXIS:SCALE {LINEAr\|LOG}` | `{LINEAr\|LOG}` | Sets or queries the x-axis scale setting for FFT Math waveforms. | `DISplay:MATHFFTView<value>:XAXIS:SCALE LINEAr` | 516 |
| `DISplay:MATHFFTView<x>:YAXIS:SCALE {LINEAr\|DBM}` | `{LINEAr\|DBM}` | Sets or queries the y-axis scale setting for FFT Math waveforms. | `DISplay:MATHFFTView<value>:YAXIS:SCALE LINEAr` | 516 |
| `DISplay:MEAS<x>:NAVIgate:TYPE {ALLOCCURRENCES\|FAILURES}` | `{ALLOCCURRENCES\|FAILURES}` | This command sets or returns the badge navigation type. | `DISplay:MEAS<value>:NAVIgate:TYPE ALLOCCURRENCES` | 519 |
| `DISplay:PERSistence {OFF\|AUTO\|INFPersist\|INFInite\|VARpersist\|CLEAR}` | `{OFF\|AUTO\|INFPersist\|INFInite\|VARpersist\|CLEAR}` | Sets or queries display persistence setting. | `DISplay:PERSistence OFF` | 519 |
| `DISplay:PLOTView<x>:AUTOScale {OFF\|ON\|<NR1>}` | `{OFF\|ON\|<NR1>}` | Sets or queries the enabled state of autoscale for plots. | `DISplay:PLOTView<value>:AUTOScale OFF` | 520 |
| `DISplay:PLOTView<x>:GRIDlines {HORizontal\|VERTical\|BOTH}` | `{HORizontal\|VERTical\|BOTH}` | Sets or queries the Grid lines setting of the specified plot. | `DISplay:PLOTView<value>:GRIDlines HORizontal` | 530 |
| `DISplay:PLOTView<x>:XAXIS:SCALE {LINEAR\|LOG}` | `{LINEAR\|LOG}` | Sets or queries the horizontal scale setting for applicable plots | `DISplay:PLOTView<value>:XAXIS:SCALE LINEAR` | 531 |
| `DISplay:PLOTView<x>:YAXIS:SCALE{LINEAR\|LOG}` | `{LINEAR\|LOG}` | Sets or queries the vertical scale setting for applicable plots | `DISplay:PLOTView<value>:YAXIS:SCALELINEAR` | 531 |
| `DISplay:PLOTView<x>:ZOOM:XAXIS:FROM <NR3>` | `<x>, <NR3>` | This command sets or queries the value of the left edge of the | `DISplay:PLOTView<value>:ZOOM:XAXIS:FROM <value>` | 532 |
| `DISplay:PLOTView<x>:ZOOM:XAXIS:TO <NR3>` | `<x>, <NR3>` | This command sets or queries the value of the right edge of the | `DISplay:PLOTView<value>:ZOOM:XAXIS:TO <value>` | 532 |
| `DISplay:PLOTView<x>:ZOOM:YAXIS:FROM <NR3>` | `<x>, <NR3>` | This command sets or queries the bottom value of the zoom y- | `DISplay:PLOTView<value>:ZOOM:YAXIS:FROM <value>` | 532 |
| `DISplay:PLOTView<x>:ZOOM:YAXIS:TO <NR3>` | `<x>, <NR3>` | This command sets or queries the top value of the zoom y-axis in | `DISplay:PLOTView<value>:ZOOM:YAXIS:TO <value>` | 533 |
| `DISplay:REFFFTView<x>:AUTOScale {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the enabled state of auto-scale for plots. | `DISplay:REFFFTView<value>:AUTOScale OFF` | 533 |
| `DISplay:REFFFTView<x>:GRIDlines {HORizontal\|VERTical\|BOTH}` | `{HORizontal\|VERTical\|BOTH}` | Sets or returns the grid lines setting of the plot. | `DISplay:REFFFTView<value>:GRIDlines HORizontal` | 545 |
| `DISplay:REFFFTView<x>:REF:REF<x>:STATE {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the state of the specified reference waveform in | `DISplay:REFFFTView<value>:REF:REF<value>:STATE OFF` | 546 |
| `DISplay:REFFFTView<x>:XAXIS:SCALE {LINEAr\|LOG}` | `{LINEAr\|LOG}` | Sets or queries the x-axis scale setting for REFFFT. | `DISplay:REFFFTView<value>:XAXIS:SCALE LINEAr` | 546 |
| `DISplay:SELect:MATH MATH<x>` | `<x>` | Sets or queries the overall selected math. | `DISplay:SELect:MATH MATH<value>` | 549 |
| `DISplay:SELect:REFerence {NONE\|REF<x>}` | `{NONE\|REF<x>}` | Sets or queries the overall selected reference waveform. | `DISplay:SELect:REFerence NONE` | 549 |
| `DISplay:SELect:SOUrce{NONE\|CH<x>\|BUS<x>\|MATH<x>\|PLOT<x>\|REF<x>}` | `{NONE\|CH<x>\|BUS<x>\|MATH<x>\|PLOT<x>\|REF<x>}` | Sets or queries the overall selected source. | `DISplay:SELect:SOUrceNONE` | 550 |
| `DISplay:SELect:SPECView<x>:SOUrce {CH<x>}` | `{CH<x>}` | Sets or queries the spectrum trace (source channel) to select in | `DISplay:SELect:SPECView<value>:SOUrce CH<value>` | 550 |
| `DISplay:SPECView<x>:CH<x>:VERTical:POSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical position of the specified channel in the | `DISplay:SPECView<value>:CH<value>:VERTical:POSition <value>` | 551 |
| `DISplay:SPECView<x>:CH<x>:VERTical:SCAle <NR3>` | `<x>, <NR3>` | Sets or queries the vertical scale of the specified channel in the | `DISplay:SPECView<value>:CH<value>:VERTical:SCAle <value>` | 552 |
| `DISplay:SPECView<x>:GRAticule {GRId\|TIMe\|FULl\|NONe}` | `{GRId\|TIMe\|FULl\|NONe}` | Sets or queries the type of graticule that is displayed. | `DISplay:SPECView<value>:GRAticule GRId` | 560 |
| `DISplay:SPECView<x>:HORZ {LOG\|LINEAr}` | `{LOG\|LINEAr}` | Sets or queries the horizontal display scaling of the Spectrum | `DISplay:SPECView<value>:HORZ LOG` | 560 |
| `DISplay:SPECView<x>:INTENSITy:GRATicule <NR2>` | `<x>, <NR2>` | Sets or queries the graticule saturation level | `DISplay:SPECView<value>:INTENSITy:GRATicule <value>` | 560 |
| `DISplay:SPECView<x>:INTENSITy:WAVEform <NR2>` | `<x>, <NR2>` | Sets or queries the waveform saturation level. | `DISplay:SPECView<value>:INTENSITy:WAVEform <value>` | 561 |
| `DISplay:SPECView<x>:VIEWStyle {OVErlay\|STAcked}` | `{OVErlay\|STAcked}` | Sets or queries the waveform layout style used by the display. | `DISplay:SPECView<value>:VIEWStyle OVErlay` | 561 |
| `DISplay:SELect:VIEW {WAVEVIEW1\|MATHFFT<x>\|PLOTVIEW<x>\|REFFFT<x>}` | `{WAVEVIEW1\|MATHFFT<x>\|PLOTVIEW<x>\|REFFFT<x>}` | Sets or queries the selected view. | `DISplay:SELect:VIEW WAVEVIEW1` | 550 |
| `DISplay:SELect:WAVEView<x>:SOUrce {CH<x>\|MATH<x>\|BUS<x>\|REF<x>\|PLOT<x>}` | `{CH<x>\|MATH<x>\|BUS<x>\|REF<x>\|PLOT<x>}` | Sets or queries the selected source in the given waveview. | `DISplay:SELect:WAVEView<value>:SOUrce CH<value>` | 551 |
| `DISplay:VARpersist <NR3>` | `<NR3>` | Sets or queries the persistence decay time. | `DISplay:VARpersist <value>` | 562 |
| `DISplay:WAVEform {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Globally enables or disables the waveform display. | `DISplay:WAVEform <value>` | 562 |
| `DISplay:WAVEView<x>:BUS:B<x>:STATE {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the state of the specified bus in the specified | `DISplay:WAVEView<value>:BUS:B<value>:STATE OFF` | 564 |
| `DISplay:WAVEView<x>:CH<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the state of the specified channel in the specified | `DISplay:WAVEView<value>:CH<value>:STATE <value>` | 566 |
| `DISplay:WAVEView<x>:CH<x>:VERTical:POSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical position f the specified channel in the | `DISplay:WAVEView<value>:CH<value>:VERTical:POSition <value>` | 566 |
| `DISplay:WAVEView<x>:CH<x>:VERTical:SCAle <NR3>` | `<x>, <NR3>` | Sets or queries the vertical scale of the specified channel in volts | `DISplay:WAVEView<value>:CH<value>:VERTical:SCAle <value>` | 567 |
| `DISplay:WAVEView<x>:CH<x>_DALL:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the display state of the specified digital channels | `DISplay:WAVEView<value>:CH<value>_DALL:STATE <value>` | 564 |
| `DISplay:WAVEView<x>:CH<x>_D<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the display state of the specified digital channel in | `DISplay:WAVEView<value>:CH<value>_D<value>:STATE <value>` | 565 |
| `DISplay:WAVEView<x>:FILTer {SINX\|LINear}` | `{SINX\|LINear}` | Sets or queries the type of interpolation filter for the display. | `DISplay:WAVEView<value>:FILTer SINX` | 580 |
| `DISplay:WAVEView<x>:GRAticule {GRId\|TIMe\|FULl\|NONe}` | `{GRId\|TIMe\|FULl\|NONe}` | Selects or queries the type of graticule that is displayed. | `DISplay:WAVEView<value>:GRAticule GRId` | 580 |
| `DISplay:WAVEView<x>:INTENSITy:GRATicule <NR2>` | `<x>, <NR2>` | Sets or queries the graticule saturation level. | `DISplay:WAVEView<value>:INTENSITy:GRATicule <value>` | 581 |
| `DISplay:WAVEView<x>:INTENSITy:WAVEform <NR2>` | `<x>, <NR2>` | Sets or queries the waveform saturation level. | `DISplay:WAVEView<value>:INTENSITy:WAVEform <value>` | 581 |
| `DISplay:WAVEView<x>:MATH:MATH<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the state of the specified math waveform in the | `DISplay:WAVEView<value>:MATH:MATH<value>:STATE <value>` | 582 |
| `DISplay:WAVEView<x>:PLOT:PLOT<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the state of the specified trend waveform in the | `DISplay:WAVEView<value>:PLOT:PLOT<value>:STATE <value>` | 584 |
| `DISplay:WAVEView<x>:REF<x>_DALL:FRAMe <NR1>` | `<x>, <NR1>` | Sets or returns the selected frame of the specified digital ref. | `DISplay:WAVEView<value>:REF<value>_DALL:FRAMe <value>` | 585 |
| `DISplay:WAVEView<y>:REF:REF<x>:FRAMe <NR1>` | `<y>, <x>, <NR1>` | Sets or returns the selected frame of the specified analog ref. | `DISplay:WAVEView<value>:REF:REF<value>:FRAMe <value>` | 595 |
| `DISplay:WAVEView<x>:REF:REF<x>:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the state of the specified reference waveform in | `DISplay:WAVEView<value>:REF:REF<value>:STATE <value>` | 585 |
| `DISplay:WAVEView<x>:STYle {VECtors\|DOTsonly}` | `{VECtors\|DOTsonly}` | Sets or queries the waveforms are displayed for analysis mode. | `DISplay:WAVEView<value>:STYle VECtors` | 590 |
| `DISplay:WAVEView<x>:VIEWStyle {OVErlay\|STAcked}` | `{OVErlay\|STAcked}` | Sets or queries the waveform layout style used by the display. | `DISplay:WAVEView<value>:VIEWStyle OVErlay` | 590 |
| `DISplay:WAVEView:GRIDTYPE {MOVEABLE\|FIXED}` | `{MOVEABLE\|FIXED}` | Sets or queries the Waveform View Graticule mode (Fixed or | `DISplay:WAVEView:GRIDTYPE MOVEABLE` | 563 |

### 3.23 DVM (5 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `DVM RESET` | `See manual` | Resets the Digital Voltmeter measurements and history. | `DVM RESET` | 595 |
| `DVM:AUTORange {0\|1\|OFF\|ON}` | `{0\|1\|OFF\|ON}` | Sets or queries the autorange state for the Digital Voltmeter. | `DVM:AUTORange 0` | 595 |
| `DVM:MODe {ACRMS\|ACDCRMS\|DC\|OFF}` | `{ACRMS\|ACDCRMS\|DC\|OFF}` | Specifies or queries the mode to use for the Digital Voltmeter. | `DVM:MODe ACRMS` | 598 |
| `DVM:SOUrce {CH<x>}` | `{CH<x>}` | Sets or queries the source for the Digital Voltmeter. | `DVM:SOUrce CH<value>` | 599 |
| `DVM:TRIGger:FREQuency:COUNTer {0\|1\|OFF\|ON}` | `{0\|1\|OFF\|ON}` | Sets or queries the state of the trigger frequency counter. | `DVM:TRIGger:FREQuency:COUNTer 0` | 599 |

### 3.24 ETHERNET (9 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `ETHERnet:DHCPbootp {ON\|OFF}` | `{ON\|OFF}` | Specifies the network initialization search for a DHCP/BOOTP server. | `ETHERnet:DHCPbootp ON` | 601 |
| `ETHERnet:DNS:IPADDress <QString>` | `<QString>` | Specifies the network Domain Name Server (DNS) IP address. | `ETHERnet:DNS:IPADDress <value>` | 601 |
| `ETHERnet:DOMAINname <QString>` | `<QString>` | Specifies the network domain name. | `ETHERnet:DOMAINname <value>` | 602 |
| `ETHERnet:GATEWay:IPADDress <QString>` | `<QString>` | Specifies the network gateway IP address. | `ETHERnet:GATEWay:IPADDress <value>` | 602 |
| `ETHERnet:IPADDress <QString>` | `<QString>` | Specifies the IP address assigned to the instrument. | `ETHERnet:IPADDress <value>` | 603 |
| `ETHERnet:LXI:LAN:SERVICENAMe <QString>` | `<QString>` | Specifies the mDNS service name used for the LXI interface. | `ETHERnet:LXI:LAN:SERVICENAMe <value>` | 603 |
| `ETHERnet:NAME <QString>` | `<QString>` | Sets or queries the instrument Ethernet hostname assigned to the instrument. | `ETHERnet:NAME <value>` | 604 |
| `ETHERnet:NETWORKCONFig {AUTOmatic\|MANual}` | `{AUTOmatic\|MANual}` | Specifies the Ethernet network configuration setting. | `ETHERnet:NETWORKCONFig AUTOmatic` | 605 |
| `ETHERnet:SUBNETMask <QString>` | `<QString>` | Specifies the network subnet mask value. | `ETHERnet:SUBNETMask <value>` | 606 |

### 3.25 EYEMASK (10 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `EYEMASK:MASK<x>:CTYPE {ABSolute\| RELative}` | `{ABSolute\| RELative}` | Sets or queries the coordinate type of an Eye Mask. | `EYEMASK:MASK<value>:CTYPE ABSolute` | 609 |
| `EYEMASK:MASK<x>:ENAbled {ON\|OFF}` | `{ON\|OFF}` | Enables or disables eye mask testing in the specified plot. | `EYEMASK:MASK<value>:ENAbled ON` | 610 |
| `EYEMASK:MASK<x>:LLIMit <NR3>` | `<x>, <NR3>` | Sets or queries top bound of the undershoot segment. | `EYEMASK:MASK<value>:LLIMit <value>` | 611 |
| `EYEMASK:MASK<x>:MASKfile <QString>` | `<x>, <QString>` | Sets or queries the current mask definition file name for the specified | `EYEMASK:MASK<value>:MASKfile <value>` | 611 |
| `EYEMASK:MASK<x>:OUENable {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Adds or removes the Overshoot and Undershoot segments from an | `EYEMASK:MASK<value>:OUENable ON` | 612 |
| `EYEMASK:MASK<x>:SEG<x>:HEIGht <NR3>` | `<x>, <NR3>` | Sets or queries height of a segment of an eye mask. | `EYEMASK:MASK<value>:SEG<value>:HEIGht <value>` | 614 |
| `EYEMASK:MASK<x>:SEG<x>:POINTS` | `<x>` | Sets or queries the X/Y coordinates of all points in the designated eye | `EYEMASK:MASK<value>:SEG<value>:POINTS` | 614 |
| `EYEMASK:MASK<x>:SEG<x>:WIDTH <NR3>` | `<x>, <NR3>` | Sets or queries width of a segment of an eye mask. | `EYEMASK:MASK<value>:SEG<value>:WIDTH <value>` | 616 |
| `EYEMASK:MASK<x>:TESt:STATUS?` | `<x>` | Returns the mask hit test status for the specified mask test. | `EYEMASK:MASK<value>:TESt:STATUS?` | 618 |
| `EYEMASK:MASK<x>:ULIMit <NR3>` | `<x>, <NR3>` | Sets or queries bottom bound of the overshoot segment. | `EYEMASK:MASK<value>:ULIMit <value>` | 618 |

### 3.26 FILESYSTEM (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `FILESystem:CWD <QString>` | `<QString>` | Sets or queries the current working directory for FILESystem commands. | `FILESystem:CWD <value>` | 621 |
| `FILESystem:MOUNT:TEKDrive <QString>` | `<QString>` | Mounts the TekDrive specified by the quoted string arguments. | `FILESystem:MOUNT:TEKDrive <value>` | 624 |
| `FILESystem:TEKDrive:CODE:EXPirytime?` | `None (query)` | Returns short code in string format. | `FILESystem:TEKDrive:CODE:EXPirytime?` | 626 |

### 3.27 FPANEL (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `FPAnel:TURN {GPKNOB1\|GPKNOB2\|HORZPOS\|HORZScale\|PANKNOB\|TRIGLevel\|VERTPOS\|VERTSCALE\|ZOOM} [,<NR1>]` | `{GPKNOB1\|GPKNOB2\|HORZPOS\|HORZScale\|PANKNOB\|TRIGLevel\|VERTPOS\|VERTSCALE\|ZOOM}` | Emulates a knob turn. | `FPAnel:TURN GPKNOB1 ,<value>` | 629 |

### 3.28 HEADER (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `HEADer {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the Response Header Enable State. | `HEADer <value>` | 630 |

### 3.29 HISLIP (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `HISLip:ENABle {ON \| OFF \| 1 \| 0}` | `{ON \| OFF \| 1 \| 0}` | Enables or disables the HiSLIP server. | `HISLip:ENABle ON ` | 630 |
| `HISLip:ENCRyption {MANDatory \| CLIEnt}` | `{MANDatory \| CLIEnt}` | Sets or queries the encryption mode for the HiSLIP server. | `HISLip:ENCRyption MANDatory ` | 631 |
| `HISLip:PORT <NR1>` | `<NR1>` | Sets or queries sets the TCPIP port for the HiSLIP server connection. | `HISLip:PORT <value>` | 631 |

### 3.30 HISTOGRAM (8 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `HISTogram:HISTogram<x>:BOX <NR3>,<NR3>,<NR3>,<NR3>` | `<x>, <NR3>` | Sets or queries the top, left, bottom and right positions of the | `HISTogram:HISTogram<value>:BOX <value>,<value>,<value>,<value>` | 632 |
| `HISTogram:HISTogram<x>:BSTate {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether the histogram badge is displayed. | `HISTogram:HISTogram<value>:BSTate ON` | 633 |
| `HISTogram:HISTogram<x>:DISPlay {LINEAr\|LOG}` | `{LINEAr\|LOG}` | Sets or queries the histogram scaling display setting. | `HISTogram:HISTogram<value>:DISPlay LINEAr` | 634 |
| `HISTogram:HISTogram<x>:FUNCtion {HORizontal\|VERTical}` | `{HORizontal\|VERTical}` | Sets or queries the histogram mode. | `HISTogram:HISTogram<value>:FUNCtion HORizontal` | 634 |
| `HISTogram:HISTogram<x>:SIZe <NR3>` | `<x>, <NR3>` | Sets or queries the height or width of the specified histogram bins in | `HISTogram:HISTogram<value>:SIZe <value>` | 642 |
| `HISTogram:HISTogram<x>:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries which source waveform will be compared against the | `HISTogram:HISTogram<value>:SOUrce CH<value>` | 642 |
| `HISTogram:HISTogram<x>:STATE {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether histogram calculations are enabled for the | `HISTogram:HISTogram<value>:STATE ON` | 642 |
| `HISTogram:HISTogram<x>:TRANsparency <NR3>` | `<x>, <NR3>` | Sets or queries the transparency of the histogram bins. | `HISTogram:HISTogram<value>:TRANsparency <value>` | 643 |

### 3.31 HORIZONTAL (29 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `HORizontal?` | `None (query)` | Queries the current horizontal settings. | `HORizontal?` | 644 |
| `HORizontal:DELay:MODe {OFF\|ON\|<NR1>}` | `{OFF\|ON\|<NR1>}` | Sets or queries the horizontal delay mode. | `HORizontal:DELay:MODe OFF` | 644 |
| `HORizontal:DELay:TIMe <NR3>` | `<NR3>` | Sets or queries the horizontal delay time | `HORizontal:DELay:TIMe <value>` | 645 |
| `HORizontal:FASTframe:COUNt <NR1>` | `<NR1>` | Returns all information under | `HORizontal:FASTframe:COUNt <value>` | 646 |
| `HORizontal:FASTframe:COUNt <NR1>` | `<NR1>` | Sets or returns the number of frames. | `HORizontal:FASTframe:COUNt <value>` | 646 |
| `HORizontal:FASTframe:MULtipleframes:MODe {OFF\|OVERlay}` | `{OFF\|OVERlay}` | Sets or returns the overlay display type. | `HORizontal:FASTframe:MULtipleframes:MODe OFF` | 647 |
| `HORizontal:FASTframe:REF:FRAme <NR1>` | `<NR1>` | Sets or returns the reference frame number. | `HORizontal:FASTframe:REF:FRAme <value>` | 647 |
| `HORizontal:FASTframe:REF:INCLUde {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or returns whether the reference frame | `HORizontal:FASTframe:REF:INCLUde <value>` | 647 |
| `HORizontal:FASTframe:SELECTED <NR1>` | `<NR1>` | Sets or returns the selected frame number for | `HORizontal:FASTframe:SELECTED <value>` | 648 |
| `HORizontal:FASTframe:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or returns the state of FastFrame. | `HORizontal:FASTframe:STATE <value>` | 648 |
| `HORizontal:FASTframe:SUMFrame {NONe\|AVErage\|ENVelope}` | `{NONe\|AVErage\|ENVelope}` | Sets or returns the summary frame type. | `HORizontal:FASTframe:SUMFrame NONe` | 648 |
| `HORizontal:FASTframe:SUMFrame:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or returns the state of FastFrame summary | `HORizontal:FASTframe:SUMFrame:STATE <value>` | 649 |
| `HORizontal:HISTory:CSTAts {AACQs\|HONLy}` | `{AACQs\|HONLy}` | Sets or queries the history cumulative statistics | `HORizontal:HISTory:CSTAts AACQs` | 652 |
| `HORizontal:HISTory:OVERlay {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether all acquisitions in | `HORizontal:HISTory:OVERlay ON` | 652 |
| `HORizontal:HISTory:REF:ACQ <NR1>` | `<NR1>` | Sets or queries the reference acquisition in | `HORizontal:HISTory:REF:ACQ <value>` | 652 |
| `HORizontal:HISTory:REF:INClude {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether the history reference | `HORizontal:HISTory:REF:INClude ON` | 653 |
| `HORizontal:HISTory:SELected <NR1>` | `<NR1>` | Sets or queries the selected acquisition in | `HORizontal:HISTory:SELected <value>` | 653 |
| `HORizontal:HISTory:STATe {OFF\|ON\|1\|0}` | `{OFF\|ON\|1\|0}` | Sets or queries the state of History. | `HORizontal:HISTory:STATe OFF` | 654 |
| `HORizontal:MODe {AUTO\|MANual}` | `{AUTO\|MANual}` | Sets or queries the horizontal mode. | `HORizontal:MODe AUTO` | 655 |
| `HORizontal:MODe:MANual:CONFIGure {HORIZontalscale\|RECORDLength}` | `{HORIZontalscale\|RECORDLength}` | Sets or queries which horizontal control (scale | `HORizontal:MODe:MANual:CONFIGure HORIZontalscale` | 657 |
| `HORizontal:MODe:RECOrdlength <NR1>` | `<NR1>` | Sets or queries the record length. | `HORizontal:MODe:RECOrdlength <value>` | 657 |
| `HORizontal:MODe:SAMPLERate <NR1>` | `<NR1>` | Sets or queries the sample rate. | `HORizontal:MODe:SAMPLERate <value>` | 657 |
| `HORizontal:MODe:SCAle <NR1>` | `<NR1>` | Sets or queries the horizontal scale. | `HORizontal:MODe:SCAle <value>` | 658 |
| `HORizontal:POSition <NR3>` | `<NR3>` | Sets or queries the waveform horizontal | `HORizontal:POSition <value>` | 658 |
| `HORizontal:RECOrdlength <NR1>` | `<NR1>` | Sets or queries the horizontal record length. | `HORizontal:RECOrdlength <value>` | 659 |
| `HORizontal:SAMPLERate <NR3>` | `<NR3>` | Sets or queries the horizontal sample rate. | `HORizontal:SAMPLERate <value>` | 660 |
| `HORizontal:SAMPLERate:ANALYZemode:MINimum:OVERRide {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the flag which allows override of | `HORizontal:SAMPLERate:ANALYZemode:MINimum:OVERRide OFF` | 660 |
| `HORizontal:SAMPLERate:ANALYZemode:MINimum:VALue {AUTOmatic\|<NR3>}` | `{AUTOmatic\|<NR3>}` | Sets or queries the minimum sample rate used | `HORizontal:SAMPLERate:ANALYZemode:MINimum:VALue AUTOmatic` | 661 |
| `HORizontal:SCAle <NR3>` | `<NR3>` | Sets or queries the horizontal scale. | `HORizontal:SCAle <value>` | 661 |

### 3.32 IEEE 488.2 (8 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `*CAL?` | `None (query)` | Instructs the instrument to perform signal path calibration and returns the | `*CAL?` | 430 |
| `*DDT {<Block>\|<QString>}` | `{<Block>\|<QString>}` | Sets or queries the commands that will be executed by the group execute | `*DDT <value>` | 494 |
| `*LRN?` | `None (query)` | Returns a listing of instrument settings. | `*LRN?` | 669 |
| `*ESE <NR1>` | `<NR1>` | Sets or queries the bits in the Event Status Enable Register. | `*ESE <value>` | 600 |
| `*OPC` | `See manual` | Generates the operation complete message in the standard event status register when | `*OPC` | 963 |
| `*PSC {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the power on status flag. | `*PSC <value>` | 1148 |
| `*PUD {<Block>\|<QString>}` | `{<Block>\|<QString>}` | Sets or queries a string of protected user data. | `*PUD <value>` | 1149 |
| `*SRE <NR1>` | `<NR1>` | Sets or queries the bits in the Service Request Enable Register. | `*SRE <value>` | 1571 |

### 3.33 LICENSE (2 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `LICense:APPID? {<QString>}` | `{<QString>}` | Queries all license parameters. | `LICense:APPID? <value>` | 664 |
| `LICense:APPID? {<QString>}` | `{<QString>}` | Returns a comma-separated list of the active application IDs. | `LICense:APPID? <value>` | 664 |

### 3.34 LOCK (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `LOCk {ALL\|NONe}` | `{ALL\|NONe}` | Sets or queries the front panel and touchscreen lock state. | `LOCk ALL` | 668 |

### 3.35 MASK (13 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `MASK:MASK<x>:DEFinedby {SEGments\|TOLerances}` | `{SEGments\|TOLerances}` | Sets or queries whether the specified mask is defined by segments or | `MASK:MASK<value>:DEFinedby SEGments` | 673 |
| `MASK:MASK<x>:DISplay {ON\|OFF}` | `{ON\|OFF}` | Sets or queries the display state of the mask used for the specified | `MASK:MASK<value>:DISplay ON` | 673 |
| `MASK:MASK<x>:SEG<x>:POINTS` | `<x>` | Sets or queries the X/Y coordinates of all points in the designated | `MASK:MASK<value>:SEG<value>:POINTS` | 674 |
| `MASK:MASK<x>:SOUrce {CH<x>\|REF<x>\|MATH<x>\|RFvsTime}` | `{CH<x>\|REF<x>\|MATH<x>\|RFvsTime}` | Sets or queries analog source for the specified mask test. | `MASK:MASK<value>:SOUrce CH<value>` | 675 |
| `MASK:MASK<x>:TESt:CTHReshold <NR1>` | `<x>, <NR1>` | Sets or queries the number of consecutive waveform violations | `MASK:MASK<value>:TESt:CTHReshold <value>` | 675 |
| `MASK:MASK<x>:TESt:STATE {ON\|OFF}` | `{ON\|OFF}` | Sets or queries state of the specified mask test. | `MASK:MASK<value>:TESt:STATE ON` | 676 |
| `MASK:MASK<x>:TESt:THReshold <NR1>` | `<x>, <NR1>` | Sets or queries the number of waveform violations needed for the | `MASK:MASK<value>:TESt:THReshold <value>` | 677 |
| `MASK:MASK<x>:TOLerance:HABSolute <NR3>` | `<x>, <NR3>` | Sets or queries the mask horizontal tolerance in absolute units of | `MASK:MASK<value>:TOLerance:HABSolute <value>` | 677 |
| `MASK:MASK<x>:TOLerance:HORizontal <NR3>` | `<x>, <NR3>` | Sets or queries the mask horizontal tolerance. | `MASK:MASK<value>:TOLerance:HORizontal <value>` | 678 |
| `MASK:MASK<x>:TOLerance:VABSolute <NR3>` | `<x>, <NR3>` | Sets or queries the mask vertical tolerance in absolute units of the | `MASK:MASK<value>:TOLerance:VABSolute <value>` | 679 |
| `MASK:MASK<x>:TOLerance:VERTical <NR3>` | `<x>, <NR3>` | Sets or queries the mask vertical tolerance. | `MASK:MASK<value>:TOLerance:VERTical <value>` | 679 |
| `MASK:MASK<x>:TTYPe {SCReen\|ABSolute}` | `{SCReen\|ABSolute}` | Sets or queries the type of tolerance values used when defining a | `MASK:MASK<value>:TTYPe SCReen` | 680 |
| `MASK:TESt:WAVEforms <NR1>` | `<NR1>` | Sets or queries the number of waveform acquisitions to test during | `MASK:TESt:WAVEforms <value>` | 681 |

### 3.36 MATHARBFLT<X> (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `MATHArbflt<x>:FILepath <QString>` | `<x>, <QString>` | Sets the file path for a file of filter coefficients and reads the file. | `MATHArbflt<value>:FILepath <value>` | 682 |

### 3.37 MEASUREMENT (273 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `MEASUrement:MEAS<x>:EDGEQUALifier {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the edge qualifier source. | `MEASUrement:MEAS<value>:EDGEQUALifier CH<value>` | 799 |
| `MEASUrement:MEAS<x>:INPUTLEVel <NR2>` | `<x>, <NR2>` | Sets or queries the input trigger voltage level. | `MEASUrement:MEAS<value>:INPUTLEVel <value>` | 831 |
| `MEASUrement:MEAS<x>:MAXVoltage <NR2>` | `<x>, <NR2>` | Sets or queries the maximum input voltage. | `MEASUrement:MEAS<value>:MAXVoltage <value>` | 844 |
| `MEASUrement:MEAS<x>:OUTPUT<x>VOLTage <NR2>` | `<x>, <NR2>` | Sets or queries the voltage level for the specified output | `MEASUrement:MEAS<value>:OUTPUT<value>VOLTage <value>` | 855 |
| `MEASUrement:MEAS<x>:PFREquency <NR3>` | `<x>, <NR3>` | Sets or returns the PJ max frequency value of PSIJ | `MEASUrement:MEAS<value>:PFREquency <value>` | 862 |
| `MEASUrement:MEAS<x>:PTHReshold <NR3>` | `<x>, <NR3>` | Sets or returns the PJ threshold value of PSIJ | `MEASUrement:MEAS<value>:PTHReshold <value>` | 867 |
| `MEASUrement:MEAS<x>:REConstwfm {ON\|OFF}` | `{ON\|OFF}` | Enables or disables reconstructed clock for DPM | `MEASUrement:MEAS<value>:REConstwfm ON` | 868 |
| `MEASUrement:MEAS<x>:REFVOLTAGE<x>Val <NR2>` | `<x>, <NR2>` | Sets or queries the reference voltage per rail of | `MEASUrement:MEAS<value>:REFVOLTAGE<value>Val <value>` | 879 |
| `MEASUrement:MEAS<x>:RFREquency <NR3>` | `<x>, <NR3>` | Sets or returns the center frequency value of PSIJ | `MEASUrement:MEAS<value>:RFREquency <value>` | 886 |
| `MEASUrement:MEAS<x>:RIPPLEFREQ<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the ripple frequency per specified rail for | `MEASUrement:MEAS<value>:RIPPLEFREQ<value>Val <value>` | 886 |
| `MEASUrement:MEAS<x>:RRANGE <NR3>` | `<x>, <NR3>` | Sets or returns the span value of PSIJ measurement. | `MEASUrement:MEAS<value>:RRANGE <value>` | 887 |
| `MEASUrement:MEAS<x>:WAITTime <NR2>` | `<x>, <NR2>` | Sets or queries the wait time. | `MEASUrement:MEAS<value>:WAITTime <value>` | 927 |
| `MEASUrement:HIGHLEVel:EDGEQUALifier {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries global input edge qualifier source. | `MEASUrement:HIGHLEVel:EDGEQUALifier CH<value>` | 753 |
| `MEASUrement:HIGHLEVel:INLOWPass:FREQ <NR3>` | `<NR3>` | Sets or queries global input low pass filter frequency. | `MEASUrement:HIGHLEVel:INLOWPass:FREQ <value>` | 753 |
| `MEASUrement:HIGHLEVel:INLOWPass:SPEC {NONE\|FIRST\|SECOND\|THIRD}` | `{NONE\|FIRST\|SECOND\|THIRD}` | Sets or queries global input low pass filter order. | `MEASUrement:HIGHLEVel:INLOWPass:SPEC NONE` | 754 |
| `MEASUrement:HIGHLEVel:L2LTOL2N {0\|1}` | `{0\|1}` | Enables the Line-to-Line to Line-to-Neutral Conversion. | `MEASUrement:HIGHLEVel:L2LTOL2N 0` | 754 |
| `MEASUrement:HIGHLEVel:LINESelected {ABCB\|ACBC\|BACA\|AN\|BN\|CN}` | `{ABCB\|ACBC\|BACA\|AN\|BN\|CN}` | Sets or queries global input select lines. | `MEASUrement:HIGHLEVel:LINESelected ABCB` | 754 |
| `MEASUrement:HIGHLEVel:OUTEDGEQUALifier {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries global output edge qualifier source. | `MEASUrement:HIGHLEVel:OUTEDGEQUALifier CH<value>` | 755 |
| `MEASUrement:HIGHLEVel:OUTLOWPass:FREQ <NR3>` | `<NR3>` | Sets or queries global output low pass filter frequency. | `MEASUrement:HIGHLEVel:OUTLOWPass:FREQ <value>` | 756 |
| `MEASUrement:HIGHLEVel:OUTLOWPass:SPEC {NONE\|FIRST\|SECOND\|THIRD}` | `{NONE\|FIRST\|SECOND\|THIRD}` | Sets or queries global output low pass filter order. | `MEASUrement:HIGHLEVel:OUTLOWPass:SPEC NONE` | 756 |
| `MEASUrement:HIGHLEVel:OUTL2LTOL2N {0\|1}` | `{0\|1}` | Sets or queries global output Line-to-Line to Line-to-Neutral | `MEASUrement:HIGHLEVel:OUTL2LTOL2N 0` | 755 |
| `MEASUrement:HIGHLEVel:OUTLINESelected {XYZY\|XZYZ\|YXZX\|XN\|YN\|ZN}` | `{XYZY\|XZYZ\|YXZX\|XN\|YN\|ZN}` | Sets or queries global output select lines. | `MEASUrement:HIGHLEVel:OUTLINESelected XYZY` | 756 |
| `MEASUrement:HIGHLEVel:OUTSOURCE {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries global output source. | `MEASUrement:HIGHLEVel:OUTSOURCE CH<value>` | 757 |
| `MEASUrement:HIGHLEVel:OUTWIRing {P1W2V1I1\|P3W3V2I2\|P3W3V3I3\|P3W3\|DCP1W2}` | `{P1W2V1I1\|P3W3V2I2\|P3W3V3I3\|P3W3\|DCP1W2}` | Sets or queries the global output wiring. | `MEASUrement:HIGHLEVel:OUTWIRing P1W2V1I1` | 757 |
| `MEASUrement:HIGHLEVel:SOURCE {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries global input source. | `MEASUrement:HIGHLEVel:SOURCE CH<value>` | 758 |
| `MEASUrement:HIGHLEVel:WIRing {P1W2V1I1\|P1W3V2I2\|P3W3V2I2\|P3W3V3I3\|P3W3\|DCP1W2}` | `{P1W2V1I1\|P1W3V2I2\|P3W3V2I2\|P3W3V3I3\|P3W3\|DCP1W2}` | Sets or queries the wiring configuration for the measurement. | `MEASUrement:HIGHLEVel:WIRing P1W2V1I1` | 758 |
| `MEASUrement:MEAS<x>:COVer {FFREQuency\|AFREQuencies}` | `{FFREQuency\|AFREQuencies}` | Sets or queries the Calculate Over for the Power Quality | `MEASUrement:MEAS<value>:COVer FFREQuency` | 792 |
| `MEASUrement:MEAS<x>:CUSTOMLIMITSFile <QString>` | `<x>, <QString>` | Sets or queries the custom limits file path for custom | `MEASUrement:MEAS<value>:CUSTOMLIMITSFile <value>` | 793 |
| `MEASUrement:MEAS<x>:CYCLemode {RECORD\|CYCLE\|ROTATION}` | `{RECORD\|CYCLE\|ROTATION}` | Sets or queries cycle mode. | `MEASUrement:MEAS<value>:CYCLemode RECORD` | 794 |
| `MEASUrement:MEAS<x>:EDGEQUALONE <QString>` | `<x>, <QString>` | Sets or queries the measurement 1 input edge qualifier one | `MEASUrement:MEAS<value>:EDGEQUALONE <value>` | 799 |
| `MEASUrement:MEAS<x>:EDGEQUALTWO <QString>` | `<x>, <QString>` | Sets or queries the measurement 1 output edge qualifier two | `MEASUrement:MEAS<value>:EDGEQUALTWO <value>` | 800 |
| `MEASUrement:MEAS<x>:FILTERRANGEFROM <NR3>` | `<x>, <NR3>` | Sets or queries harmonics filter from order. | `MEASUrement:MEAS<value>:FILTERRANGEFROM <value>` | 805 |
| `MEASUrement:MEAS<x>:FILTERRANGETO <NR3>` | `<x>, <NR3>` | Sets or queries harmonics filter to order. | `MEASUrement:MEAS<value>:FILTERRANGETO <value>` | 806 |
| `MEASUrement:MEAS<x>:FILTers:LOWPass:FREQ <NR3>` | `<x>, <NR3>` | Sets or queries local input low pass filter frequency. | `MEASUrement:MEAS<value>:FILTers:LOWPass:FREQ <value>` | 808 |
| `MEASUrement:MEAS<x>:FILTers:LOWPass:SPEC {NONE\|FIRST\|SECOND\|THIRD}` | `{NONE\|FIRST\|SECOND\|THIRD}` | Sets or queries local input low pass filter order. | `MEASUrement:MEAS<value>:FILTers:LOWPass:SPEC NONE` | 808 |
| `MEASUrement:MEAS<x>:FREQ <NR3>` | `<x>, <NR3>` | Sets or queries switching frequency for Switching Ripple | `MEASUrement:MEAS<value>:FREQ <value>` | 810 |
| `MEASUrement:MEAS<x>:FUNDCURRent <NR3>` | `<x>, <NR3>` | Sets or queries the fundamental current value for IEC-Class | `MEASUrement:MEAS<value>:FUNDCURRent <value>` | 816 |
| `MEASUrement:MEAS<x>:HARMONICSCLass {CLASSA\|CLASSB\|CLASSC\|CLASSD}` | `{CLASSA\|CLASSB\|CLASSC\|CLASSD}` | Sets or queries the class type for the harmonics | `MEASUrement:MEAS<value>:HARMONICSCLass CLASSA` | 822 |
| `MEASUrement:MEAS<x>:HARMONICSSOURce {CURRENT\|VOLTAGE}` | `{CURRENT\|VOLTAGE}` | Sets or queries harmonics source. | `MEASUrement:MEAS<value>:HARMONICSSOURce CURRENT` | 822 |
| `MEASUrement:MEAS<x>:HARMONICSStd {NONE\| IEC\| IEEE519\| CUSTOM\| REVIEEE5192022}` | `{NONE\| IEC\| IEEE519\| CUSTOM\| REVIEEE5192022}` | Sets or queries harmonics standard. | `MEASUrement:MEAS<value>:HARMONICSStd NONE` | 823 |
| `MEASUrement:MEAS<x>:HARMONICSUNits {LOGARITHM\|LINEAR}` | `{LOGARITHM\|LINEAR}` | Sets or queries harmonics units. | `MEASUrement:MEAS<value>:HARMONICSUNits LOGARITHM` | 823 |
| `MEASUrement:MEAS<x>:HIGHLEVel:CONFIGuration {INPUT\|OUTPUT}` | `{INPUT\|OUTPUT}` | Sets or queries the local input and output configuration. | `MEASUrement:MEAS<value>:HIGHLEVel:CONFIGuration INPUT` | 824 |
| `MEASUrement:MEAS<x>:HIGHLEVel:L2LTOL2N {0\|1}` | `{0\|1}` | Sets or queries local input Line-to-Line to Line-to-Neutral | `MEASUrement:MEAS<value>:HIGHLEVel:L2LTOL2N 0` | 824 |
| `MEASUrement:MEAS<x>:HIGHLEVel:LINESelected {ABCB\|ACBC\|BACA\|AN\|BN\|CN}` | `{ABCB\|ACBC\|BACA\|AN\|BN\|CN}` | Sets or queries local input select lines. | `MEASUrement:MEAS<value>:HIGHLEVel:LINESelected ABCB` | 824 |
| `MEASUrement:MEAS<x>:HIGHLEVel:OUTL2LTOL2N {0\|1}` | `{0\|1}` | Sets or queries local output Line-to-Line to Line-to-Neutral | `MEASUrement:MEAS<value>:HIGHLEVel:OUTL2LTOL2N 0` | 825 |
| `MEASUrement:MEAS<x>:HIGHLEVel:OUTWIRing {P1W2V1I1\|P1W3V2I2\|P3W3V3I3\|P3W4\|DCP1W2}` | `{P1W2V1I1\|P1W3V2I2\|P3W3V3I3\|P3W4\|DCP1W2}` | Sets or queries the local output wiring. | `MEASUrement:MEAS<value>:HIGHLEVel:OUTWIRing P1W2V1I1` | 826 |
| `MEASUrement:MEAS<x>:HIGHLEVel:USEGLOBAL {1\|0\|ON\|OFF}` | `{1\|0\|ON\|OFF}` | Sets or queries the IMDA source settings as global or local. | `MEASUrement:MEAS<value>:HIGHLEVel:USEGLOBAL 1` | 826 |
| `MEASUrement:MEAS<x>:HIGHLEVel:WIRing {P1W2V1I1\|P1W3V2I2\|P3W3V2I2\|P3W3V3I3\|P3W3\|DCP1W2}` | `{P1W2V1I1\|P1W3V2I2\|P3W3V2I2\|P3W3V3I3\|P3W3\|DCP1W2}` | Sets or queries the local Input wiring. | `MEASUrement:MEAS<value>:HIGHLEVel:WIRing P1W2V1I1` | 827 |
| `MEASUrement:MEAS<x>:HTORque <NR1>` | `<x>, <NR1>` | Sets or queries the measurement High Torque value. | `MEASUrement:MEAS<value>:HTORque <value>` | 828 |
| `MEASUrement:MEAS<x>:HVOLtage <NR1>` | `<x>, <NR1>` | Sets or queries the measurement Torque High Voltage value. | `MEASUrement:MEAS<value>:HVOLtage <value>` | 829 |
| `MEASUrement:MEAS<x>:INPUTPOwer <NR3>` | `<x>, <NR3>` | Sets or queries the input power value for IEC-Class C and | `MEASUrement:MEAS<value>:INPUTPOwer <value>` | 831 |
| `MEASUrement:MEAS<x>:LINESelected {ABCB\|ACBC\|BACA\|XYZY\|XZYZ\|YXZX}` | `{ABCB\|ACBC\|BACA\|XYZY\|XZYZ\|YXZX}` | Sets or queries selected lines for the measurement. | `MEASUrement:MEAS<value>:LINESelected ABCB` | 838 |
| `MEASUrement:MEAS<x>:LTORque <NR1>` | `<x>, <NR1>` | Sets or queries the measurement Low Torque value. | `MEASUrement:MEAS<value>:LTORque <value>` | 839 |
| `MEASUrement:MEAS<x>:LVOLtage <NR1>` | `<x>, <NR1>` | Sets or queries the measurement Torque Low Voltage value. | `MEASUrement:MEAS<value>:LVOLtage <value>` | 841 |
| `MEASUrement:MEAS<x>:MECH:CPRotation <NR3>` | `<x>, <NR3>` | Sets or queries the cycles per rotation for the measurement. | `MEASUrement:MEAS<value>:MECH:CPRotation <value>` | 847 |
| `MEASUrement:MEAS<x>:MECH:EINDexz {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the specified mechanical Index Z source. | `MEASUrement:MEAS<value>:MECH:EINDexz ON` | 847 |
| `MEASUrement:MEAS<x>:MECH:GRATio <NR3>` | `<x>, <NR3>` | Sets or queries the gear ratio for the specific measurement. | `MEASUrement:MEAS<value>:MECH:GRATio <value>` | 848 |
| `MEASUrement:MEAS<x>:MECH:MUNits {NM\|OZINCH\|FTLB\|INCHLB\|DEGREES\|RADIANS}` | `{NM\|OZINCH\|FTLB\|INCHLB\|DEGREES\|RADIANS}` | Sets or queries the specified mechanical measurement | `MEASUrement:MEAS<value>:MECH:MUNits NM` | 848 |
| `MEASUrement:MEAS<x>:MECH:PPAirs <NR1>` | `<x>, <NR1>` | Sets or queries the number of pole pairs for the specific | `MEASUrement:MEAS<value>:MECH:PPAirs <value>` | 849 |
| `MEASUrement:MEAS<x>:MECH:PPRotation <NR1>` | `<x>, <NR1>` | Sets or queries the specified pulses per rotation of the | `MEASUrement:MEAS<value>:MECH:PPRotation <value>` | 849 |
| `MEASUrement:MEAS<x>:MECH:STYPe {HSENSOR\|QEI\|RESOLVER\|SCOSINE}` | `{HSENSOR\|QEI\|RESOLVER\|SCOSINE}` | Sets or queries the local measurement sensor type. | `MEASUrement:MEAS<value>:MECH:STYPe HSENSOR` | 850 |
| `MEASUrement:MEAS<x>:ODDEVen {ALL\|EVEN\|ODD}` | `{ALL\|EVEN\|ODD}` | Sets or queries harmonics oddeven. | `MEASUrement:MEAS<value>:ODDEVen ALL` | 852 |
| `MEASUrement:MEAS<x>:OSANgle <NR1>` | `<x>, <NR1>` | Sets or queries the specified measurement Offset angle. | `MEASUrement:MEAS<value>:OSANgle <value>` | 853 |
| `MEASUrement:MEAS<x>:OUTEDGEQUALifier {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries local output edge qualifier source. | `MEASUrement:MEAS<value>:OUTEDGEQUALifier CH<value>` | 854 |
| `MEASUrement:MEAS<x>:POWERFACtor <NR2>` | `<x>, <NR2>` | Sets or queries the power factor value for IEC-Class C type | `MEASUrement:MEAS<value>:POWERFACtor <value>` | 865 |
| `MEASUrement:MEAS<x>:SEQuence {ABC\|ACB}` | `{ABC\|ACB}` | Sets or queries the sequence of hall edges. | `MEASUrement:MEAS<value>:SEQuence ABC` | 889 |
| `MEASUrement:MEAS<x>:SIGNALFREQUEncy {AUTO\|FIFTYHZ\|SIXTYHZ\|FOURHUNDREDHZ\|CUSTOM}` | `{AUTO\|FIFTYHZ\|SIXTYHZ\|FOURHUNDREDHZ\|CUSTOM}` | Sets or queries line frequency for Harmonics and Line Ripple | `MEASUrement:MEAS<value>:SIGNALFREQUEncy AUTO` | 890 |
| `MEASUrement:MEAS<x>:SOURCE {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries local input source. | `MEASUrement:MEAS<value>:SOURCE CH<value>` | 894 |
| `MEASUrement:MEAS<x>:STYPe {VOLTage\| CURRent\| DIFFERENTIAL\| SINGLE\| ACTIVE\| PASSIVE}` | `{VOLTage\| CURRent\| DIFFERENTIAL\| SINGLE\| ACTIVE\| PASSIVE}` | Sets or queries the source type. | `MEASUrement:MEAS<value>:STYPe VOLTage` | 902 |
| `MEASUrement:MEAS<x>:SUNits {RPM\|HZ}` | `{RPM\|HZ}` | Sets or queries the speed units for the specific measurement. | `MEASUrement:MEAS<value>:SUNits RPM` | 911 |
| `MEASUrement:MEAS<x>:TCONstant <NR1>` | `<x>, <NR1>` | Sets or queries the measurement Torque Constant. | `MEASUrement:MEAS<value>:TCONstant <value>` | 912 |
| `MEASUrement:MEAS<x>:TMEThod {SENSOR\|CURRENT}` | `{SENSOR\|CURRENT}` | Sets or queries the measurement Torque Method. | `MEASUrement:MEAS<value>:TMEThod SENSOR` | 914 |
| `MEASUrement:MEAS<x>:TYPe {ACCOMMONMODE\|ACPR\|ACRMS\|AMPLITUDE\|AREA\|BASE\|BITAMPLITUDE\|BITHIGH\|BITLOW\|` | `<x>` | Sets or queries the measurement type for the measurement. | `MEASUrement:MEAS<value>:TYPe {ACCOMMONMODEACPRACRMSAMPLITUDEAREABASEBITAMPLITUDEBITHIGHBITLOW` | 919 |
| `MEASUrement:MECH:EINDexz {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the global mechanical Index Z source. | `MEASUrement:MECH:EINDexz ON` | 939 |
| `MEASUrement:MECH:GRATio <NR3>` | `<NR3>` | Sets or queries the measurement gear ratio. | `MEASUrement:MECH:GRATio <value>` | 940 |
| `MEASUrement:MECH:MUNits {NM\|OZINCH\|FTLB\|INCHLB\|DEGREES\|RADIANS}` | `{NM\|OZINCH\|FTLB\|INCHLB\|DEGREES\|RADIANS}` | Sets or queries the global mechanical measurement results | `MEASUrement:MECH:MUNits NM` | 940 |
| `MEASUrement:MECH:PPAirs <NR1>` | `<NR1>` | Sets or queries the measurement number of pole pairs. | `MEASUrement:MECH:PPAirs <value>` | 941 |
| `MEASUrement:MECH:PPRotation <NR1>` | `<NR1>` | Sets or queries the global pulses per rotation of the | `MEASUrement:MECH:PPRotation <value>` | 941 |
| `MEASUrement:MECH:SOUrce<x> {CH<x>\|MATH<x>\|REF<x>\|CH<x>_D<x>}` | `{CH<x>\|MATH<x>\|REF<x>\|CH<x>_D<x>}` | Sets or queries the global mechanical source of the specified | `MEASUrement:MECH:SOUrce<value> CH<value>` | 942 |
| `MEASUrement:MECH:STYPe {HSENSOR\| QEI\| RESOLVER\| SCOSINE }` | `{HSENSOR\| QEI\| RESOLVER\| SCOSINE }` | Sets or queries the measurement sensor type. | `MEASUrement:MECH:STYPe HSENSOR` | 942 |
| `MEASUrement:ANNOTate {OFF\|AUTO}` | `{OFF\|AUTO}` | This command sets or queries the annotation state for | `MEASUrement:ANNOTate OFF` | 727 |
| `MEASUrement:CH<x>:REFLevels:ABSolute:TYPE {SAME\|UNIQue}` | `{SAME\|UNIQue}` | This command sets or queries the reference level type for the | `MEASUrement:CH<value>:REFLevels:ABSolute:TYPE SAME` | 731 |
| `MEASUrement:CH<x>:REFLevels:BASETop {AUTO\|MINMax\|MEANhistogram\|MODEhistogram\|EYEhistogram}` | `{AUTO\|MINMax\|MEANhistogram\|MODEhistogram\|EYEhistogram}` | This command sets or queries the method used to calculate the | `MEASUrement:CH<value>:REFLevels:BASETop AUTO` | 731 |
| `MEASUrement:CH<x>:REFLevels:METHod {PERCent\|ABSolute}` | `{PERCent\|ABSolute}` | This command sets or queries the method used to calculate | `MEASUrement:CH<value>:REFLevels:METHod PERCent` | 732 |
| `MEASUrement:CH<x>:REFLevels:PERCent:TYPE {TENNinety\|TWENtyeighty\|CUSTom}` | `{TENNinety\|TWENtyeighty\|CUSTom}` | This command specifies or queries the reference level percent | `MEASUrement:CH<value>:REFLevels:PERCent:TYPE TENNinety` | 735 |
| `MEASUrement:CLOCKRecovery:CLOCKMultiplier <NR3>` | `<NR3>` | This command sets or queries the global clock multiplier used for | `MEASUrement:CLOCKRecovery:CLOCKMultiplier <value>` | 737 |
| `MEASUrement:CLOCKRecovery:DAMPing <NR3>` | `<NR3>` | This command sets or queries the global damping value used for | `MEASUrement:CLOCKRecovery:DAMPing <value>` | 783 |
| `MEASUrement:CLOCKRecovery:DATAPath <QString>` | `<QString>` | This command sets or queries the global file containing the data | `MEASUrement:CLOCKRecovery:DATAPath <value>` | 784 |
| `MEASUrement:CLOCKRecovery:DATARate <NR3>` | `<NR3>` | This command sets or queries the global nominal data bit rate | `MEASUrement:CLOCKRecovery:DATARate <value>` | 784 |
| `MEASUrement:CLOCKRecovery:JTFBandwidth <NR3>` | `<NR3>` | This command sets or queries the global JTF bandwidth used for | `MEASUrement:CLOCKRecovery:JTFBandwidth <value>` | 786 |
| `MEASUrement:CLOCKRecovery:LOOPBandwidth <NR3>` | `<NR3>` | This command sets or queries the global loop bandwidth used for | `MEASUrement:CLOCKRecovery:LOOPBandwidth <value>` | 786 |
| `MEASUrement:CLOCKRecovery:METHod {PLL\|CONSTANTCLOCK\|EXPLICITCLOCK}` | `{PLL\|CONSTANTCLOCK\|EXPLICITCLOCK}` | This command sets or queries the global clock recovery method. | `MEASUrement:CLOCKRecovery:METHod PLL` | 787 |
| `MEASUrement:CLOCKRecovery:MODel TYPE<x>` | `<x>` | This command sets or queries the global PLL clock recovery | `MEASUrement:CLOCKRecovery:MODel TYPE<value>` | 787 |
| `MEASUrement:CLOCKRecovery:STAndard {CUSTom\| ENET100\|FW1394BS400B\| FW1394BS800B\| FW1394BS1600B\|` | `See manual` | This command sets or queries the global communications | `MEASUrement:CLOCKRecovery:STAndard {CUSTom ENET100FW1394BS400B FW1394BS800B FW1394BS1600B` | 789 |
| `MEASUrement:DDJMethod {SPECtraldomain\|TIMDomain}` | `{SPECtraldomain\|TIMDomain}` | This command sets or queries the model used to separate-out | `MEASUrement:DDJMethod SPECtraldomain` | 744 |
| `MEASUrement:DIRacmodel {PCIExpress\|FIBREchannel}` | `{PCIExpress\|FIBREchannel}` | This command sets or queries the dirac model used to separate | `MEASUrement:DIRacmodel PCIExpress` | 745 |
| `MEASUrement:DISPLAYUnits {SEConds\|UNITINtervals}` | `{SEConds\|UNITINtervals}` | This command sets or queries the display units used for jitter | `MEASUrement:DISPLAYUnits SEConds` | 745 |
| `MEASUrement:EDGE<x> {RISE\|FALL\|BOTH}` | `{RISE\|FALL\|BOTH}` | Sets or queries the type of the edge for the measurement. | `MEASUrement:EDGE<value> RISE` | 746 |
| `MEASUrement:ENABLEPjitter {OFF\|ON\|1\|0}` | `{OFF\|ON\|1\|0}` | This command sets or queries the state of period jitter analysis | `MEASUrement:ENABLEPjitter OFF` | 746 |
| `MEASUrement:FILTers:BLANKingtime <NR3>` | `<NR3>` | This command sets or queries the global filter blanking time. | `MEASUrement:FILTers:BLANKingtime <value>` | 747 |
| `MEASUrement:FILTers:HIGHPass:FREQ <NR3>` | `<NR3>` | This command sets or queries the global high pass filter | `MEASUrement:FILTers:HIGHPass:FREQ <value>` | 747 |
| `MEASUrement:FILTers:HIGHPass:SPEC {NONE\|FIRST\|SECOND\|THIRD}` | `{NONE\|FIRST\|SECOND\|THIRD}` | This command sets or queries the global high pass filter order. | `MEASUrement:FILTers:HIGHPass:SPEC NONE` | 747 |
| `MEASUrement:FILTers:LOWPass:FREQ <NR3>` | `<NR3>` | This command sets or queries the global low pass filter cutoff | `MEASUrement:FILTers:LOWPass:FREQ <value>` | 748 |
| `MEASUrement:FILTers:LOWPass:SPEC {NONE\|FIRST\|SECOND\|THIRD}` | `{NONE\|FIRST\|SECOND\|THIRD}` | This command sets or queries the global low pass filter order. | `MEASUrement:FILTers:LOWPass:SPEC NONE` | 748 |
| `MEASUrement:FILTers:RAMPtime <NR3>` | `<NR3>` | This command sets or queries the global filter ramp time. | `MEASUrement:FILTers:RAMPtime <value>` | 749 |
| `MEASUrement:GATing {NONE\|SCREEN\|CURSor\|LOGic\|SEARch\|TIMe}` | `{NONE\|SCREEN\|CURSor\|LOGic\|SEARch\|TIMe}` | This command sets or queries the global gating type. | `MEASUrement:GATing NONE` | 749 |
| `MEASUrement:GATing:ACTive {HIGH\|LOW}` | `{HIGH\|LOW}` | This command sets or queries the global gating active level used | `MEASUrement:GATing:ACTive HIGH` | 750 |
| `MEASUrement:GATing:ENDtime <NR3>` | `<NR3>` | Sets or queries the end gate time for all measurements that use | `MEASUrement:GATing:ENDtime <value>` | 750 |
| `MEASUrement:GATing:HYSTeresis <NR3>` | `<NR3>` | This command sets or queries the global gating hysteresis value | `MEASUrement:GATing:HYSTeresis <value>` | 750 |
| `MEASUrement:GATing:LOGICSource {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | This command sets or queries the gating data source used for | `MEASUrement:GATing:LOGICSource CH<value>` | 751 |
| `MEASUrement:GATing:MIDRef <NR3>` | `<NR3>` | This command sets or queries the global gating mid ref value | `MEASUrement:GATing:MIDRef <value>` | 751 |
| `MEASUrement:GATing:SEARCHSource SEARCH<x>` | `<x>` | This command sets or queries the global gating search source | `MEASUrement:GATing:SEARCHSource SEARCH<value>` | 752 |
| `MEASUrement:GATing:STARTtime <NR3>` | `<NR3>` | Sets or queries the start gate time for all measurements that use | `MEASUrement:GATing:STARTtime <value>` | 752 |
| `MEASUrement:INTERp {AUTO\|SINX\|LINear}` | `{AUTO\|SINX\|LINear}` | This command sets or queries the interpolation mode used to | `MEASUrement:INTERp AUTO` | 759 |
| `MEASUrement:JITTermodel {SPECTRAL\|SPECTRALBUJ}` | `{SPECTRAL\|SPECTRALBUJ}` | This command sets or queries the model used to separate | `MEASUrement:JITTermodel SPECTRAL` | 759 |
| `MEASUrement:LOCKRJ {OFF\|ON\|1\|0}` | `{OFF\|ON\|1\|0}` | Sets or queries the state of RJ locking. | `MEASUrement:LOCKRJ OFF` | 760 |
| `MEASUrement:LOCKRJValue <NR3>` | `<NR3>` | Sets or queries the RJ lock value. | `MEASUrement:LOCKRJValue <value>` | 760 |
| `MEASUrement:MATH<x>:REFLevels:BASETop {AUTO\|MINMax\|MEANhistogram\| MODEhistogram\|EYEhistogram}` | `{AUTO\|MINMax\|MEANhistogram\| MODEhistogram\|EYEhistogram}` | This command sets or queries the method used to calculate the | `MEASUrement:MATH<value>:REFLevels:BASETop AUTO` | 764 |
| `MEASUrement:MATH<x>:REFLevels:METHod {PERCent\|ABSolute}` | `{PERCent\|ABSolute}` | This command sets or queries the method used to calculate | `MEASUrement:MATH<value>:REFLevels:METHod PERCent` | 765 |
| `MEASUrement:MEAS<x>:ABANdwidth <NR3>` | `<x>, <NR3>` | Sets or queries the analysis bandwidth for the measurement. | `MEASUrement:MEAS<value>:ABANdwidth <value>` | 769 |
| `MEASUrement:MEAS<x>:ACHANnels <NR3>` | `<x>, <NR3>` | Sets or queries the number of adjacent channels for the | `MEASUrement:MEAS<value>:ACHANnels <value>` | 769 |
| `MEASUrement:MEAS<x>:AMEThod {PARAmetric\| HISTogram\| SVAVG\| SVNORMAL\| FFT}` | `{PARAmetric\| HISTogram\| SVAVG\| SVNORMAL\| FFT}` | Sets or queries the analysis method used to compute eye width or | `MEASUrement:MEAS<value>:AMEThod PARAmetric` | 770 |
| `MEASUrement:MEAS<x>:AMP<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the amplitude values in amplitude profile mode for | `MEASUrement:MEAS<value>:AMP<value>Val <value>` | 770 |
| `MEASUrement:MEAS<x>:ARBW {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the constant amplitude value for PDN | `MEASUrement:MEAS<value>:ARBW ON` | 771 |
| `MEASUrement:MEAS<x>:BIN <NR3>` | `<x>, <NR3>` | This command sets or queries the bin count for the measurement. | `MEASUrement:MEAS<value>:BIN <value>` | 772 |
| `MEASUrement:MEAS<x>:BITAbsolute <NR3>` | `<x>, <NR3>` | Sets or queries the bit center as an absolute value. | `MEASUrement:MEAS<value>:BITAbsolute <value>` | 772 |
| `MEASUrement:MEAS<x>:BITCfgmode {MEAN\|MODE}` | `{MEAN\|MODE}` | This command sets or queries whether the measurement returns | `MEASUrement:MEAS<value>:BITCfgmode MEAN` | 773 |
| `MEASUrement:MEAS<x>:BITEnd <NR3>` | `<x>, <NR3>` | This command sets or queries the bit end as a percentage of the | `MEASUrement:MEAS<value>:BITEnd <value>` | 773 |
| `MEASUrement:MEAS<x>:BITPcnt <NR3>` | `<x>, <NR3>` | This command sets or queries the bit center as a percentage of | `MEASUrement:MEAS<value>:BITPcnt <value>` | 773 |
| `MEASUrement:MEAS<x>:BITSTart <NR3>` | `<x>, <NR3>` | This command sets or queries the bit start as a percentage of the | `MEASUrement:MEAS<value>:BITSTart <value>` | 774 |
| `MEASUrement:MEAS<x>:BITType {ALLBits\|TRANSition\|NONTRANsition}` | `{ALLBits\|TRANSition\|NONTRANsition}` | This command sets or queries the bit type for the measurement. | `MEASUrement:MEAS<value>:BITType ALLBits` | 774 |
| `MEASUrement:MEAS<x>:BMTYPe {TIE\|PERIOD\|NUInterval}` | `{TIE\|PERIOD\|NUInterval}` | Sets or queries the base measurement type for the measurement. | `MEASUrement:MEAS<value>:BMTYPe TIE` | 775 |
| `MEASUrement:MEAS<x>:BURSTEDGTYPe {RISE\|FALL}` | `{RISE\|FALL}` | This command sets or queries the burst edge type for the | `MEASUrement:MEAS<value>:BURSTEDGTYPe RISE` | 775 |
| `MEASUrement:MEAS<x>:CAMPlitude <NR3>` | `<x>, <NR3>` | Sets or queries the constant amplitude value for PDN | `MEASUrement:MEAS<value>:CAMPlitude <value>` | 776 |
| `MEASUrement:MEAS<x>:CPWIDTh <NR3>` | `<x>, <NR3>` | Sets or queries the channel power width for the measurement. | `MEASUrement:MEAS<value>:CPWIDTh <value>` | 792 |
| `MEASUrement:MEAS<x>:CSPACing <NR3>` | `<x>, <NR3>` | Sets or queries the channel spacing for the measurement. | `MEASUrement:MEAS<value>:CSPACing <value>` | 792 |
| `MEASUrement:MEAS<x>:DBDown <NR3>` | `<x>, <NR3>` | Sets or queries the dB down value for the measurement. | `MEASUrement:MEAS<value>:DBDown <value>` | 794 |
| `MEASUrement:MEAS<x>:DELay:EDGE<x> {FALL\|RISe\|BOTH\|SAMEas\|OPPositeas}` | `{FALL\|RISe\|BOTH\|SAMEas\|OPPositeas}` | This command sets or queries the 'to edge' type when EDGE? is | `MEASUrement:MEAS<value>:DELay:EDGE<value> FALL` | 795 |
| `MEASUrement:MEAS<x>:DISPlaystat:ENABle {OFF\|ON\|<NR1>}` | `{OFF\|ON\|<NR1>}` | Turns on and off the display of statistics in measurement badges. | `MEASUrement:MEAS<value>:DISPlaystat:ENABle OFF` | 795 |
| `MEASUrement:MEAS<x>:EAFG:LIMPedance {FIFTY\|HIGHZ}` | `{FIFTY\|HIGHZ}` | Sets or queries the load impedance for external generator in PDN | `MEASUrement:MEAS<value>:EAFG:LIMPedance FIFTY` | 797 |
| `MEASUrement:MEAS<x>:EAFG:OUTPut {CONTINUOUS\|BURST}` | `{CONTINUOUS\|BURST}` | Sets or queries the output state for external generator in PDN | `MEASUrement:MEAS<value>:EAFG:OUTPut CONTINUOUS` | 797 |
| `MEASUrement:MEAS<x>:EAFG:SOURce {CH<x>}` | `{CH<x>}` | Sets or queries the external generator source in PDN | `MEASUrement:MEAS<value>:EAFG:SOURce CH<value>` | 798 |
| `MEASUrement:MEAS<x>:EDGE<x> {RISE\|FALL\|BOTH}` | `{RISE\|FALL\|BOTH}` | This command sets or queries the type of the specified edge, rise | `MEASUrement:MEAS<value>:EDGE<value> RISE` | 798 |
| `MEASUrement:MEAS<x>:EDGEIncre <NR3>` | `<x>, <NR3>` | This command sets or queries the edge increment value for the | `MEASUrement:MEAS<value>:EDGEIncre <value>` | 798 |
| `MEASUrement:MEAS<x>:EDGES:FROMLevel {MID\|LOW\|HIGH}` | `{MID\|LOW\|HIGH}` | This command sets or queries the 'from level' edge for the | `MEASUrement:MEAS<value>:EDGES:FROMLevel MID` | 800 |
| `MEASUrement:MEAS<x>:EDGES:LEVel {HIGH\|LOW\|BOTH}` | `{HIGH\|LOW\|BOTH}` | This sets or queries the level type for the 'time outside level' | `MEASUrement:MEAS<value>:EDGES:LEVel HIGH` | 801 |
| `MEASUrement:MEAS<x>:EDGES:N <NR3>` | `<x>, <NR3>` | The command sets or queries the number of accumulation cycles | `MEASUrement:MEAS<value>:EDGES:N <value>` | 802 |
| `MEASUrement:MEAS<x>:EDGES:TOLevel {HIGH\|MID\|LOW}` | `{HIGH\|MID\|LOW}` | This command sets or queries the 'to level' edge for the | `MEASUrement:MEAS<value>:EDGES:TOLevel HIGH` | 802 |
| `MEASUrement:MEAS<x>:FILTers:BLANKingtime <NR3>` | `<x>, <NR3>` | This command sets or queries the filter blanking time for the | `MEASUrement:MEAS<value>:FILTers:BLANKingtime <value>` | 806 |
| `MEASUrement:MEAS<x>:FILTers:GLOBal {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | This command sets or queries the global flag for filter settings for | `MEASUrement:MEAS<value>:FILTers:GLOBal OFF` | 806 |
| `MEASUrement:MEAS<x>:FILTers:RAMPtime <NR3>` | `<x>, <NR3>` | This command sets or queries the filter ramp time for the | `MEASUrement:MEAS<value>:FILTers:RAMPtime <value>` | 809 |
| `MEASUrement:MEAS<x>:FPARAmeter <NR3>` | `<x>, <NR3>` | Sets or queries the roll off factor for the RRC filter in the | `MEASUrement:MEAS<value>:FPARAmeter <value>` | 809 |
| `MEASUrement:MEAS<x>:FREQ<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the frequency values in amplitude profile mode for | `MEASUrement:MEAS<value>:FREQ<value>Val <value>` | 810 |
| `MEASUrement:MEAS<x>:FROMedge {RISe\|FALL\|BOTH}` | `{RISe\|FALL\|BOTH}` | This command sets or queries the 'from edge' type for the | `MEASUrement:MEAS<value>:FROMedge RISe` | 811 |
| `MEASUrement:MEAS<x>:FTYPe {True\|False}` | `{True\|False}` | Sets or returns whether the RRC filter is enabled or not. | `MEASUrement:MEAS<value>:FTYPe True` | 815 |
| `MEASUrement:MEAS<x>:GADDress <NR3>` | `<x>, <NR3>` | Sets or queries the generator address for PDN measurements. | `MEASUrement:MEAS<value>:GADDress <value>` | 816 |
| `MEASUrement:MEAS<x>:GATing {NONE\|SCREEN\|CURSor\|LOGic\|SEARch\|TIMe}` | `{NONE\|SCREEN\|CURSor\|LOGic\|SEARch\|TIMe}` | This command sets or queries the gating type for the | `MEASUrement:MEAS<value>:GATing NONE` | 817 |
| `MEASUrement:MEAS<x>:GATing:ACTive {HIGH\|LOW}` | `{HIGH\|LOW}` | This command sets or queries the gating active level when the | `MEASUrement:MEAS<value>:GATing:ACTive HIGH` | 817 |
| `MEASUrement:MEAS<x>:GATing:ENDtime <NR3>` | `<x>, <NR3>` | Sets or queries the end gate time for the measurement when | `MEASUrement:MEAS<value>:GATing:ENDtime <value>` | 818 |
| `MEASUrement:MEAS<x>:GATing:GLOBal {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | This command sets or queries the gating settings global flag. | `MEASUrement:MEAS<value>:GATing:GLOBal OFF` | 818 |
| `MEASUrement:MEAS<x>:GATing:HYSTeresis <NR3>` | `<x>, <NR3>` | This command sets or queries the gating hysteresis value when | `MEASUrement:MEAS<value>:GATing:HYSTeresis <value>` | 819 |
| `MEASUrement:MEAS<x>:GATing:LOGICSource {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | This command sets or queries the gating data source when the | `MEASUrement:MEAS<value>:GATing:LOGICSource CH<value>` | 819 |
| `MEASUrement:MEAS<x>:GATing:MIDRef <NR3>` | `<x>, <NR3>` | This command sets or queries the gating mid ref value when the | `MEASUrement:MEAS<value>:GATing:MIDRef <value>` | 820 |
| `MEASUrement:MEAS<x>:GATing:SEARCHSource SEARCH1` | `<x>` | This command sets or queries the gating search source when the | `MEASUrement:MEAS<value>:GATing:SEARCHSource SEARCH1` | 820 |
| `MEASUrement:MEAS<x>:GATing:STARTtime <NR3>` | `<x>, <NR3>` | Sets or queries the start gate time for the measurement when | `MEASUrement:MEAS<value>:GATing:STARTtime <value>` | 820 |
| `MEASUrement:MEAS<x>:GENerator {INTERNAL\|EXTERNAL}` | `{INTERNAL\|EXTERNAL}` | Sets or queries the generator type for PDN measurements. | `MEASUrement:MEAS<value>:GENerator INTERNAL` | 821 |
| `MEASUrement:MEAS<x>:GLOBalref {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | This command sets or queries the reference levels global flag for | `MEASUrement:MEAS<value>:GLOBalref OFF` | 821 |
| `MEASUrement:MEAS<x>:HIGHREFVoltage <NR3>` | `<x>, <NR3>` | Sets or queries the high reference voltage value for the 'time | `MEASUrement:MEAS<value>:HIGHREFVoltage <value>` | 827 |
| `MEASUrement:MEAS<x>:IAFG:LIMPedance {FIFTY\|HIGHZ}` | `{FIFTY\|HIGHZ}` | Sets or queries the load impedance for the internal generator in | `MEASUrement:MEAS<value>:IAFG:LIMPedance FIFTY` | 829 |
| `MEASUrement:MEAS<x>:IAFG:OUTPut {CONTINUOUS\|BURST}` | `{CONTINUOUS\|BURST}` | Sets or queries the output state for the internal generator in PDN | `MEASUrement:MEAS<value>:IAFG:OUTPut CONTINUOUS` | 830 |
| `MEASUrement:MEAS<x>:IDLETime <NR3>` | `<x>, <NR3>` | Sets or queries the idle time for the measurement when the | `MEASUrement:MEAS<value>:IDLETime <value>` | 830 |
| `MEASUrement:MEAS<x>:JITTERSummary:DCD {0\|1}` | `{0\|1}` | This command sets or queries whether DCD is included in the | `MEASUrement:MEAS<value>:JITTERSummary:DCD 0` | 832 |
| `MEASUrement:MEAS<x>:JITTERSummary:DDJ {0\|1}` | `{0\|1}` | This command sets or queries whether DDJ is included in the | `MEASUrement:MEAS<value>:JITTERSummary:DDJ 0` | 832 |
| `MEASUrement:MEAS<x>:JITTERSummary:DJ {0\|1}` | `{0\|1}` | This command sets or queries whether DJ is included in the jitter | `MEASUrement:MEAS<value>:JITTERSummary:DJ 0` | 832 |
| `MEASUrement:MEAS<x>:JITTERSummary:DJDD {0\|1}` | `{0\|1}` | This command sets or queries whether DJ-dd is included in the | `MEASUrement:MEAS<value>:JITTERSummary:DJDD 0` | 833 |
| `MEASUrement:MEAS<x>:JITTERSummary:DR {0\|1}` | `{0\|1}` | This command sets or queries whether Data Rate is included in | `MEASUrement:MEAS<value>:JITTERSummary:DR 0` | 833 |
| `MEASUrement:MEAS<x>:JITTERSummary:ISI {0\|1}` | `{0\|1}` | This command sets or queries whether ISI is included in the jitter | `MEASUrement:MEAS<value>:JITTERSummary:ISI 0` | 834 |
| `MEASUrement:MEAS<x>:JITTERSummary:NPJ {0\|1}` | `{0\|1}` | This command sets or queries whether NPJ is included in the | `MEASUrement:MEAS<value>:JITTERSummary:NPJ 0` | 835 |
| `MEASUrement:MEAS<x>:JITTERSummary:PJ {0\|1}` | `{0\|1}` | This command sets or queries whether PJ is included in the jitter | `MEASUrement:MEAS<value>:JITTERSummary:PJ 0` | 835 |
| `MEASUrement:MEAS<x>:JITTERSummary:PL {0\|1}` | `{0\|1}` | This command sets or queries whether Pattern Length is included | `MEASUrement:MEAS<value>:JITTERSummary:PL 0` | 836 |
| `MEASUrement:MEAS<x>:JITTERSummary:RJ {0\|1}` | `{0\|1}` | This command sets or queries whether RJ is included in the jitter | `MEASUrement:MEAS<value>:JITTERSummary:RJ 0` | 836 |
| `MEASUrement:MEAS<x>:JITTERSummary:RJDD {0\|1}` | `{0\|1}` | This command sets or queries whether RJ-dd is included in the | `MEASUrement:MEAS<value>:JITTERSummary:RJDD 0` | 837 |
| `MEASUrement:MEAS<x>:JITTERSummary:TIE {0\|1}` | `{0\|1}` | This command sets or queries whether TIE is included in the jitter | `MEASUrement:MEAS<value>:JITTERSummary:TIE 0` | 837 |
| `MEASUrement:MEAS<x>:LABel <QString>` | `<x>, <QString>` | This command sets or queries the label for the measurement. | `MEASUrement:MEAS<value>:LABel <value>` | 838 |
| `MEASUrement:MEAS<x>:LOWREFVoltage <NR3>` | `<x>, <NR3>` | This command sets or queries the low reference voltage value for | `MEASUrement:MEAS<value>:LOWREFVoltage <value>` | 839 |
| `MEASUrement:MEAS<x>:MAXCycle <NR1>` | `<x>, <NR1>` | Sets or queries the maximum cycle value for the DDRTERRN and | `MEASUrement:MEAS<value>:MAXCycle <value>` | 842 |
| `MEASUrement:MEAS<x>:MAXSduration <NR3>` | `<x>, <NR3>` | Sets or queries the maximum step duration for PDN | `MEASUrement:MEAS<value>:MAXSduration <value>` | 843 |
| `MEASUrement:MEAS<x>:MEASRange:GLOBal {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the range settings global flag for the | `MEASUrement:MEAS<value>:MEASRange:GLOBal OFF` | 844 |
| `MEASUrement:MEAS<x>:MEASRange:MAX <NR3>` | `<x>, <NR3>` | Sets or queries the range maximum value for the measurement. | `MEASUrement:MEAS<value>:MEASRange:MAX <value>` | 845 |
| `MEASUrement:MEAS<x>:MEASRange:MIN <NR3>` | `<x>, <NR3>` | Sets or queries the range minimum value for the measurement. | `MEASUrement:MEAS<value>:MEASRange:MIN <value>` | 845 |
| `MEASUrement:MEAS<x>:MEASRange:STATE {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the range state for the measurement. | `MEASUrement:MEAS<value>:MEASRange:STATE OFF` | 846 |
| `MEASUrement:MEAS<x>:MINCycle <NR1>` | `<x>, <NR1>` | Sets or queries the minimum cycle value for the DDRTERRN and | `MEASUrement:MEAS<value>:MINCycle <value>` | 850 |
| `MEASUrement:MEAS<x>:NVALUe <N>` | `<x>, <N>` | Sets or queries the number of unit intervals used for the Base | `MEASUrement:MEAS<value>:NVALUe <value>` | 851 |
| `MEASUrement:MEAS<x>:OBWMethod {percOfPwr\|dBDown}` | `{percOfPwr\|dBDown}` | Sets or queries the RF measurement Occupied Bandwidth | `MEASUrement:MEAS<value>:OBWMethod percOfPwr` | 851 |
| `MEASUrement:MEAS<x>:PASSFAILENabled <NR1>` | `<x>, <NR1>` | Sets or returns the pass/fail test enable status. | `MEASUrement:MEAS<value>:PASSFAILENabled <value>` | 856 |
| `MEASUrement:MEAS<x>:PASSFAILHIGHlimit <NR2>` | `<x>, <NR2>` | Sets or returns the high limit for a measurement test. | `MEASUrement:MEAS<value>:PASSFAILHIGHlimit <value>` | 856 |
| `MEASUrement:MEAS<x>:PASSFAILLIMit <NR2>` | `<x>, <NR2>` | Sets or returns the limit for a measurement test. | `MEASUrement:MEAS<value>:PASSFAILLIMit <value>` | 857 |
| `MEASUrement:MEAS<x>:PASSFAILLOWlimit <NR2>` | `<x>, <NR2>` | Sets or returns the low limit for a measurement test. | `MEASUrement:MEAS<value>:PASSFAILLOWlimit <value>` | 857 |
| `MEASUrement:MEAS<x>:PASSFAILMARgin <NR2>` | `<x>, <NR2>` | Sets or returns the allowed margin for limit comparisons for all | `MEASUrement:MEAS<value>:PASSFAILMARgin <value>` | 858 |
| `MEASUrement:MEAS<x>:PASSFAILWHEN {LESSthan\| GREATERthan\| Equals\| NOTEQuals\| INSIDErange\|` | `<x>` | Sets or returns the condition on which a measurement test fails. | `MEASUrement:MEAS<value>:PASSFAILWHEN {LESSthan GREATERthan Equals NOTEQuals INSIDErange` | 859 |
| `MEASUrement:MEAS<x>:PATTERNDETECTION {AUTO\|MANUAL}` | `{AUTO\|MANUAL}` | This command sets or queries the pattern detection type for the | `MEASUrement:MEAS<value>:PATTERNDETECTION AUTO` | 859 |
| `MEASUrement:MEAS<x>:PATTERNLENgth <NR3>` | `<x>, <NR3>` | This command sets or queries the pattern length for the | `MEASUrement:MEAS<value>:PATTERNLENgth <value>` | 860 |
| `MEASUrement:MEAS<x>:PATTERNTYPe {REPeating\|ARBitrary}` | `{REPeating\|ARBitrary}` | This command sets or queries the pattern type for the | `MEASUrement:MEAS<value>:PATTERNTYPe REPeating` | 860 |
| `MEASUrement:MEAS<x>:PDTYpe {AUTO\|CUSTOM}` | `{AUTO\|CUSTOM}` | Sets or queries the peak detection type for PDN measurements. | `MEASUrement:MEAS<value>:PDTYpe AUTO` | 861 |
| `MEASUrement:MEAS<x>:PERFREQ:EDGE {FIRST\|RISE\|FALL}` | `{FIRST\|RISE\|FALL}` | This command sets or queries the edge type of a Period/ | `MEASUrement:MEAS<value>:PERFREQ:EDGE FIRST` | 862 |
| `MEASUrement:MEAS<x>:POLarity {NORMal\|INVerted}` | `{NORMal\|INVerted}` | This command sets or queries the polarity for the measurement | `MEASUrement:MEAS<value>:POLarity NORMal` | 863 |
| `MEASUrement:MEAS<x>:POPower <NR3>` | `<x>, <NR3>` | Sets or queries the Percentage Power to be measured for the | `MEASUrement:MEAS<value>:POPower <value>` | 863 |
| `MEASUrement:MEAS<x>:POPUlation:GLOBal {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | This command sets or queries the population settings global flag. | `MEASUrement:MEAS<value>:POPUlation:GLOBal OFF` | 863 |
| `MEASUrement:MEAS<x>:PPD <NR3>` | `<x>, <NR3>` | Sets or queries the points per decade for PDN measurements. | `MEASUrement:MEAS<value>:PPD <value>` | 865 |
| `MEASUrement:MEAS<x>:PWIDth <NR3>` | `<x>, <NR3>` | Sets or returns pulse width. | `MEASUrement:MEAS<value>:PWIDth <value>` | 867 |
| `MEASUrement:MEAS<x>:RBW<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the rbw values in amplitude profile mode for PDN | `MEASUrement:MEAS<value>:RBW<value>Val <value>` | 868 |
| `MEASUrement:MEAS<x>:REFLevels<x>:METHod {PERCent\|ABSolute}` | `{PERCent\|ABSolute}` | This command sets or queries the method used to calculate | `MEASUrement:MEAS<value>:REFLevels<value>:METHod PERCent` | 874 |
| `MEASUrement:MEAS<x>:REFMode {AUTO\|MANual}` | `{AUTO\|MANual}` | This command sets or queries the reference level mode for the | `MEASUrement:MEAS<value>:REFMode AUTO` | 878 |
| `MEASUrement:MEAS<x>:REFVoltage <NR3>` | `<x>, <NR3>` | This command sets or queries the reference voltage value for the | `MEASUrement:MEAS<value>:REFVoltage <value>` | 878 |
| `MEASUrement:MEAS<x>:RVOLtage <NR3>` | `<x>, <NR3>` | Sets or queries the rail voltage value for PDN measurements. | `MEASUrement:MEAS<value>:RVOLtage <value>` | 889 |
| `MEASUrement:MEAS<x>:SCURrent <NR3>` | `<x>, <NR3>` | Sets or queries the step current value for PDN measurements. | `MEASUrement:MEAS<value>:SCURrent <value>` | 889 |
| `MEASUrement:MEAS<x>:SIGNALType {CLOCK\|DATA\|AUTO}` | `{CLOCK\|DATA\|AUTO}` | Sets or queries the signal type of source 1 for the measurement. | `MEASUrement:MEAS<value>:SIGNALType CLOCK` | 891 |
| `MEASUrement:MEAS<x>:SJBANdwidth <NR3>` | `<x>, <NR3>` | Sets or queries the SJ Bandwidth value. | `MEASUrement:MEAS<value>:SJBANdwidth <value>` | 891 |
| `MEASUrement:MEAS<x>:SMOOTHINGFILTER <NR1>` | `<x>, <NR1>` | Sets and queries the status of smoothing filter. | `MEASUrement:MEAS<value>:SMOOTHINGFILTER <value>` | 893 |
| `MEASUrement:MEAS<x>:SOUrce<x>` | `<x>` | Sets or queries the measurement source. | `MEASUrement:MEAS<value>:SOUrce<value>` | 894 |
| `MEASUrement:MEAS<x>:SPAN<x>Val <NR3>` | `<x>, <NR3>` | Sets and queries the span value for a measurement | `MEASUrement:MEAS<value>:SPAN<value>Val <value>` | 895 |
| `MEASUrement:MEAS<x>:SPFRequency <NR3>` | `<x>, <NR3>` | Sets or queries the stop frequency value for PDN measurements. | `MEASUrement:MEAS<value>:SPFRequency <value>` | 895 |
| `MEASUrement:MEAS<x>:SPRofile {AUTO\|CUSTOM}` | `{AUTO\|CUSTOM}` | Sets or queries the sweep profile for PDN measurements. | `MEASUrement:MEAS<value>:SPRofile AUTO` | 896 |
| `MEASUrement:MEAS<x>:SRATe <NR3>` | `<x>, <NR3>` | Sets or queries the symbol rate for the RRC filter in the | `MEASUrement:MEAS<value>:SRATe <value>` | 896 |
| `MEASUrement:MEAS<x>:SRHo {ON\|OFF}` | `{ON\|OFF}` | Enables or disables the rho waveform for TDR measurement. | `MEASUrement:MEAS<value>:SRHo ON` | 897 |
| `MEASUrement:MEAS<x>:SSC:NOMinalfreq <NR3>` | `<x>, <NR3>` | This command sets or queries the user-defined frequency for the | `MEASUrement:MEAS<value>:SSC:NOMinalfreq <value>` | 897 |
| `MEASUrement:MEAS<x>:STFRequency <NR3>` | `<x>, <NR3>` | Sets or queries the start frequency value for PDN measurements. | `MEASUrement:MEAS<value>:STFRequency <value>` | 899 |
| `MEASUrement:MEAS<x>:TBER <QString>` | `<x>, <QString>` | This command sets or queries the TBER value for the | `MEASUrement:MEAS<value>:TBER <value>` | 912 |
| `MEASUrement:MEAS<x>:TCKAVG <NR3>` | `<x>, <NR3>` | This command sets or queries the average clock period value | `MEASUrement:MEAS<value>:TCKAVG <value>` | 912 |
| `MEASUrement:MEAS<x>:TIMINGMode {EACHCLOCKCYCLE\|TWOCLOCKCYCLES}` | `{EACHCLOCKCYCLE\|TWOCLOCKCYCLES}` | This command sets or queries the Timing mode for the specified | `MEASUrement:MEAS<value>:TIMINGMode EACHCLOCKCYCLE` | 913 |
| `MEASUrement:MEAS<x>:TLEVel {PERCent\|ABSolute}` | `{PERCent\|ABSolute}` | This command sets or queries whether histogram center is | `MEASUrement:MEAS<value>:TLEVel PERCent` | 914 |
| `MEASUrement:MEAS<x>:TOEdge {SAMEas\|OPPositeas\|RISe\|FALL\|BOTH}` | `{SAMEas\|OPPositeas\|RISe\|FALL\|BOTH}` | This command sets or queries the 'to edge' type for the | `MEASUrement:MEAS<value>:TOEdge SAMEas` | 915 |
| `MEASUrement:MEAS<x>:TRANSition {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | This command sets or queries the transition edges flag for the | `MEASUrement:MEAS<value>:TRANSition <value>` | 919 |
| `MEASUrement:MEAS<x>:VLEVel {PERCent\|ABSolute}` | `{PERCent\|ABSolute}` | Sets or queries whether histogram center is percentage relative to | `MEASUrement:MEAS<value>:VLEVel PERCent` | 927 |
| `MEASUrement:MEAS<x>:WIDTh <NR1>` | `<x>, <NR1>` | Sets or queries the histogram width in terms of percentage. | `MEASUrement:MEAS<value>:WIDTh <value>` | 935 |
| `MEASUrement:MEAS<x>:WINDOWLENgth <NR3>` | `<x>, <NR3>` | This command sets or queries the window length for the | `MEASUrement:MEAS<value>:WINDOWLENgth <value>` | 936 |
| `MEASUrement:MEAS<x>:WRAP:DEGrees <NR3>` | `<x>, <NR3>` | Sets or queries the phase wrap value for PDN measurements. | `MEASUrement:MEAS<value>:WRAP:DEGrees <value>` | 936 |
| `MEASUrement:MEAS<x>:WRAP:STATe {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the phase wrap checkbox status for PDN | `MEASUrement:MEAS<value>:WRAP:STATe ON` | 937 |
| `MEASUrement:MEASRange:MAX <NR3>` | `<NR3>` | This command sets or queries the global range maximum value. | `MEASUrement:MEASRange:MAX <value>` | 938 |
| `MEASUrement:MEASRange:MIN <NR3>` | `<NR3>` | This command sets or queries the global range minimum value. | `MEASUrement:MEASRange:MIN <value>` | 938 |
| `MEASUrement:MEASRange:STATE {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries the global range state. | `MEASUrement:MEASRange:STATE OFF` | 939 |
| `MEASUrement:MINUI <NR3>` | `<NR3>` | This command sets or queries the minimum number of unit | `MEASUrement:MINUI <value>` | 943 |
| `MEASUrement:POPUlation:LIMIT:STATE {OFF\|ON\|0\|1 }` | `{OFF\|ON\|0\|1 }` | This command sets or queries the global population limit state. | `MEASUrement:POPUlation:LIMIT:STATE OFF` | 943 |
| `MEASUrement:POPUlation:LIMIT:VALue <NR1>` | `<NR1>` | This command sets or queries the global population limit value. | `MEASUrement:POPUlation:LIMIT:VALue <value>` | 943 |
| `MEASUrement:REFLevels:ABSolute:FALLHigh <NR3>` | `<NR3>` | Sets or queries the value used as the high reference level of the | `MEASUrement:REFLevels:ABSolute:FALLHigh <value>` | 944 |
| `MEASUrement:REFLevels:ABSolute:FALLLow <NR3>` | `<NR3>` | Sets or queries the value used as the low reference level of the | `MEASUrement:REFLevels:ABSolute:FALLLow <value>` | 944 |
| `MEASUrement:REFLevels:ABSolute:FALLMid <NR3>` | `<NR3>` | Sets or queries the value used as the mid reference level of the | `MEASUrement:REFLevels:ABSolute:FALLMid <value>` | 945 |
| `MEASUrement:REFLevels:ABSolute:HYSTeresis <NR3>` | `<NR3>` | Sets or queries the value of the hysteresis of the reference level. | `MEASUrement:REFLevels:ABSolute:HYSTeresis <value>` | 945 |
| `MEASUrement:REFLevels:ABSolute:RISEHigh <NR3>` | `<NR3>` | Sets or queries the value used as the high reference level of the | `MEASUrement:REFLevels:ABSolute:RISEHigh <value>` | 945 |
| `MEASUrement:REFLevels:ABSolute:RISELow <NR3>` | `<NR3>` | Sets or queries the value used as the low reference level of the | `MEASUrement:REFLevels:ABSolute:RISELow <value>` | 946 |
| `MEASUrement:REFLevels:ABSolute:RISEMid <NR3>` | `<NR3>` | Sets or queries the value used as the mid reference level of the | `MEASUrement:REFLevels:ABSolute:RISEMid <value>` | 946 |
| `MEASUrement:REFLevels:ABSolute:TYPE {SAME\|UNIQue}` | `{SAME\|UNIQue}` | Sets or queries the reference level type. | `MEASUrement:REFLevels:ABSolute:TYPE SAME` | 947 |
| `MEASUrement:REFLevels:BASETop {AUTO\| MINMax\| MEANhistogram\| MODEhistogram\| EYEhistogram}` | `{AUTO\| MINMax\| MEANhistogram\| MODEhistogram\| EYEhistogram}` | Sets or queries the method used to calculate the TOP and BASE, | `MEASUrement:REFLevels:BASETop AUTO` | 947 |
| `MEASUrement:REFLevels:JITTERMODE {CONTinuous\|LATCh}` | `{CONTinuous\|LATCh}` | Sets or queries how often reference levels are calculated on Jitter | `MEASUrement:REFLevels:JITTERMODE CONTinuous` | 948 |
| `MEASUrement:REFLevels:METHod {PERCent\|ABSolute}` | `{PERCent\|ABSolute}` | Sets or queries the method used to calculate reference levels. | `MEASUrement:REFLevels:METHod PERCent` | 948 |
| `MEASUrement:REFLevels:MODE {LATCh\|CONTinuous}` | `{LATCh\|CONTinuous}` | This command sets or queries how often reference levels are | `MEASUrement:REFLevels:MODE LATCh` | 948 |
| `MEASUrement:REFLevels:PERCent:FALLHigh <NR3>` | `<NR3>` | Sets or queries the percentage used to calculate the high | `MEASUrement:REFLevels:PERCent:FALLHigh <value>` | 949 |
| `MEASUrement:REFLevels:PERCent:FALLLow <NR3>` | `<NR3>` | Sets or queries the percentage used to calculate the mid | `MEASUrement:REFLevels:PERCent:FALLLow <value>` | 949 |
| `MEASUrement:REFLevels:PERCent:FALLMid <NR3>` | `<NR3>` | Sets or queries the percentage used to calculate the mid | `MEASUrement:REFLevels:PERCent:FALLMid <value>` | 950 |
| `MEASUrement:REFLevels:PERCent:HYSTeresis <NR3>` | `<NR3>` | Sets or queries the percentage used to calculate the hysteresis of | `MEASUrement:REFLevels:PERCent:HYSTeresis <value>` | 950 |
| `MEASUrement:REFLevels:PERCent:RISEHigh <NR3>` | `<NR3>` | Sets or queries the percentage used to calculate the high | `MEASUrement:REFLevels:PERCent:RISEHigh <value>` | 950 |
| `MEASUrement:REFLevels:PERCent:RISELow <NR3>` | `<NR3>` | Sets or queries the percentage used to calculate the low | `MEASUrement:REFLevels:PERCent:RISELow <value>` | 951 |
| `MEASUrement:REFLevels:PERCent:RISEMid <NR3>` | `<NR3>` | Sets or queries the percentage used to calculate the mid | `MEASUrement:REFLevels:PERCent:RISEMid <value>` | 951 |
| `MEASUrement:REFLevels:PERCent:TYPE {TENNinety\|TWENtyeighty\|CUSTom}` | `{TENNinety\|TWENtyeighty\|CUSTom}` | Sets or queries the reference level percent type. | `MEASUrement:REFLevels:PERCent:TYPE TENNinety` | 952 |
| `MEASUrement:REFLevels:TYPE {GLOBal\|PERSource}` | `{GLOBal\|PERSource}` | This command sets or queries the shared reference level method | `MEASUrement:REFLevels:TYPE GLOBal` | 952 |
| `MEASUrement:REF<x>:REFLevels:BASETop {AUTO\|MINMax\|MEANhistogram\| MODEhistogram\|EYEhistogram}` | `{AUTO\|MINMax\|MEANhistogram\| MODEhistogram\|EYEhistogram}` | Sets or queries the method used to calculate the TOP and BASE, | `MEASUrement:REF<value>:REFLevels:BASETop AUTO` | 956 |
| `MEASUrement:REF<x>:REFLevels:METHod {PERCent\|ABSolute}` | `{PERCent\|ABSolute}` | Sets or queries the method used to calculate reference levels. | `MEASUrement:REF<value>:REFLevels:METHod PERCent` | 956 |
| `MEASUrement:RESUlts:HISTory:STARt <NR1>` | `<NR1>` | Sets or queries the starting acquisition number for transferring | `MEASUrement:RESUlts:HISTory:STARt <value>` | 960 |
| `MEASUrement:RESUlts:HISTory:STOP <NR1>` | `<NR1>` | Sets or queries the last acquisition number that will be transferred | `MEASUrement:RESUlts:HISTory:STOP <value>` | 961 |
| `MEASUrement:STATIstics:CYCLEMode {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | This command sets or queries whether cycle-cycle statistics are | `MEASUrement:STATIstics:CYCLEMode OFF` | 961 |
| `MEASUrement:MEAS<x>:NVMethod {AUTO\|CUSTOM}` | `{AUTO\|CUSTOM}` | Sets or queries the Nominal Volatge Method for green power | `MEASUrement:MEAS<value>:NVMethod AUTO` | 851 |
| `MEASUrement:MEAS<x>:PUNVoltage <NR3>` | `<x>, <NR3>` | Sets or queries the Nominal Volatge Method for green power | `MEASUrement:MEAS<value>:PUNVoltage <value>` | 868 |
| `MEASUrement:MEAS<x>:RTSTd {CEA\| IEEE2003\| IEEECATONE2018\| IEEECATTWO2018\| IEEECATTHREE2018\|` | `<x>` | Sets or queries the ride through standard for green power | `MEASUrement:MEAS<value>:RTSTd {CEA IEEE2003 IEEECATONE2018 IEEECATTWO2018 IEEECATTHREE2018` | 887 |

### 3.38 PEAKSTABLE (2 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `PEAKSTABle:TABle<x>:FRESolution {AUTO\|PRECISE}` | `{AUTO\|PRECISE}` | This command sets or queries the Frequency Resolution state for peak | `PEAKSTABle:TABle<value>:FRESolution AUTO` | 965 |
| `PEAKSTABle:LIST?` | `None (query)` | Lists all currently defined peak markers tables. | `PEAKSTABle:LIST?` | 965 |

### 3.39 PILOGGER (2 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `PILOGger:FILEName <QString>` | `<QString>` | Sets or queries the location where the programmatic interface command log will | `PILOGger:FILEName <value>` | 966 |
| `PILOGger:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the state of the programmatic interface command log. | `PILOGger:STATE <value>` | 966 |

### 3.40 PLOT (28 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `PLOT:PLOT<x>:RAILNUM RAIL<x>` | `<x>` | Sets the DPM histogram source. | `PLOT:PLOT<value>:RAILNUM RAIL<value>` | 982 |
| `PLOT:PLOT<x>:BATHtub:BER <NR1>` | `<x>, <NR1>` | Sets or queries the bathtub BER value. | `PLOT:PLOT<value>:BATHtub:BER <value>` | 968 |
| `PLOT:PLOT<x>:BITType {ALLBits\|TRANSition\|NONTRANsition}` | `{ALLBits\|TRANSition\|NONTRANsition}` | Sets or queries the bit type to display for the specified eye diagram plot. | `PLOT:PLOT<value>:BITType ALLBits` | 969 |
| `PLOT:PLOT<x>:ECALignment {LEFT\|CENTer}` | `{LEFT\|CENTer}` | Sets or queries the Explicit Clock Alignment configuration of an Eye Diagram. | `PLOT:PLOT<value>:ECALignment LEFT` | 969 |
| `PLOT:PLOT<x>:EXTENDuis <NR1>` | `<x>, <NR1>` | Sets or queries number of UIs surrounding the eye boundary UIs that are used | `PLOT:PLOT<value>:EXTENDuis <value>` | 970 |
| `PLOT:PLOT<x>:EYERender {FAst\|COMPlete\|CDOTs}` | `{FAst\|COMPlete\|CDOTs}` | Sets or queries the eye rendering method for the specified plot. | `PLOT:PLOT<value>:EYERender FAst` | 970 |
| `PLOT:PLOT<x>:INTerpolate {ON\|OFF}` | `{ON\|OFF}` | Turns on or off the interpolation state for SOA plot. | `PLOT:PLOT<value>:INTerpolate ON` | 971 |
| `PLOT:PLOT<x>:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the specified trend label. | `PLOT:PLOT<value>:LABel:COLor <value>` | 972 |
| `PLOT:PLOT<x>:LABel:FONT:BOLD {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the bold state of the specified trend label. | `PLOT:PLOT<value>:LABel:FONT:BOLD <value>` | 972 |
| `PLOT:PLOT<x>:LABel:FONT:ITALic {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the italic state of the specified trend label. | `PLOT:PLOT<value>:LABel:FONT:ITALic <value>` | 973 |
| `PLOT:PLOT<x>:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the specified trend label. | `PLOT:PLOT<value>:LABel:FONT:SIZE <value>` | 973 |
| `PLOT:PLOT<x>:LABel:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the specified trend label. | `PLOT:PLOT<value>:LABel:FONT:TYPE <value>` | 974 |
| `PLOT:PLOT<x>:LABel:NAMe <QString>` | `<x>, <QString>` | Sets or queries the specified trend's label. | `PLOT:PLOT<value>:LABel:NAMe <value>` | 974 |
| `PLOT:PLOT<x>:LABel:XPOS <NR3>` | `<x>, <NR3>` | Sets or queries the x-position of the specified trend label. | `PLOT:PLOT<value>:LABel:XPOS <value>` | 975 |
| `PLOT:PLOT<x>:LABel:YPOS <NR3>` | `<x>, <NR3>` | Sets or queries the y-position of the specified trend label. | `PLOT:PLOT<value>:LABel:YPOS <value>` | 975 |
| `PLOT:PLOT<x>:NUMBins {TWENtyfive\| FIFTY\| HUNdred\| TWOFifty\| FIVEHundred\| TWOThousand\| MAXimum}` | `{TWENtyfive\| FIFTY\| HUNdred\| TWOFifty\| FIVEHundred\| TWOThousand\| MAXimum}` | Sets or queries the current histogram/composite jitter histogram resolution. | `PLOT:PLOT<value>:NUMBins TWENtyfive` | 980 |
| `PLOT:PLOT<x>:MASKTESTTYPE {OFF\|MHITs\|MMARgin}` | `{OFF\|MHITs\|MMARgin}` | Sets or queries the eye mask test type for the specified eye diagram plot. | `PLOT:PLOT<value>:MASKTESTTYPE OFF` | 977 |
| `PLOT:PLOT<x>:MMARgin:STEPsize <NR3>` | `<x>, <NR3>` | Sets or queries the step size used in mask margin for the specified eye diagram | `PLOT:PLOT<value>:MMARgin:STEPsize <value>` | 980 |
| `PLOT:PLOT<x>:PSIJ {ORIGINAL\|EMULATED}` | `{ORIGINAL\|EMULATED}` | Sets or returns the plot data type for respective PSIJ plot. | `PLOT:PLOT<value>:PSIJ ORIGINAL` | 982 |
| `PLOT:PLOT<x>:PTYPe {RMS\|MAGNITUDE}` | `{RMS\|MAGNITUDE}` | Sets or returns the phasor type of the phasor diagram plot. | `PLOT:PLOT<value>:PTYPe RMS` | 982 |
| `PLOT:PLOT<x>:SCALEto {DATa\|ECLock}` | `{DATa\|ECLock}` | Sets or queries the Vertical Scale To configuration of an Eye Diagram. | `PLOT:PLOT<value>:SCALEto DATa` | 984 |
| `PLOT:PLOT<x>:SFILter {OFF\|ON\|1\|0}` | `{OFF\|ON\|1\|0}` | Enables or disables smoothing in Transfer Function plot. | `PLOT:PLOT<value>:SFILter OFF` | 985 |
| `PLOT:PLOT<x>:SOUrce<x> MEAS<x>` | `<x>` | Sets or queries the measurement source. | `PLOT:PLOT<value>:SOUrce<value> MEAS<value>` | 985 |
| `PLOT:PLOT<x>:SPECtrum:BASE <NR1>` | `<x>, <NR1>` | Sets or queries the spectrum base. Undefined for non-spectrum plots. | `PLOT:PLOT<value>:SPECtrum:BASE <value>` | 986 |
| `PLOT:PLOT<x>:SUBGroup:Display {ALL\| ONEPAIRVI\| ONEPAIRV\| ONEPAIRI\| PHASEONE\| PHASETWO\| PHASETHREE\|` | `<x>` | This command sets or queries the selected display of phasor plot. | `PLOT:PLOT<value>:SUBGroup:Display {ALL ONEPAIRVI ONEPAIRV ONEPAIRI PHASEONE PHASETWO PHASETHREE` | 986 |
| `PLOT:PLOT<x>:SUBGroup:TRENd {VRMS \| IRMS\| PHASE\| FREQuency\| TRPWR\| REPWR\| APPPWR\| TRPWRSUM\|` | `<x>` | This command sets or queries the measurement selection of trend plot. | `PLOT:PLOT<value>:SUBGroup:TRENd {VRMS  IRMS PHASE FREQuency TRPWR REPWR APPPWR TRPWRSUM` | 987 |
| `PLOT:PLOT<x>:SUPerimpose {OFF\|ON\|1\|0}` | `{OFF\|ON\|1\|0}` | Adds or removes the Explicit Clock Eye Diagram. | `PLOT:PLOT<value>:SUPerimpose OFF` | 988 |
| `PLOT:PLOT<x>:TYPe {NONE\|BATHTUB\|EYEDIAGRAM\|HARMONICS\|HISTOGRAM\|CJHIST\| \|IMDATIMETREND\|IMDAACQTREND\|` | `<x>` | Sets or queries the current plot type for the selected plot. | `PLOT:PLOT<value>:TYPe {NONEBATHTUBEYEDIAGRAMHARMONICSHISTOGRAMCJHIST IMDATIMETRENDIMDAACQTREND` | 989 |

### 3.41 POWER (71 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `POWer:POWer<x>:CLRESPONSE:AUTORbw {True\|False}` | `{True\|False}` | Enables Auto RBW computation. | `POWer:POWer<value>:CLRESPONSE:AUTORbw True` | 993 |
| `POWer:POWer<x>:CLRESPONSE:GENerator {INTernal\|EXTernal}` | `{INTernal\|EXTernal}` | Sets or queries the generator source for the specified Control Loop | `POWer:POWer<value>:CLRESPONSE:GENerator INTernal` | 995 |
| `POWer:POWer<x>:CLRESPONSE:MON {SAVG\|SSEQ}` | `{SAVG\|SSEQ}` | Sets or returns the measure on for the control loop response, PSRR or | `POWer:POWer<value>:CLRESPONSE:MON SAVG` | 997 |
| `POWer:POWer<x>:CLRESPONSE:PPD <NR3>` | `<x>, <NR3>` | Sets or queries the points per decade (PPD) value for the Control | `POWer:POWer<value>:CLRESPONSE:PPD <value>` | 998 |
| `POWer:POWer<x>:DIDT:INPUTSOurce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the input source for di/dt measurement of the specified | `POWer:POWer<value>:DIDT:INPUTSOurce CH<value>` | 1004 |
| `POWer:POWer<x>:DVDT:INPUTSOurce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the input source for dv/dt measurement of the | `POWer:POWer<value>:DVDT:INPUTSOurce CH<value>` | 1005 |
| `POWer:POWer<x>:EFFICIENCY:INPUTType {AC\|DC}` | `{AC\|DC}` | Sets or queries the input type (AC or DC) for efficiency measurement | `POWer:POWer<value>:EFFICIENCY:INPUTType AC` | 1006 |
| `POWer:POWer<x>:EFFICIENCY:ISOUrce` | `<x>` | Sets or queries the current source for efficiency measurement of the | `POWer:POWer<value>:EFFICIENCY:ISOUrce` | 1009 |
| `POWer:POWer<x>:EFFICIENCY:VSOUrce` | `<x>` | Sets or queries the voltage source for efficiency measurement of the | `POWer:POWer<value>:EFFICIENCY:VSOUrce` | 1014 |
| `POWer:POWer<x>:FREQUENCY:EDGe {RISE\|FALL}` | `{RISE\|FALL}` | Sets or queries the edge type for frequency measurement of the | `POWer:POWer<value>:FREQUENCY:EDGe RISE` | 1015 |
| `POWer:POWer<x>:GATing {NONE\|CURSOR\|SCREEN\|LOGIC}` | `{NONE\|CURSOR\|SCREEN\|LOGIC}` | Sets or queries the gating type for the specified power measurement | `POWer:POWer<value>:GATing NONE` | 1016 |
| `POWer:POWer<x>:GATing:GLOBal {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the gating settings for the specified power | `POWer:POWer<value>:GATing:GLOBal ON` | 1017 |
| `POWer:POWer<x>:HARMONICS:CLASs {CLASSA \| CLASSB \| CLASSC \| CLASSD}` | `{CLASSA \| CLASSB \| CLASSC \| CLASSD}` | Sets or queries the class type for the harmonics measurement of the | `POWer:POWer<value>:HARMONICS:CLASs CLASSA ` | 1017 |
| `POWer:POWer<x>:HARMONICS:CLFile <QString>` | `<x>, <QString>` | Sets or queries the custom limits file path for the harmonics | `POWer:POWer<value>:HARMONICS:CLFile <value>` | 1017 |
| `POWer:POWer<x>:HARMONICS:CMEThod {RATed \| MEASured}` | `{RATed \| MEASured}` | Sets or queries the fundamental current method for the harmonics | `POWer:POWer<value>:HARMONICS:CMEThod RATed ` | 1018 |
| `POWer:POWer<x>:HARMONICS:HORDer <NR1>` | `<x>, <NR1>` | Sets or queries the order value for the harmonics measurement of the | `POWer:POWer<value>:HARMONICS:HORDer <value>` | 1019 |
| `POWer:POWer<x>:HARMONICS:HSOURce {CURRent \| VOLTage}` | `{CURRent \| VOLTage}` | Sets or queries the source type for the harmonics measurement of the | `POWer:POWer<value>:HARMONICS:HSOURce CURRent ` | 1020 |
| `POWer:POWer<x>:HARMONICS:IPOWer <NR1>` | `<x>, <NR1>` | Sets or queries the input power value for the harmonics measurement | `POWer:POWer<value>:HARMONICS:IPOWer <value>` | 1020 |
| `POWer:POWer<x>:HARMONICS:ISOURce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the current source for SOA measurement of the | `POWer:POWer<value>:HARMONICS:ISOURce CH<value>` | 1020 |
| `POWer:POWer<x>:HARMONICS:ODDEVen {ALL \| ODD \| EVEN}` | `{ALL \| ODD \| EVEN}` | Sets or queries the harmonics value analysis format of the specified | `POWer:POWer<value>:HARMONICS:ODDEVen ALL ` | 1022 |
| `POWer:POWer<x>:HARMONICS:PFACtor <NR1>` | `<x>, <NR1>` | Sets or queries the value of power factor for the harmonics | `POWer:POWer<value>:HARMONICS:PFACtor <value>` | 1022 |
| `POWer:POWer<x>:HARMONICS:RCURRent <NR1>` | `<x>, <NR1>` | Sets or queries the rated current for the harmonics measurement of | `POWer:POWer<value>:HARMONICS:RCURRent <value>` | 1023 |
| `POWer:POWer<x>:HARMONICS:STANDard {NONe \|IEC \|MIL \|AM14 \|DO160 \|CUSTOM}` | `{NONe \|IEC \|MIL \|AM14 \|DO160 \|CUSTOM}` | Sets or queries the test mode for harmonics measurement of the | `POWer:POWer<value>:HARMONICS:STANDard NONe ` | 1024 |
| `POWer:POWer<x>:HARMONICS:UNITs {LOG \| LINear}` | `{LOG \| LINear}` | Sets or queries the harmonics results units of the specified power | `POWer:POWer<value>:HARMONICS:UNITs LOG ` | 1025 |
| `POWer:POWer<x>:HARMONICS:VSOURce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the voltage source for SOA measurement of the | `POWer:POWer<value>:HARMONICS:VSOURce CH<value>` | 1025 |
| `POWer:POWer<x>:IMPEDANCE:AMP<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the signal generator amplitude setting of the specified | `POWer:POWer<value>:IMPEDANCE:AMP<value>Val <value>` | 1026 |
| `POWer:POWer<x>:IMPEDANCE:AUTORbw {True\|False}` | `{True\|False}` | Enables Auto RBW computation | `POWer:POWer<value>:IMPEDANCE:AUTORbw True` | 1027 |
| `POWer:POWer<x>:IMPEDANCE:GENerator {INTernal\|EXTernal}` | `{INTernal\|EXTernal}` | Sets or queries the generator source for the Impedance power | `POWer:POWer<value>:IMPEDANCE:GENerator INTernal` | 1029 |
| `POWer:POWer<x>:IMPEDANCE:PPD <NR1>` | `<x>, <NR1>` | Sets or queries the value for points per decade for the specified | `POWer:POWer<value>:IMPEDANCE:PPD <value>` | 1031 |
| `POWer:POWer<x>:IMPEDANCE:SPRofile {AUTO\|CUSTOM}` | `{AUTO\|CUSTOM}` | Sets or queries the sweep profile for Power FRA measurements. | `POWer:POWer<value>:IMPEDANCE:SPRofile AUTO` | 1032 |
| `POWer:POWer<x>:INDUCTANCE:ISOUrce` | `<x>` | Sets or queries the current source for inductance measurement of the | `POWer:POWer<value>:INDUCTANCE:ISOUrce` | 1035 |
| `POWer:POWer<x>:INDUCTANCE:VSOURce` | `<x>` | Sets or queries the voltage source for inductance measurement of the | `POWer:POWer<value>:INDUCTANCE:VSOURce` | 1036 |
| `POWer:POWer<x>:INPUTCAP:ISOURce {CH<x>\|REF<x>\|MATH<x>}` | `{CH<x>\|REF<x>\|MATH<x>}` | Sets or queries the inrush current input source of the specified Input | `POWer:POWer<value>:INPUTCAP:ISOURce CH<value>` | 1036 |
| `POWer:POWer<x>:INPUTCAP:VSOURce {CH<x>\|REF<x>\|MATH<x>}` | `{CH<x>\|REF<x>\|MATH<x>}` | Sets or queries the input voltage source of the specified Input | `POWer:POWer<value>:INPUTCAP:VSOURce CH<value>` | 1038 |
| `POWer:POWer<x>:LABel <QString>` | `<x>, <QString>` | Sets or queries the custom name for the specified power | `POWer:POWer<value>:LABel <value>` | 1041 |
| `POWer:POWer<x>:MAGPROPERTY:LENgth <NR2>` | `<x>, <NR2>` | Sets or queries the conductor length for magnetic measurement of the | `POWer:POWer<value>:MAGPROPERTY:LENgth <value>` | 1045 |
| `POWer:POWer<x>:MAGPROPERTY:UNITs {SI\|CGS}` | `{SI\|CGS}` | Sets or queries the units for magnetic measurement of the specified | `POWer:POWer<value>:MAGPROPERTY:UNITs SI` | 1057 |
| `POWer:POWer<x>:PERIOD:EDGe {RISE \| FALL}` | `{RISE \| FALL}` | Sets or queries the edge type for period measurement of the specified | `POWer:POWer<value>:PERIOD:EDGe RISE ` | 1060 |
| `POWer:POWer<x>:PERIOD:INPUTSOurce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the input source for period measurement of the | `POWer:POWer<value>:PERIOD:INPUTSOurce CH<value>` | 1061 |
| `POWer:POWer<x>:POWERQUALITY:STYPe {AC\|DC}` | `{AC\|DC}` | Sets or queries the source type. | `POWer:POWer<value>:POWERQUALITY:STYPe AC` | 1063 |
| `POWer:POWer<x>:PSRR:AMP<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the generator amplitude value of the specified | `POWer:POWer<value>:PSRR:AMP<value>Val <value>` | 1065 |
| `POWer:POWer<x>:PSRR:ANALYSISMethod {SVAVG\|SVNORMAL\|FFT}` | `{SVAVG\|SVNORMAL\|FFT}` | Sets or queries the Analysis Method for PSRR measurements. | `POWer:POWer<value>:PSRR:ANALYSISMethod SVAVG` | 1065 |
| `POWer:POWer<x>:PSRR:AUTORbw {True\|False}` | `{True\|False}` | Enables Auto RBW computation. | `POWer:POWer<value>:PSRR:AUTORbw True` | 1066 |
| `POWer:POWer<x>:PSRR:CONSTAMPlitude <NR3>` | `<x>, <NR3>` | Sets or queries the constant amplitude voltage for the Power Supply | `POWer:POWer<value>:PSRR:CONSTAMPlitude <value>` | 1067 |
| `POWer:POWer<x>:PSRR:FREQ<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the generator frequency value of the specified | `POWer:POWer<value>:PSRR:FREQ<value>Val <value>` | 1067 |
| `POWer:POWer<x>:PSRR:GENerator {INTernal}` | `{INTernal}` | Sets or queries the generator source used to send stimulus signals to | `POWer:POWer<value>:PSRR:GENerator INTernal` | 1068 |
| `POWer:POWer<x>:PSRR:GENIPADDress <QString>` | `<x>, <QString>` | Sets or queries the instrument's IP Address associated with the | `POWer:POWer<value>:PSRR:GENIPADDress <value>` | 1069 |
| `POWer:POWer<x>:PSRR:IMPEDance {FIFTy\|HIGHZ}` | `{FIFTy\|HIGHZ}` | Sets or queries the vertical termination impedance for the Power | `POWer:POWer<value>:PSRR:IMPEDance FIFTy` | 1069 |
| `POWer:POWer<x>:PSRR:INPUTSOurce CH<x>` | `<x>` | Sets or queries the input source for the Power Supply Rejection Ratio | `POWer:POWer<value>:PSRR:INPUTSOurce CH<value>` | 1070 |
| `POWer:POWer<x>:PSRR:PPD <NR3>` | `<x>, <NR3>` | Sets or queries the points per decade (PPD) value for the Power | `POWer:POWer<value>:PSRR:PPD <value>` | 1071 |
| `POWer:POWer<x>:PSRR:SPAN<x>Val <NR3>` | `<x>, <NR3>` | Sets or queries the span value for Power FRA measurements. | `POWer:POWer<value>:PSRR:SPAN<value>Val <value>` | 1071 |
| `POWer:POWer<x>:PSRR:SPRofile {AUTO\|CUSTOM}` | `{AUTO\|CUSTOM}` | Sets or queries the sweep profile for Power FRA measurements. | `POWer:POWer<value>:PSRR:SPRofile AUTO` | 1072 |
| `POWer:POWer<x>:PSRR:STOPFREQuency <NR3>` | `<x>, <NR3>` | Sets or queries the stop frequency value for the Power Supply | `POWer:POWer<value>:PSRR:STOPFREQuency <value>` | 1073 |
| `POWer:POWer<x>:RDSON:DEVICEType {SWITCHING \| PNJUNCTION}` | `{SWITCHING \| PNJUNCTION}` | Sets or queries the device type for the power drain source on | `POWer:POWer<value>:RDSON:DEVICEType SWITCHING ` | 1074 |
| `POWer:POWer<x>:RDSON:ISOURce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the current source for RDSon measurement of the | `POWer:POWer<value>:RDSON:ISOURce CH<value>` | 1074 |
| `POWer:POWer<x>:RDSON:VSOURce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the voltage source for RDSon measurement of the | `POWer:POWer<value>:RDSON:VSOURce CH<value>` | 1075 |
| `POWer:POWer<x>:REFLevels:BASETop {AUTO \| MINMax \| MEANhistogram \| MODEhistogram \| EYEhistogram}` | `{AUTO \| MINMax \| MEANhistogram \| MODEhistogram \| EYEhistogram}` | Sets or queries the reference level base top method for the specified | `POWer:POWer<value>:REFLevels:BASETop AUTO ` | 1080 |
| `POWer:POWer<x>:REFLevels:METHod {PERCent \| ABSolute}` | `{PERCent \| ABSolute}` | Sets or queries the method to configure reference level values for the | `POWer:POWer<value>:REFLevels:METHod PERCent ` | 1080 |
| `POWer:POWer<x>:SEQuence {RUN\|RERUN}` | `{RUN\|RERUN}` | Sets or queries the run state of a single sequence power | `POWer:POWer<value>:SEQuence RUN` | 1110 |
| `POWer:POWer<x>:SOA:ISOURce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the current source for SOA measurement of the | `POWer:POWer<value>:SOA:ISOURce CH<value>` | 1111 |
| `POWer:POWer<x>:SOA:POINT<x> <NR1>` | `<x>, <NR1>` | Sets or queries the X or Y coordinate value for a specified SOA mask | `POWer:POWer<value>:SOA:POINT<value> <value>` | 1111 |
| `POWer:POWer<x>:SOA:RECAllmask` | `<x>` | Recalls or queries the recall mask file name of the specified power | `POWer:POWer<value>:SOA:RECAllmask` | 1112 |
| `POWer:POWer<x>:SOA:SAVemask` | `<x>` | Saves the mask file as per the name configured and at the configured | `POWer:POWer<value>:SOA:SAVemask` | 1113 |
| `POWer:POWer<x>:SOA:VSOURce {CH<x> \| MATH<x> \| REF<x>}` | `{CH<x> \| MATH<x> \| REF<x>}` | Sets or queries the voltage source for SOA measurement of the | `POWer:POWer<value>:SOA:VSOURce CH<value> ` | 1114 |
| `POWer:POWer<x>:TURNOFFtime:MAXTIMe <NR3>` | `<x>, <NR3>` | Sets or queries the maximum turn off time of the specified Turn Off | `POWer:POWer<value>:TURNOFFtime:MAXTIMe <value>` | 1124 |
| `POWer:POWer<x>:TURNOFFtime:TYPE {DCDC\|ACDC}` | `{DCDC\|ACDC}` | Sets or queries the type of AC/DC converter used in the specified Turn | `POWer:POWer<value>:TURNOFFtime:TYPE DCDC` | 1134 |
| `POWer:POWer<x>:TURNONtime:MAXTIMe <NR3>` | `<x>, <NR3>` | Sets or queries the maximum turn on time of the specified Turn On | `POWer:POWer<value>:TURNONtime:MAXTIMe <value>` | 1136 |
| `POWer:POWer<x>:TURNONtime:TYPE {DCDC\|ACDC}` | `{DCDC\|ACDC}` | Sets or queries the type of AC/DC converter used in the specified Turn | `POWer:POWer<value>:TURNONtime:TYPE DCDC` | 1146 |
| `POWer:POWer<x>:TYPe <Measurement Type>` | `<x>, <Measurement Type>` | Sets or queries the measurement type for the specified power | `POWer:POWer<value>:TYPe <value>` | 1147 |
| `POWer:POWer<x>:WRAP:DEGrees NR3` | `<x>` | Sets or returns the phase wrap value for FRA measurements. | `POWer:POWer<value>:WRAP:DEGrees NR3` | 1147 |
| `POWer:POWer<x>:WRAP:STATE {ON\|OFF}` | `{ON\|OFF}` | Sets or returns the phase wrap status for FRA measurements. | `POWer:POWer<value>:WRAP:STATE ON` | 1148 |

### 3.42 REF<X>_D<X> (8 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `REF<x>_D<x>:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the label of the specified digital channel. | `REF<value>_D<value>:LABel:COLor <value>` | 1157 |
| `REF<x>_D<x>:LABel:FONT:BOLD {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the bold state of the label of the specified digital bit. | `REF<value>_D<value>:LABel:FONT:BOLD ON` | 1157 |
| `REF<x>_D<x>:LABel:FONT:ITALic {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the italic state of the label of the specified digital bit. | `REF<value>_D<value>:LABel:FONT:ITALic ON` | 1158 |
| `REF<x>_D<x>:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the label of the specified digital bit. | `REF<value>_D<value>:LABel:FONT:SIZE <value>` | 1158 |
| `REF<x>_D<x>:LABel:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the label of the specified digital bit. | `REF<value>_D<value>:LABel:FONT:TYPE <value>` | 1159 |
| `REF<x>_D<x>:LABel:NAMe <QString>` | `<x>, <QString>` | Sets or queries the label of the specified digital bit. | `REF<value>_D<value>:LABel:NAMe <value>` | 1159 |
| `REF<x>_D<x>:LABel:XPOS <NR3>` | `<x>, <NR3>` | Sets or queries the x-position of the label of the specified digital bit. | `REF<value>_D<value>:LABel:XPOS <value>` | 1160 |
| `REF<x>_D<x>:LABel:YPOS <NR3>` | `<x>, <NR3>` | Sets or queries the y-position of the label of the specified digital channel. | `REF<value>_D<value>:LABel:YPOS <value>` | 1160 |

### 3.43 REF<X>_DALL (8 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `REF<x>_DALL:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the specified digital group. | `REF<value>_DALL:LABel:COLor <value>` | 1153 |
| `REF<x>_DALL:LABel:FONT:BOLD {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the bold state of the specified digital group. | `REF<value>_DALL:LABel:FONT:BOLD ON` | 1154 |
| `REF<x>_DALL:LABel:FONT:ITALic {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the italic state of the specified digital group. | `REF<value>_DALL:LABel:FONT:ITALic ON` | 1154 |
| `REF<x>_DALL:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the specified digital group. | `REF<value>_DALL:LABel:FONT:SIZE <value>` | 1155 |
| `REF<x>_DALL:LABel:FONT:TYPE <QString>` | `<x>, <QString>` | Sets or queries the font type of the specified digital group. | `REF<value>_DALL:LABel:FONT:TYPE <value>` | 1155 |
| `REF<x>_DALL:LABel:NAMe <QString>` | `<x>, <QString>` | Sets or queries the label of the specified digital group. | `REF<value>_DALL:LABel:NAMe <value>` | 1156 |
| `REF<x>_DALL:LABel:XPOS <NR3>` | `<x>, <NR3>` | Sets or queries the x-position of the label of the specified digital group. | `REF<value>_DALL:LABel:XPOS <value>` | 1156 |
| `REF<x>_DALL:LABel:YPOS <NR3>` | `<x>, <NR3>` | Sets or queries the y-position of the label of the specified digital group. | `REF<value>_DALL:LABel:YPOS <value>` | 1157 |

### 3.44 ROSC (2 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `ROSc:SOUrce {INTERnal\|EXTernal\|TRACking}` | `{INTERnal\|EXTernal\|TRACking}` | Selects or queries the selected source for the time base reference oscillator. | `ROSc:SOUrce INTERnal` | 1165 |
| `ROSc:STATE?` | `None (query)` | Returns whether the time base reference oscillator is locked. | `ROSc:STATE?` | 1166 |

### 3.45 SAVE (10 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SAVe:IMAGe:COMPosition {NORMal\|INVErted}` | `{NORMal\|INVErted}` | Sets or queries the color mode for saved images (normal or inverted). | `SAVe:IMAGe:COMPosition NORMal` | 1171 |
| `SAVe:IMAGe:VIEWTYpe {FULLScreen}` | `{FULLScreen}` | Sets or queries the view type for saved images. Currently only FULLScreen is | `SAVe:IMAGe:VIEWTYpe FULLScreen` | 1172 |
| `SAVe:NETList MEAS<x>, <QString>` | `<x>, <QString>` | Saves the SPICE netlist for the specified measurement directly to the given file | `SAVe:NETList MEAS<value>, <value>` | 1173 |
| `SAVe:NETList:FILEName <QString>` | `<QString>` | Sets or queries the file name configured for the SPICE netlist export. | `SAVe:NETList:FILEName <value>` | 1173 |
| `SAVe:REPOrt:COMMents <QString>` | `<QString>` | Sets or queries the comments to be included in saved report files. | `SAVe:REPOrt:COMMents <value>` | 1182 |
| `SAVe:SETUp:INCLUDEREFs {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries whether displayed reference waveforms are to be included in | `SAVe:SETUp:INCLUDEREFs OFF` | 1184 |
| `SAVe:WAVEform:CLIP:FORMat {INFinite \| CLIPvalue}` | `{INFinite \| CLIPvalue}` | Specifies how clipped samples are represented in CSV waveform files. | `SAVe:WAVEform:CLIP:FORMat INFinite ` | 1186 |
| `SAVe:WAVEform:GATing {NONe\|CURSors\|SCREEN\|RESAMPLE\|SELected}` | `{NONe\|CURSors\|SCREEN\|RESAMPLE\|SELected}` | Sets the method to save a specified part of the waveform data. | `SAVe:WAVEform:GATing NONe` | 1186 |
| `SAVe:WAVEform:RECAll {0 \| 1}` | `{0 \| 1}` | Enables or disables waveform Auto Recall after save. | `SAVe:WAVEform:RECAll 0 ` | 1187 |
| `SAVe:WAVEform:SOURCELIst?` | `None (query)` | Returns a list of the available waveforms that can be specified as the source for | `SAVe:WAVEform:SOURCELIst?` | 1187 |

### 3.46 SAVEON (8 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SAVEON:FILE:DEST <QString>` | `<QString>` | Sets or queries the location where files are saved. | `SAVEON:FILE:DEST <value>` | 1177 |
| `SAVEON:FILE:NAME <QString>` | `<QString>` | Sets or queries the file name to use when SAVEON:TRIGer is ON. | `SAVEON:FILE:NAME <value>` | 1177 |
| `SAVEON:IMAGe:FILEFormat {PNG\|BMP\|JPG}` | `{PNG\|BMP\|JPG}` | Sets or queries the file format to be used for saved image files. | `SAVEON:IMAGe:FILEFormat PNG` | 1178 |
| `SAVEON:IMAGe {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries whether to save a screen capture when a trigger occurs. | `SAVEON:IMAGe <value>` | 1178 |
| `SAVEON:TRIGger {<NR1>\|ON\|OFF}` | `{<NR1>\|ON\|OFF}` | Sets or queries whether to save a file when a trigger occurs. | `SAVEON:TRIGger <value>` | 1179 |
| `SAVEON:WAVEform {<NR1>\|ON\|OFF}` | `{<NR1>\|ON\|OFF}` | Sets or queries whether to save a waveform when a limit test failure, mask | `SAVEON:WAVEform <value>` | 1180 |
| `SAVEON:WAVEform:FILEFormat {INTERNal\|SPREADSheet}` | `{INTERNal\|SPREADSheet}` | Sets or queries the file format for saving waveform. | `SAVEON:WAVEform:FILEFormat INTERNal` | 1180 |
| `SAVEON:WAVEform:SOURce {CH<x>\|MATH<x>\|REF<x>\|ALL}` | `{CH<x>\|MATH<x>\|REF<x>\|ALL}` | Sets or queries the sources for saving waveforms. | `SAVEON:WAVEform:SOURce CH<value>` | 1181 |

### 3.47 SAVEONEVENT (5 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SAVEONEVent:FILEDest` | `See manual` | Sets or queries the file path. | `SAVEONEVent:FILEDest` | 1174 |
| `SAVEONEVent:FILEName <QString>` | `<QString>` | Sets or queries the file name without the extension. | `SAVEONEVent:FILEName <value>` | 1175 |
| `SAVEONEVent:IMAGe:FILEFormat {PNG\|BMP\|JPG}` | `{PNG\|BMP\|JPG}` | Sets or returns the file extension (png, jpg, bmp). | `SAVEONEVent:IMAGe:FILEFormat PNG` | 1175 |
| `SAVEONEVent:WAVEform:FILEFormat {INTERNal\|SPREADSheet\|MATlab}` | `{INTERNal\|SPREADSheet\|MATlab}` | Sets or returns the file extension (csv, wfm, mat). | `SAVEONEVent:WAVEform:FILEFormat INTERNal` | 1176 |
| `SAVEONEVent:WAVEform:SOUrce {CH<x>\|MATH<x>\|REF<x>\|ALL}` | `{CH<x>\|MATH<x>\|REF<x>\|ALL}` | Sets or returns the sources for saving waveforms when an | `SAVEONEVent:WAVEform:SOUrce CH<value>` | 1176 |

### 3.48 SEARCH (577 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SEARCH:LIST?` | `None (query)` | Lists all currently defined | `SEARCH:LIST?` | 1189 |
| `SEARCH:SEARCH<x>:TOTAL?` | `<x>` | Queries the total number of found | `SEARCH:SEARCH<value>:TOTAL?` | 1190 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:CONDition {SOW\|LABel\|DATa\|LABELANDDATA\|EOW\|ERRor}` | `{SOW\|LABel\|DATa\|LABELANDDATA\|EOW\|ERRor}` | Specifies a field or condition for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:CONDition SOW` | 1190 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:ERRTYPe {ANY\|PARity\|WORD\|GAP}` | `{ANY\|PARity\|WORD\|GAP}` | Sets or queries the error type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:ERRTYPe ANY` | 1192 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:LABel:QUALifier {EQual\|UNEQual\|LESSthan\|MOREthan\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:LABel:QUALifier {EQualUNEQualLESSthanMOREthan` | 1193 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:LABel:VALue<QString>` | `<x>, <QString>` | Sets or queries the low value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:LABel:VALue<value>` | 1194 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:LABel:HIVALue<QString>` | `<x>, <QString>` | Sets or queries the high value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:LABel:HIVALue<value>` | 1193 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:SDI:VALue <QString>` | `<x>, <QString>` | Sets or queries the when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:SDI:VALue <value>` | 1194 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:SSM:VALue <QString>` | `<x>, <QString>` | Sets or queries the when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:SSM:VALue <value>` | 1195 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:DATa:QUALifier {EQual\|UNEQual\|LESSthan\|MOREthan\|LESSEQual\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:DATa:QUALifier {EQualUNEQualLESSthanMOREthanLESSEQual` | 1191 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:DATa:VALue<QString>` | `<x>, <QString>` | Sets or queries the low value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:DATa:VALue<value>` | 1192 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ARINC429A:DATa:HIVALue<QString>` | `<x>, <QString>` | Sets or queries the high value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ARINC429A:DATa:HIVALue<value>` | 1191 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:CONDition {SOF\|DATa}` | `{SOF\|DATa}` | Sets or queries the condition | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:CONDition SOF` | 1195 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:DATa:HITDMVALue<QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:DATa:HITDMVALue<value>` | 1196 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:DATa:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:DATa:HIVALue <value>` | 1196 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:DATa:OFFSet <NR1>` | `<x>, <NR1>` | Sets or queries the data offset | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:DATa:OFFSet <value>` | 1197 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:DATa:QUALifier {EQual\|UNEQual\|LESSthan\|MOREthan\|LESSEQual\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:DATa:QUALifier {EQualUNEQualLESSthanMOREthanLESSEQual` | 1197 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:DATa:TDMVALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:DATa:TDMVALue <value>` | 1198 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:DATa:VALue <value>` | 1198 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUDio:DATa:WORD{EITher\|LEFt\|RIGht}` | `{EITher\|LEFt\|RIGht}` | Sets or queries the alignment of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUDio:DATa:WORDEITher` | 1199 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:CONDition {SSD\|SFD\|MACADDRess\|MACLENgth\|IPHeader\|` | `<x>` | Sets or queries the field or | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:CONDition {SSDSFDMACADDRessMACLENgthIPHeader` | 1199 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:CUSTom:DATa <QString>` | `<x>, <QString>` | Sets or queries the data pattern to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:CUSTom:DATa <value>` | 1200 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:DATa:HIVALue<QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:DATa:HIVALue<value>` | 1201 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:DATa:OFFSet <NR1>` | `<x>, <NR1>` | Sets or queries the data offset | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:DATa:OFFSet <value>` | 1202 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:DATa:SIZe <value>` | 1202 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:DATa:VALue<QString>` | `<x>, <QString>` | Sets or queries the binary value to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:DATa:VALue<value>` | 1203 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:ERRORTYPe {CRC\|ESDERR\|ESDJAB\|CHECKSUM\|ANY}` | `{CRC\|ESDERR\|ESDJAB\|CHECKSUM\|ANY}` | Sets the Error Type to be used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:ERRORTYPe CRC` | 1205 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:ETHer:HEADer {TCP\|ICMP\|UDP}` | `{TCP\|ICMP\|UDP}` | Sets the Header Type to be used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:ETHer:HEADer TCP` | 1204 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:ETHer:TYPe {IPV4\|IPV6}` | `{IPV4\|IPV6}` | Sets the Ether Type to be used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:ETHer:TYPe IPV4` | 1204 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:FRAMe:SIZe <NR1>` | `<x>, <NR1>` | Sets the length of the data string, | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:FRAMe:SIZe <value>` | 1205 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:PAYLoad:SIZe <NR1>` | `<x>, <NR1>` | Sets the length of the data string, | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:PAYLoad:SIZe <value>` | 1210 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:PAYLoad:VALue <NR1>` | `<x>, <NR1>` | Sets payload value to be used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:PAYLoad:VALue <value>` | 1211 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:QTAG:VALue<QString>` | `<x>, <QString>` | Sets or queries the binary Q-tag | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:QTAG:VALue<value>` | 1211 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:QUALifier{LESSthan\|MOREthan\|EQual\|UNEQual\| LESSEQual\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:QUALifier{LESSthanMOREthanEQualUNEQual LESSEQual` | 1212 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:AUTOETHERnet:SHEADer {CONTRol \| DATa \| EITHer}` | `{CONTRol \| DATa \| EITHer}` | Sets or queries the header type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:AUTOETHERnet:SHEADer CONTRol ` | 1213 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:ADS:TYPe {ADH\| DH1\| DH2\|DL1}` | `{ADH\| DH1\| DH2\|DL1}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:ADS:TYPe ADH` | 1217 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:CONDition {SOF\|FRAMEtype\| IDentifier\| DATa\| IDANDDATA\| EOF\|` | `<x>` | Sets or queries the CAN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:CONDition {SOFFRAMEtype IDentifier DATa IDANDDATA EOF` | 1218 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:CRCType {PCRC\|FCRC}` | `{PCRC\|FCRC}` | Sets or queries the CAN XL | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:CRCType PCRC` | 1218 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:DAS:TYPe{DAH\|AH1\|AH2\|AL1}` | `{DAH\|AH1\|AH2\|AL1}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:DAS:TYPeDAH` | 1219 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:DATa:DIRection{READ\|WRITE\|NOCARE}` | `{READ\|WRITE\|NOCARE}` | Sets the CAN search type. | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:DATa:DIRectionREAD` | 1219 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:DATa:OFFSet <NR1>` | `<x>, <NR1>` | Sets or queries the data offset | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:DATa:OFFSet <value>` | 1220 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:DATa:QUALifier{EQual\|LESSEQual\|MOREEQua\|UNEQual\|LESSthan\|` | `<x>` | Sets or queries the CAN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:DATa:QUALifier{EQualLESSEQualMOREEQuaUNEQualLESSthan` | 1220 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the CAN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:DATa:SIZe <value>` | 1221 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:DATa:VALue <value>` | 1221 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:DATa:XLBITType {AF\| VCID\|SDT\| SEC\| SBC\| ADS\| DAS}` | `{AF\| VCID\|SDT\| SEC\| SBC\| ADS\| DAS}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:DATa:XLBITType AF` | 1222 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:ERRType {ACKMISS\|BITSTUFFing\| FORMERRor\| xlFormError\| CRC\|` | `<x>` | Sets or queries the type of error | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:ERRType {ACKMISSBITSTUFFing FORMERRor xlFormError CRC` | 1222 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:FD:BRSBit{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the bit | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:FD:BRSBitONE` | 1223 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:FD:ESIBit{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:FD:ESIBitONE` | 1224 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:FRAMEtype{DATa\|ERRor\|OVERLoad\|REMote\|xldata}` | `{DATa\|ERRor\|OVERLoad\|REMote\|xldata}` | Sets or queries CAN bus trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:FRAMEtypeDATa` | 1224 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:IDentifier:MODe{EXTENDed\|STandard}` | `{EXTENDed\|STandard}` | Sets or queries the CAN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:IDentifier:MODeEXTENDed` | 1225 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:IDentifier:VALue <QString>` | `<x>, <QString>` | Sets or queries CAN bus trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:IDentifier:VALue <value>` | 1225 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:PIDentifier:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:PIDentifier:SIZe <value>` | 1226 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:PIDentifier:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:PIDentifier:VALue <value>` | 1226 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:XLDATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:XLDATa:SIZe <value>` | 1227 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CAN:XLDATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CAN:XLDATa:VALue <value>` | 1227 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:BLUe:VALue <QString>` | `<x>, <QString>` | Specifies the blue data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:BLUe:VALue <value>` | 1227 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:CONDition {SOT\| EOT\|DATa\| EOTPDATa\| OPTIONALPARam\| SCRambling\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:CONDition {SOT EOTDATa EOTPDATa OPTIONALPARam SCRambling` | 1228 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:DATa:SIZe <value>` | 1229 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:DATa:VALue <value>` | 1229 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:ERRor:TYPe {ANY\|ECC\|CRC}` | `{ANY\|ECC\|CRC}` | Sets or queries the error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:ERRor:TYPe ANY` | 1230 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:ESCAPEMODe:COMMand{LPDT\|ULPS\|RESETTRIGger\|ANY}` | `{LPDT\|ULPS\|RESETTRIGger\|ANY}` | Sets or queries the escape mode | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:ESCAPEMODe:COMMandLPDT` | 1230 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:GREen:VALue <QString>` | `<x>, <QString>` | Specifies the green data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:GREen:VALue <value>` | 1231 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:MODe:TYPe {HS\|LP}` | `{HS\|LP}` | Sets or queries the mode type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:MODe:TYPe HS` | 1231 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:PACKets:LIST{VSYNCSTART\| VSYNCEND\| HSYNCSTART\| HSYNCEND\| EOTP\|` | `<x>` | Sets or queries the packet list for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:PACKets:LIST{VSYNCSTART VSYNCEND HSYNCSTART HSYNCEND EOTP` | 1232 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:PACKets:TYPe{SHORt\|LONG}` | `{SHORt\|LONG}` | Sets or queries the packet type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:PACKets:TYPeSHORt` | 1234 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:PIXel:NUMBer <NR1>` | `<x>, <NR1>` | Specifies the pixel number to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:PIXel:NUMBer <value>` | 1235 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:PIXel:SEARCHOPTion{PIXELVALue\|PIXELNUMBer}` | `{PIXELVALue\|PIXELNUMBer}` | Sets or queries the search pattern | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:PIXel:SEARCHOPTionPIXELVALue` | 1235 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:RED:VALue <QString>` | `<x>, <QString>` | Specifies the red data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:RED:VALue <value>` | 1236 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:SYMBol:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:SYMBol:SIZe <value>` | 1236 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:SYMBol:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:SYMBol:VALue <value>` | 1237 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:WORD:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the word | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:WORD:SIZe <value>` | 1238 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:WORD:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:WORD:VALue <value>` | 1238 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:WORDCOUNt:VALue<QString>` | `<x>, <QString>` | Specifies the word count data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:WORDCOUNt:VALue<value>` | 1237 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:YCBCR:CB <QString>` | `<x>, <QString>` | Specifies the Cb data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:YCBCR:CB <value>` | 1239 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:YCBCR:CR <QString>` | `<x>, <QString>` | Specifies the Cr data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:YCBCR:CR <value>` | 1239 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:YCBCR:Y <QString>` | `<x>, <QString>` | Specifies the Y data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:YCBCR:Y <value>` | 1239 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:YUV:U <QString>` | `<x>, <QString>` | Specifies the U data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:YUV:U <value>` | 1240 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:YUV:V <QString>` | `<x>, <QString>` | Specifies the V data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:YUV:V <value>` | 1240 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CPHY:YUV:Y <QString>` | `<x>, <QString>` | Specifies the Y data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CPHY:YUV:Y <value>` | 1241 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:COUNter:VALue <QString>` | `<x>, <QString>` | Specifies the binary counter string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:COUNter:VALue <value>` | 1242 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:DATa:SIZe <value>` | 1243 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:DATa:VALue <value>` | 1243 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:DLC:VALue <QString>` | `<x>, <QString>` | Specifies the binary dlc string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:DLC:VALue <value>` | 1243 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:ERROR:TYPe {CRC\| PARity\|FRAMe\| IBS\| ANY}` | `{CRC\| PARity\|FRAMe\| IBS\| ANY}` | Sets or queries the Error Type in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:ERROR:TYPe CRC` | 1244 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:EXTDLC:VALue <QString>` | `<x>, <QString>` | Specifies the binary dlc string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:EXTDLC:VALue <value>` | 1244 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:FRAMe:TYPe {NORMal\|SLEep\| LONG\| POLLINGNORMal\| POLLINGLONG}` | `{NORMal\|SLEep\| LONG\| POLLINGNORMal\| POLLINGLONG}` | Sets or queries the frame type in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:FRAMe:TYPe NORMal` | 1245 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:FRAMEID:VALue <QString>` | `<x>, <QString>` | Specifies the binary frameId string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:FRAMEID:VALue <value>` | 1245 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:NETMN:SLEEPIND{ON\|OFF\|EITHer}` | `{ON\|OFF\|EITHer}` | Sets or queries the Sleep Status | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:NETMN:SLEEPINDON` | 1246 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:CXPI:NETMN:WAKEUPIND{ON\|OFF\|EITHer}` | `{ON\|OFF\|EITHer}` | Sets or queries the Wakeup | `SEARCH:SEARCH<value>:TRIGger:A:BUS:CXPI:NETMN:WAKEUPINDON` | 1246 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:BLUe:VALue <QString>` | `<x>, <QString>` | Specifies the blue data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:BLUe:VALue <value>` | 1247 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:CONDition {SOT\| EOT\|DATa\| EOTPDATa\| OPTIONALPARam\| SCRambling\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:CONDition {SOT EOTDATa EOTPDATa OPTIONALPARam SCRambling` | 1247 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:DATa:SIZe <value>` | 1248 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:DATa:VALue <value>` | 1249 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:ERRor:TYPe {ANY\|ECC\|CRC}` | `{ANY\|ECC\|CRC}` | Sets or queries the error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:ERRor:TYPe ANY` | 1249 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:ESCAPEMODe:COMMand{LPDT\|ULPS\|RESETTRIGger\|ANY}` | `{LPDT\|ULPS\|RESETTRIGger\|ANY}` | Sets or queries the escape mode | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:ESCAPEMODe:COMMandLPDT` | 1250 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:GREen:VALue <QString>` | `<x>, <QString>` | Specifies the green data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:GREen:VALue <value>` | 1250 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:MODe:TYPe {HS\|LP}` | `{HS\|LP}` | Sets or queries the mode type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:MODe:TYPe HS` | 1251 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:PACKets:TYPe{SHORt\|LONG}` | `{SHORt\|LONG}` | Sets or queries the packet type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:PACKets:TYPeSHORt` | 1254 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:PIXel:NUMBer <NR1>` | `<x>, <NR1>` | Specifies the pixel number to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:PIXel:NUMBer <value>` | 1254 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:PIXel:SEARCHOPTion{PIXELVALue\| PIXELNUMBer}` | `{PIXELVALue\| PIXELNUMBer}` | Sets or queries the search pattern | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:PIXel:SEARCHOPTionPIXELVALue` | 1255 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:RED:VALue <QString>` | `<x>, <QString>` | Specifies the red data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:RED:VALue <value>` | 1255 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:WORDCOUNt:VALue<QString>` | `<x>, <QString>` | Specifies the word count data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:WORDCOUNt:VALue<value>` | 1256 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:YCBCR:CB <QString>` | `<x>, <QString>` | Specifies the Cb data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:YCBCR:CB <value>` | 1256 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:YCBCR:CR <QString>` | `<x>, <QString>` | Specifies the Cr data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:YCBCR:CR <value>` | 1257 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:YCBCR:Y <QString>` | `<x>, <QString>` | Specifies the Y data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:YCBCR:Y <value>` | 1257 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:YUV:U <QString>` | `<x>, <QString>` | Specifies the U data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:YUV:U <value>` | 1258 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:YUV:V <QString>` | `<x>, <QString>` | Specifies the V data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:YUV:V <value>` | 1258 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:DPHY:YUV:Y <QString>` | `<x>, <QString>` | Specifies the Y data string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:DPHY:YUV:Y <value>` | 1258 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:ADDRess:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:ADDRess:VALue <value>` | 1259 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:COMMAND:OPCode{GETSTATus \|GETCONFig \|SETCONFig\| GETNP \|GETPC \|` | `<x>` | Sets or queries the command | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:COMMAND:OPCode{GETSTATus GETCONFig SETCONFig GETNP GETPC ` | 1259 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:CONDition {STARt \|CHINDependent \|PERICHANnel \|OOBCHANnel \|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:CONDition {STARt CHINDependent PERICHANnel OOBCHANnel ` | 1260 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:CYCLETYPe {MEMRD32 \|MEMRD64 \| MEMWR32 \| MEMWR64 \| MESSage \|` | `<x>` | Sets or queries the cycle type on | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:CYCLETYPe {MEMRD32 MEMRD64  MEMWR32  MEMWR64  MESSage ` | 1261 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:DATa:SIZe <value>` | 1262 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:DATa:VALue <value>` | 1263 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:ERRor:TYPe {CRC \| DEFer \|FATal \| NONFATal \| NORESPonse \|` | `<x>` | Sets or queries the error type on | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:ERRor:TYPe {CRC  DEFer FATal  NONFATal  NORESPonse ` | 1263 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:LENGth:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:LENGth:VALue <value>` | 1264 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:PHASe {COMMand \|RESPONSE \| RESPONSEHEADer \| RESPONSENOHEADer}` | `{COMMand \|RESPONSE \| RESPONSEHEADer \| RESPONSENOHEADer}` | Sets or queries the phase in ESPI | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:PHASe COMMand ` | 1264 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:RESPCYCLE:TYPe{MEMRDWR32 \| MEMRDWR64 \|MESSage \|MSGWITHDATa \|` | `<x>` | Sets or queries the response | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:RESPCYCLE:TYPe{MEMRDWR32  MEMRDWR64 MESSage MSGWITHDATa ` | 1265 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:SMBUS:SLAVe:ADDRess<QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:SMBUS:SLAVe:ADDRess<value>` | 1266 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ESPI:TAG:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ESPI:TAG:VALue <value>` | 1266 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:ADDRESSMODe{DEVice \|LOGical}` | `{DEVice \|LOGical}` | Sets or queries the Address Mode | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:ADDRESSMODeDEVice ` | 1269 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:CNTNV:VALue<QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:CNTNV:VALue<value>` | 1270 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:COMMANDTYPe {NOP \|APRD \|APWR \|APRW \|FPRD \|FPWR \|FPRW \|BRD \|` | `<x>` | Sets or queries the Command | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:COMMANDTYPe {NOP APRD APWR APRW FPRD FPWR FPRW BRD ` | 1270 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:CONDition{SOF\| PROTocol\| IPHEADer\| UDPIPHEADer\| MACADDRess\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:CONDition{SOF PROTocol IPHEADer UDPIPHEADer MACADDRess` | 1271 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:CYC:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary Cycle | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:CYC:VALue <value>` | 1272 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:DATa:SIZe <value>` | 1274 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:DATa:VALue <value>` | 1275 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:DATAGRAM{HEADer\|DATa\|WKC}` | `{HEADer\|DATa\|WKC}` | Sets or queries the Datagram | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:DATAGRAMHEADer` | 1273 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:DATAGRAMHEADer{CMD\|IDX\|ADDRess\|LEN\|CIRCulating\|IRQ}` | `{CMD\|IDX\|ADDRess\|LEN\|CIRCulating\|IRQ}` | Sets or queries the Datagram | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:DATAGRAMHEADerCMD` | 1273 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:DEVICEADDRess{POSition \|OFFSet}` | `{POSition \|OFFSet}` | Sets or queries the Device | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:DEVICEADDRessPOSition ` | 1276 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:FRAMETYPe{BASic\|UDPIP}` | `{BASic\|UDPIP}` | Sets or queries the Frame Type in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:FRAMETYPeBASic` | 1277 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:HASH:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary HASH | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:HASH:VALue <value>` | 1277 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:HEADer:LENGth <QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:HEADer:LENGth <value>` | 1278 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:IDX:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:IDX:VALue <value>` | 1279 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:INDex:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary Index to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:INDex:VALue <value>` | 1279 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:IRQ:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:IRQ:VALue <value>` | 1281 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:LEN:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary Length | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:LEN:VALue <value>` | 1281 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:MAILbox{MAILBOXHEADer\|SERVICEDATa\|ERRSERVICEDATa}` | `{MAILBOXHEADer\|SERVICEDATa\|ERRSERVICEDATa}` | Sets or queries the Mailbox fields | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:MAILboxMAILBOXHEADer` | 1282 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:MAILbox:DETail {ONE\|TWO\| THRee\| FOUR\| FIVe\| SIX\| SEVEn\|` | `<x>` | Sets or queries the Error Reply | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:MAILbox:DETail {ONETWO THRee FOUR FIVe SIX SEVEn` | 1284 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:MAILbox:HEADer{LENGth\| ADDRess\| CHANnel\| PRIority\| TYPe\|` | `<x>` | Sets or queries the Mailbox | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:MAILbox:HEADer{LENGth ADDRess CHANnel PRIority TYPe` | 1285 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:MAILBOXTYPe {ZERo\|ONE\| TWO\| THRee\| FOUR\| FIVe\| RESERved\|` | `<x>` | Sets or queries the Mailbox Type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:MAILBOXTYPe {ZERoONE TWO THRee FOUR FIVe RESERved` | 1285 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:OFFSet:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:OFFSet:VALue <value>` | 1288 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:POSition:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:POSition:VALue <value>` | 1288 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:PROTOCOLTYPe{PDU\|NETWORKVARiables\|MAILbox}` | `{PDU\|NETWORKVARiables\|MAILbox}` | Sets or queries the EtherCAT | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:PROTOCOLTYPePDU` | 1289 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:PUBID:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:PUBID:VALue <value>` | 1289 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:QUALity:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary quality | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:QUALity:VALue <value>` | 1290 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:SERVice:DATa:SIZe<NR1>` | `<x>, <NR1>` | Specifies the length of the service | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:SERVice:DATa:SIZe<value>` | 1291 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:SRC:PORT:VALue <QString>` | `<x>, <QString>` | Sets or queries the UDP Source | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:SRC:PORT:VALue <value>` | 1293 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:TCI:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary Tag | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:TCI:VALue <value>` | 1293 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERCAT:WKC:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERCAT:WKC:VALue <value>` | 1294 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:CONDition{SFD\|MACADDRess\|MACLENgth\|IPHeader\|TCPHeader\|DATa\|` | `<x>` | Specifies a field or condition | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:CONDition{SFDMACADDRessMACLENgthIPHeaderTCPHeaderDATa` | 1294 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:DATa:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:DATa:HIVALue <value>` | 1295 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:DATa:OFFSet <NR1>` | `<x>, <NR1>` | Specifies the data offset value, in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:DATa:OFFSet <value>` | 1295 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:DATa:QUALifier{LESSthan \|MOREthan \|EQual \|UNEQual \|` | `<x>` | Sets the qualifier to be used when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:DATa:QUALifier{LESSthan MOREthan EQual UNEQual ` | 1296 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the number of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:DATa:SIZe <value>` | 1297 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary value to use | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:DATa:VALue <value>` | 1297 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:MAC:LENgth:VALue<QString>` | `<x>, <QString>` | Specifies the 16-bit value to use | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:MAC:LENgth:VALue<value>` | 1302 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ETHERnet:QTAG:VALue <QString>` | `<x>, <QString>` | Specifies the 32-bit value to use | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ETHERnet:QTAG:VALue <value>` | 1302 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:ADDress:HIVALue <QString>` | `<x>, <QString>` | Sets the high binary address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:ADDress:HIVALue <value>` | 1305 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:ADDress:VALue <QString>` | `<x>, <QString>` | Sets the binary address value to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:ADDress:VALue <value>` | 1306 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:CONDition {SYNC\|HANDSHAKEPacket \| SPECIALPacket \|ERRor \|` | `<x>` | Sets or queries the search type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:CONDition {SYNCHANDSHAKEPacket  SPECIALPacket ERRor ` | 1306 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:DATa:HIVALue <QString>` | `<x>, <QString>` | Sets the high binary data value to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:DATa:HIVALue <value>` | 1308 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:DATa:OFFSet <NR1>` | `<x>, <NR1>` | Sets the byte offset to look for a | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:DATa:OFFSet <value>` | 1308 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:DATa:QUAlifier {EQual\|UNEQual\| LESSthan\| MOREthan\| LESSEQual\|` | `<x>` | Sets the qualifier to be used when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:DATa:QUAlifier {EQualUNEQual LESSthan MOREthan LESSEQual` | 1309 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets the length of the data string, | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:DATa:SIZe <value>` | 1309 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:DATa:TYPe {ANY\| DATA0\|DATA1\| DATA2\| MDATA}` | `{ANY\| DATA0\|DATA1\| DATA2\| MDATA}` | Specifies the eUSB trigger type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:DATa:TYPe ANY` | 1310 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:DATa:VALue <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:DATa:VALue <value>` | 1310 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:DATABITS:SIZe <NR1>` | `<x>, <NR1>` | Sets the number of Sync bits, in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:DATABITS:SIZe <value>` | 1307 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:ENDPoint:VALue <QString>` | `<x>, <QString>` | Sets the endpoint binary value to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:ENDPoint:VALue <value>` | 1311 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:ENDSEARch {OFF\|ON}` | `{OFF\|ON}` | Specifies eUSB Search EOP Bits | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:ENDSEARch OFF` | 1311 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:EOP:DATABITS:SIZe <NR1>` | `<x>, <NR1>` | Sets the number of EOP bits, in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:EOP:DATABITS:SIZe <value>` | 1313 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:EOP:QUAlifier {EQual \|UNEQual \|LESSthan \|MOREthan \|LESSEQual \|` | `<x>` | Sets the qualifier to be used when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:EOP:QUAlifier {EQual UNEQual LESSthan MOREthan LESSEQual ` | 1313 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:EOPBITS:MAX:SIZe <NR1>` | `<x>, <NR1>` | Sets the number of EOP bits, in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:EOPBITS:MAX:SIZe <value>` | 1312 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:EOPBITS:MIN:SIZe <NR1>` | `<x>, <NR1>` | Sets the number of EOP bits, in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:EOPBITS:MIN:SIZe <value>` | 1312 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:ERRType{BITSTUFFing \|CRC5 \|CRC16 \|PID}` | `{BITSTUFFing \|CRC5 \|CRC16 \|PID}` | Specifies the eUSB trigger type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:ERRTypeBITSTUFFing ` | 1314 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:HANDSHAKEType{ANY\|ACK\|NAK\|STALL\|NYET}` | `{ANY\|ACK\|NAK\|STALL\|NYET}` | Specifies the eUSB trigger type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:HANDSHAKETypeANY` | 1314 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:RAP:ADDress:VALue<QString>` | `<x>, <QString>` | Sets the binary Register Access | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:RAP:ADDress:VALue<value>` | 1315 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:RAP:COMMand{ALL \|WRITe \|READ \|CLEar \|SET}` | `{ALL \|WRITe \|READ \|CLEar \|SET}` | Specifies the eUSB Register | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:RAP:COMMandALL ` | 1316 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:RAP:DATa:VALue <QString>` | `<x>, <QString>` | Sets the binary Register Access | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:RAP:DATa:VALue <value>` | 1316 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:RAP:OPTion{COMMand \|ADDRess \|RAPDATa}` | `{COMMand \|ADDRess \|RAPDATa}` | Specifies the eUSB Register | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:RAP:OPTionCOMMand ` | 1317 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SOFFRAMENUMber <QString>` | `<x>, <QString>` | Sets the binary frame number to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SOFFRAMENUMber <value>` | 1317 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SPECIALType {ANY \|PREamble \| ERROr \| SPLit \| PING \| RESERVed}` | `{ANY \|PREamble \| ERROr \| SPLit \| PING \| RESERVed}` | Specifies the eUSB trigger type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SPECIALType ANY ` | 1318 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SPLit:ET:VALue {NOCARE\|CONTRol\| ISOchronous\| BULK\| INTERRUPT}` | `{NOCARE\|CONTRol\| ISOchronous\| BULK\| INTERRUPT}` | Specifies the eUSB trigger type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SPLit:ET:VALue NOCARE` | 1318 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SPLit:HUB:VALue<QString>` | `<x>, <QString>` | Sets the binary hub address value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SPLit:HUB:VALue<value>` | 1319 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SPLit:PORT:VALue<QString>` | `<x>, <QString>` | Sets the binary port address value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SPLit:PORT:VALue<value>` | 1319 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SPLit:SC:VALue {NOCARE\|SSPLIT\| CSPLIT}` | `{NOCARE\|SSPLIT\| CSPLIT}` | Specifies the eUSB trigger type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SPLit:SC:VALue NOCARE` | 1320 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SPLit:SE:VALue {NOCARE\|FULLSPEED\| LOWSPEED\| ISOSTART\| ISOMID\|` | `<x>` | Specifies the eUSB trigger type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SPLit:SE:VALue {NOCAREFULLSPEED LOWSPEED ISOSTART ISOMID` | 1320 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SYNC:QUAlifier {EQual\|UNEQual\| LESSthan\| MOREthan\| LESSEQual\|` | `<x>` | Sets the qualifier to be used when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SYNC:QUAlifier {EQualUNEQual LESSthan MOREthan LESSEQual` | 1322 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SYNCBITS:MAX:SIZe <NR1>` | `<x>, <NR1>` | Sets the number of sync bits, in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SYNCBITS:MAX:SIZe <value>` | 1321 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SYNCBITS:MIN:SIZe <NR1>` | `<x>, <NR1>` | Sets the number of sync bits, in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SYNCBITS:MIN:SIZe <value>` | 1321 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:SYNCSEARch {OFF\|ON}` | `{OFF\|ON}` | Specifies eUSB Search Sync Bits | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:SYNCSEARch OFF` | 1323 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:EUSB:TOKENType{ANY\|SOF\|OUT\|IN\|SETUP}` | `{ANY\|SOF\|OUT\|IN\|SETUP}` | Specifies the eUSB trigger type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:EUSB:TOKENTypeANY` | 1323 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:CONDition {SOF\|FRAMEType\| IDentifier\| CYCLEcount\| HEADer\|` | `<x>` | Sets or queries FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:CONDition {SOFFRAMEType IDentifier CYCLEcount HEADer` | 1324 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:CYCLEcount:VALue <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:CYCLEcount:VALue <value>` | 1325 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:DATa:VALue <value>` | 1328 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:CYCLEcount:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:CYCLEcount:HIVALue <value>` | 1324 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:DATa:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:DATa:HIVALue <value>` | 1326 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:DATa:OFFSet <NR3>` | `<x>, <NR3>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:DATa:OFFSet <value>` | 1326 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:DATa:QUALifier{EQual \|LESSEQual \|MOREEQual \|UNEQual \|` | `<x>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:DATa:QUALifier{EQual LESSEQual MOREEQual UNEQual ` | 1327 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:DATa:SIZe <value>` | 1328 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:EOFTYPE{ANY \|STATIC \|DYNAMIC}` | `{ANY \|STATIC \|DYNAMIC}` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:EOFTYPEANY ` | 1328 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:ERRTYPE{CRCHeader \|CRCTrailer \|NULLFRStatic \|NULLFRDynamic \|` | `<x>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:ERRTYPE{CRCHeader CRCTrailer NULLFRStatic NULLFRDynamic ` | 1329 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:FRAMEID:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the high value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:FRAMEID:HIVALue <value>` | 1330 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:FRAMEID:QUALifier{EQual \|UNEQual \|LESSthan \|MOREthan \|` | `<x>` | Sets the qualifier to be used when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:FRAMEID:QUALifier{EQual UNEQual LESSthan MOREthan ` | 1330 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:FRAMEID:VALue <QString>` | `<x>, <QString>` | Sets the low value when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:FRAMEID:VALue <value>` | 1331 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:FRAMEType{NORMal \|PAYload \|NULL \|SYNC \|STARTup}` | `{NORMal \|PAYload \|NULL \|SYNC \|STARTup}` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:FRAMETypeNORMal ` | 1331 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:HEADER:CRC <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:HEADER:CRC <value>` | 1332 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:HEADER:CYCLECount <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:HEADER:CYCLECount <value>` | 1332 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:HEADER:FRAMEID <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:HEADER:FRAMEID <value>` | 1333 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:HEADER:INDBits <QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:HEADER:INDBits <value>` | 1333 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:FLEXRAY:HEADER:PAYLENgth<QString>` | `<x>, <QString>` | Sets or queries the FlexRay bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:FLEXRAY:HEADER:PAYLENgth<value>` | 1334 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I2C:ADDRess:MODe{ADDR10\|ADDR7}` | `{ADDR10\|ADDR7}` | Sets or queries the address mode | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I2C:ADDRess:MODeADDR10` | 1334 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I2C:ADDRess:VALue <QString>` | `<x>, <QString>` | Sets or queries the address string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I2C:ADDRess:VALue <value>` | 1335 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I2C:CONDition {ADDRess\|ADDRANDDATA\| DATa\| ACKMISS\| REPEATstart\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I2C:CONDition {ADDRessADDRANDDATA DATa ACKMISS REPEATstart` | 1335 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I2C:DATa:DIRection{NOCARE\|READ\|WRITE}` | `{NOCARE\|READ\|WRITE}` | Sets or queries the direction of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I2C:DATa:DIRectionNOCARE` | 1336 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I2C:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I2C:DATa:SIZe <value>` | 1336 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I2C:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the data value of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I2C:DATa:VALue <value>` | 1337 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:ADDRess:MODe{ADDR10\|ADDR7}` | `{ADDR10\|ADDR7}` | Sets or queries the address mode | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:ADDRess:MODeADDR10` | 1337 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:ADDRess:VALue <QString>` | `<x>, <QString>` | Sets or queries the I3C address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:ADDRess:VALue <value>` | 1338 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:BCR:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:BCR:VALue <value>` | 1339 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:BCRType:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:BCRType:VALue <value>` | 1338 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:BPACKets{RESPonse\|BROadcast}` | `{RESPonse\|BROadcast}` | Sets or queries the I3C Broadcast | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:BPACKetsRESPonse` | 1339 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:BRGTID:VALue <QString>` | `<x>, <QString>` | Ssets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:BRGTID:VALue <value>` | 1340 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:CCODe:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:CCODe:VALue <value>` | 1340 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:CONDition{STARt\|REPEATStart\|ADDRess\|DATa\|SDRDirect\|SDRBroadcast\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:CONDition{STARtREPEATStartADDRessDATaSDRDirectSDRBroadcast` | 1341 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:DATa:DIRection{NOCARE\|READ\|WRITE}` | `{NOCARE\|READ\|WRITE}` | Sets or queries the direction of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:DATa:DIRectionNOCARE` | 1342 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:DATa:SIZe <value>` | 1342 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the data value of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:DATa:VALue <value>` | 1343 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:DCR:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:DCR:VALue <value>` | 1344 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:DCRType:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:DCRType:VALue <value>` | 1343 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:DWORd:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:DWORd:VALue <value>` | 1344 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:ERRORTYPe{NACK\|TBIT\|PARity\| BADDr\|DADDr\|PREamble\|CRC}` | `{NACK\|TBIT\|PARity\| BADDr\|DADDr\|PREamble\|CRC}` | Sets or queries the error type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:ERRORTYPeNACK` | 1345 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:EVENTBYTe:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:EVENTBYTe:VALue <value>` | 1345 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:FREQBYTe:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:FREQBYTe:VALue <value>` | 1346 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:GSLSb:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:GSLSb:VALue <value>` | 1346 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:GSMSb:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:GSMSb:VALue <value>` | 1347 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:ID:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:ID:VALue <value>` | 1347 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:INACCBYTe:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:INACCBYTe:VALue <value>` | 1348 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:MAXREAD:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:MAXREAD:VALue <value>` | 1348 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:MAXRTURN:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:MAXRTURN:VALue <value>` | 1349 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:MAXWRITe:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:MAXWRITe:VALue <value>` | 1349 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:PACKets {RESPonse\|DIRect}` | `{RESPonse\|DIRect}` | Sets or queries the I3C Direct | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:PACKets RESPonse` | 1350 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:SADDress:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:SADDress:VALue <value>` | 1350 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:SDR:BROADCASTPacket{ENSLave\| DISLave\| ENTasx\| RSTDya\| ENTRDya\|` | `<x>` | Sets or queries the SDR | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:SDR:BROADCASTPacket{ENSLave DISLave ENTasx RSTDya ENTRDya` | 1351 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:SDR:DIRECTPacket{ENSLave\| DISLave\| ENTasx\| RSTDya\| SETMwrl\|` | `<x>` | Sets or queries the SDR direct | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:SDR:DIRECTPacket{ENSLave DISLave ENTasx RSTDya SETMwrl` | 1352 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:STATEBYTe:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:STATEBYTe:VALue <value>` | 1353 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:STATic:ADDRess <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:STATic:ADDRess <value>` | 1353 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:SUPPORTBYTe:VALue<QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:SUPPORTBYTe:VALue<value>` | 1354 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:I3C:TESTMODe:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary field | `SEARCH:SEARCH<value>:TRIGger:A:BUS:I3C:TESTMODe:VALue <value>` | 1354 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:LIN:DATa:HIVALue <QString>` | `<x>, <QString>` | Specifies the high data value to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:LIN:DATa:HIVALue <value>` | 1355 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:LIN:DATa:QUALifier {EQual\|LESSEQual\|MOREEQual\|UNEQual\|LESSthan\|` | `<x>` | Sets or queries the LIN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:LIN:DATa:QUALifier {EQualLESSEQualMOREEQualUNEQualLESSthan` | 1356 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:LIN:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the LIN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:LIN:DATa:SIZe <value>` | 1356 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:LIN:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the LIN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:LIN:DATa:VALue <value>` | 1357 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:LIN:ERRTYPE{CHecksum\|PARity\|SYNC}` | `{CHecksum\|PARity\|SYNC}` | Sets or queries the LIN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:LIN:ERRTYPECHecksum` | 1357 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:LIN:IDentifier:VALue<QString>` | `<x>, <QString>` | Sets or queries the LIN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:LIN:IDentifier:VALue<value>` | 1358 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MANChester:CONDition{SYNCBITS\| HEADer\| DATa\| packetOffData\| TRAiler\|` | `<x>` | Specifies a field or condition for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MANChester:CONDition{SYNCBITS HEADer DATa packetOffData TRAiler` | 1358 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MANChester:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the number of bits per | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MANChester:DATa:SIZe <value>` | 1359 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MANChester:DATa:VALue<QString>` | `<x>, <QString>` | Specifies the binary string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MANChester:DATa:VALue<value>` | 1360 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MANChester:ERRor:TYPe{MANChester\|PARity}` | `{MANChester\|PARity}` | Sets or queries the error to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MANChester:ERRor:TYPeMANChester` | 1360 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MANChester:HEADER:VALue<QString>` | `<x>, <QString>` | Specifies the binary string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MANChester:HEADER:VALue<value>` | 1361 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MANChester:SYNC:VALue<QString>` | `<x>, <QString>` | Specifies the binary string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MANChester:SYNC:VALue<value>` | 1362 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MANChester:TRAILER:VALue <QString>` | `<x>, <QString>` | Specifies the binary string used | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MANChester:TRAILER:VALue <value>` | 1363 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:ADDress:VALue <QString>` | `<x>, <QString>` | Specifies the binary address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:ADDress:VALue <value>` | 1363 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:CONDition {STARTPACKet\|PHYSICALADDRess\| REGISTERADDRess\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:CONDition {STARTPACKetPHYSICALADDRess REGISTERADDRess` | 1364 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:DATa:VALue <value>` | 1364 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:DEVicetype:VALue<QString>` | `<x>, <QString>` | Specifies the binary device type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:DEVicetype:VALue<value>` | 1365 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:ERRType {OPCODEERRor\|DEVERRor\| ANY}` | `{OPCODEERRor\|DEVERRor\| ANY}` | Sets or queries the error type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:ERRType OPCODEERRor` | 1365 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:OPCode:VALue <QString>` | `<x>, <QString>` | Specifies the binary op-code | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:OPCode:VALue <value>` | 1366 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:PHYSicaladdress:VALue <QString>` | `<x>, <QString>` | Specifies the binary physical | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:PHYSicaladdress:VALue <value>` | 1366 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MDIO:REGisteraddress:VALue<QString>` | `<x>, <QString>` | Specifies the binary register | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MDIO:REGisteraddress:VALue<value>` | 1367 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:CONDition{SYNC\|COMMAND\|STATus\|DATA\|ERRor}` | `{SYNC\|COMMAND\|STATus\|DATA\|ERRor}` | Sets or queries the field or | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:CONDitionSYNC` | 1371 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:ERRTYPe{PARity\|SYNC\|DATA}` | `{PARity\|SYNC\|DATA}` | Sets or queries the type of error | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:ERRTYPePARity` | 1372 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:COMMAND:TRBit{RX\|TX\|X}` | `{RX\|TX\|X}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:COMMAND:TRBitRX` | 1370 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:COMMAND:PARity{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:COMMAND:PARityONE` | 1369 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:COMMAND:COUNt<QString>` | `<x>, <QString>` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:COMMAND:COUNt<value>` | 1369 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:DATa:PARity{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:DATa:PARityONE` | 1371 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the value when | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:DATa:VALue <value>` | 1372 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:PARity{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:PARityONE` | 1379 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:BIT:ME{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:BIT:MEONE` | 1377 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:BIT:INSTR{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:BIT:INSTRONE` | 1376 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:BIT:BCR{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:BIT:BCRONE` | 1375 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:BIT:BUSY{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:BIT:BUSYONE` | 1375 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:BIT:SUBSF{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Ssets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:BIT:SUBSFONE` | 1378 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:BIT:DBCA{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:BIT:DBCAONE` | 1376 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:MIL1553B:STATus:BIT:TF{ONE\|ZERo\|NOCARE}` | `{ONE\|ZERo\|NOCARE}` | Sets or queries the value of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:MIL1553B:STATus:BIT:TFONE` | 1378 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:COMMand:CODe {INVentory\| STAYQUIet\| RFU\| RDSBLOCk\| WRSBLOCk\|` | `<x>` | Sets or queries the trigger on | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:COMMand:CODe {INVentory STAYQUIet RFU RDSBLOCk WRSBLOCk` | 1379 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:CONDition {SOC\| SOS\| SYNC\| CMDCODe\| EOC\| ERRors\| SOF\| AFI\| PUPi\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:CONDition {SOC SOS SYNC CMDCODe EOC ERRors SOF AFI PUPi` | 1381 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:DATa:SIZe <value>` | 1382 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:DATa:VALue <value>` | 1383 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:ERRor:TYPe {ANY\| PARity\| CRC}` | `{ANY\| PARity\| CRC}` | Sets or queries the error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:ERRor:TYPe ANY` | 1383 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:PAYLOADBITS {EIGHTBIT\|SIXTYFOURBIT}` | `{EIGHTBIT\|SIXTYFOURBIT}` | Sets or queries the number of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:PAYLOADBITS EIGHTBIT` | 1384 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:RESPonse:CODe {SAK\| ATQA\| ATQBPROP\| ATQBCOMP\| HLTB\| ANY\| ATRRes\|` | `<x>` | Sets or queries the trigger on | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:RESPonse:CODe {SAK ATQA ATQBPROP ATQBCOMP HLTB ANY ATRRes` | 1384 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:TYPe {COMMand\| RESPonse}` | `{COMMand\| RESPonse}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:TYPe COMMand` | 1385 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NFC:UID:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NFC:UID:VALue <value>` | 1386 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NRZ:CONDition {DATa}` | `{DATa}` | Specifies a field or condition for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NRZ:CONDition DATa` | 1386 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NRZ:DATa:SIZe <NR1>` | `<x>, <NR1>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NRZ:DATa:SIZe <value>` | 1387 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:NRZ:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:NRZ:DATa:VALue <value>` | 1387 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ONEWIRe:COMMand:VALue <QString>` | `<x>, <QString>` | This command specifies the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ONEWIRe:COMMand:VALue <value>` | 1387 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ONEWIRe:CONDition {RESet\| PREsence\| COMMand\| DATa\| READROM\|` | `<x>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ONEWIRe:CONDition {RESet PREsence COMMand DATa READROM` | 1388 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ONEWIRe:DATa:SIZe <NR1>` | `<x>, <NR1>` | This command specifies the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ONEWIRe:DATa:SIZe <value>` | 1389 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:ONEWIRe:DATa:VALue <QString>` | `<x>, <QString>` | This command specifies the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:ONEWIRe:DATa:VALue <value>` | 1389 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PARallel:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the data value for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PARallel:DATa:VALue <value>` | 1394 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:CHEADer {CONTROL\|DATA\|EITHER}` | `{CONTROL\|DATA\|EITHER}` | Sets or queries the Sync header | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:CHEADer CONTROL` | 1394 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:CUSTom:DHEAder <QString>` | `<x>, <QString>` | Sets or queries the data pattern to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:CUSTom:DHEAder <value>` | 1395 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:DLLP:DCRedits:VALue <NR1>` | `<x>, <NR1>` | Sets or queries the data value to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:DLLP:DCRedits:VALue <value>` | 1395 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:CUSTom:NSYMbols <NR1>` | `<x>, <NR1>` | Sets or queries the number of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:CUSTom:NSYMbols <value>` | 1396 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:DLLP:HCRedits:VALue <NR1>` | `<x>, <NR1>` | Sets or queries the header credits | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:DLLP:HCRedits:VALue <value>` | 1396 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:DLLP:VCHANnel:VALue <NR1>` | `<x>, <NR1>` | Sets or queries the data value to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:DLLP:VCHANnel:VALue <value>` | 1397 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:ERROR:TYPe {DISPARIty \| SYMBol \| PACKet}` | `{DISPARIty \| SYMBol \| PACKet}` | Sets or queries the error type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:ERROR:TYPe DISPARIty ` | 1397 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:OSETtype {TS1 \|TS2 \|EIOS \|EIEOS \|FTS \|SDS \|SKP}` | `{TS1 \|TS2 \|EIOS \|EIEOS \|FTS \|SDS \|SKP}` | Sets or queries the ordered set | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:OSETtype TS1 ` | 1398 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:SYNC {ORDSET\|DATA\|INVALID}` | `{ORDSET\|DATA\|INVALID}` | Sets or queries the Sync header | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:SYNC ORDSET` | 1398 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:ADDRess:MODe {ADDR32\|ADDR64}` | `{ADDR32\|ADDR64}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:ADDRess:MODe ADDR32` | 1399 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:AHIGh <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:AHIGh <value>` | 1399 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:ALOW <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:ALOW <value>` | 1400 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:AOTYpe {ANY\|FADD\|SWAP\|CAS}` | `{ANY\|FADD\|SWAP\|CAS}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:AOTYpe ANY` | 1400 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:BNUMber <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:BNUMber <value>` | 1401 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:MCODe <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:MCODe <value>` | 1402 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:PREFix <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:PREFix <value>` | 1402 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:PTYPe {ANY\|LOCAL\|ENEND}` | `{ANY\|LOCAL\|ENEND}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:PTYPe ANY` | 1403 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:SNUMber <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:SNUMber <value>` | 1404 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:STAG <QString>` | `<x>, <QString>` | Sets the binary data value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:STAG <value>` | 1404 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PCIE:TLP:TYPe {ANY\| MEMORY\| IO\| CONFIG\| MESSAGE\| COMPLETION\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PCIE:TLP:TYPe {ANY MEMORY IO CONFIG MESSAGE COMPLETION` | 1405 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:BLOCKDATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary block | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:BLOCKDATa:VALue <value>` | 1405 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:CONDition{STARt\| STATus\| DATa\| BLOCkid\| ERRors\| STARTBIT\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:CONDition{STARt STATus DATa BLOCkid ERRors STARTBIT` | 1406 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:DATa:REGion:A:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:DATa:REGion:A:VALue <value>` | 1408 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:DATa:REGion:B:VALue <QString>` | `<x>, <QString>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:DATa:REGion:B:VALue <value>` | 1408 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:DATABITs {FOURBIT\|EIGHTBIT\|TWENTYBIT}` | `{FOURBIT\|EIGHTBIT\|TWENTYBIT}` | Sets or queries the binary register | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:DATABITs FOURBIT` | 1407 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:ERRORTYPe {ANY \|PARity \|CRC \|RESPONSECODe}` | `{ANY \|PARity \|CRC \|RESPONSECODe}` | Sets or queries the error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:ERRORTYPe ANY ` | 1409 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:FUNCTIONCODETYPe <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:FUNCTIONCODETYPe <value>` | 1409 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:REGISTERADDRess {TWOBIT\|SIXBIT\|EIGHTBIT}` | `{TWOBIT\|SIXBIT\|EIGHTBIT}` | Sets or queries the register | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:REGISTERADDRess TWOBIT` | 1410 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:SENSORSTATus:TYPe {READy \|BUSY \|DEFect \|SERVICEMODe \|` | `<x>` | Sets or queries the sensor status | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:SENSORSTATus:TYPe {READy BUSY DEFect SERVICEMODe ` | 1411 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:PSIFIVe:STATus:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary status | `SEARCH:SEARCH<value>:TRIGger:A:BUS:PSIFIVe:STATus:VALue <value>` | 1412 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:RS232C:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:RS232C:DATa:VALue <value>` | 1414 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:RS232C:CONDition {DATa \|EOp \|PARItyerror \|STARt}` | `{DATa \|EOp \|PARItyerror \|STARt}` | Sets or queries the condition for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:RS232C:CONDition DATa ` | 1412 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:RS232C:DATa:SIZe <NR3>` | `<x>, <NR3>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:RS232C:DATa:SIZe <value>` | 1413 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:CONDition {SYMbols\|ERRors}` | `{SYMbols\|ERRors}` | Sets or queries the type of data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:CONDition SYMbols` | 1414 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:DISParity {POSITIVe\|NEGAtive\|EITHer}` | `{POSITIVe\|NEGAtive\|EITHer}` | Sets or queries the disparity to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:DISParity POSITIVe` | 1415 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:ERRor {SYMBol\|DISParity}` | `{SYMBol\|DISParity}` | Sets or queries the error type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:ERRor SYMBol` | 1415 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:SYMbol:CSYMVALue <QString>` | `<x>, <QString>` | Sets or queries the control symbol | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:SYMbol:CSYMVALue <value>` | 1416 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:SYMbol:EBITVALue <QString>` | `<x>, <QString>` | Specifies the 8 bit value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:SYMbol:EBITVALue <value>` | 1417 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:SYMbol:TBITVALue <QString>` | `<x>, <QString>` | Specifies the 10 bit value to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:SYMbol:TBITVALue <value>` | 1419 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:SYMbol:MODe {EBIT\|TBIT\|SYMB}` | `{EBIT\|TBIT\|SYMB}` | Sets or queries the mode of data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:SYMbol:MODe EBIT` | 1417 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:SYMbol:TBITRDNeg <QString>` | `<x>, <QString>` | Specifies the 10 bit RD positive | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:SYMbol:TBITRDNeg <value>` | 1418 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:SYMbol:TBITRDPos <QString>` | `<x>, <QString>` | Specifies the 10 bit RD negative | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:SYMbol:TBITRDPos <value>` | 1418 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:S8B10B:SYMbol:TYPe {DATa\|CONTrol}` | `{DATa\|CONTrol}` | Sets or queries the type of symbol | `SEARCH:SEARCH<value>:TRIGger:A:BUS:S8B10B:SYMbol:TYPe DATa` | 1419 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:ADDRess:TYPe {BROadcast\|NOSTATion\|STATIONADDr}` | `{BROadcast\|NOSTATion\|STATIONADDr}` | Sets or queries the Address in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:ADDRess:TYPe BROadcast` | 1420 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:CONDition {STARt\| DATa\|ABORt\| ADDRess\| UNNumbered\| INFormation\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:CONDition {STARt DATaABORt ADDRess UNNumbered INFormation` | 1421 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:DATa:SIZe <NR3>` | `<x>, <NR3>` | Specifies the length of the data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:DATa:SIZe <value>` | 1421 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:DATa:VALue <QString>` | `<x>, <QString>` | Specifies the binary data string | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:DATa:VALue <value>` | 1422 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:ERROR:TYPe {FCS\|NUMERICORDer}` | `{FCS\|NUMERICORDer}` | Sets or queries the Error Type in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:ERROR:TYPe FCS` | 1422 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:FRAMe:TYPe {COMMand\|RESPonse\|BOTH}` | `{COMMand\|RESPonse\|BOTH}` | Sets or queries the Frame Type in | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:FRAMe:TYPe COMMand` | 1423 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:STADDress:VALue <QString>` | `<x>, <QString>` | Specifies the binary Station | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:STADDress:VALue <value>` | 1423 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:SUPervisory:FRAMETYPe {RR\|RNR\|REJ}` | `{RR\|RNR\|REJ}` | Sets or queries the Supervisory | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:SUPervisory:FRAMETYPe RR` | 1424 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SDLC:UNNumbered:FRAMETYPe {UP \|UI \|SNRM \|SNRME \|REQDISConnect \|UACK` | `<x>` | Sets or queries the Unnumbered | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SDLC:UNNumbered:FRAMETYPe {UP UI SNRM SNRME REQDISConnect UACK` | 1424 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:ERRType {FRAMELENgth\|CRC}` | `{FRAMELENgth\|CRC}` | Sets or queries the error type to | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:ERRType FRAMELENgth` | 1426 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:ERRType:CRC {FAST\|SLOW}` | `{FAST\|SLOW}` | Sets or queries the CRC error | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:ERRType:CRC FAST` | 1426 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:CHAN1A:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the high binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:CHAN1A:HIVALue <value>` | 1427 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:CHAN1A:QUALifier {EQual\|UNEQual\|LESSthan\|MOREthan\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:CHAN1A:QUALifier {EQualUNEQualLESSthanMOREthan` | 1428 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:CHAN1A:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary fast | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:CHAN1A:VALue <value>` | 1429 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:CHAN2B:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the high binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:CHAN2B:HIVALue <value>` | 1429 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:CHAN2B:QUALifier {EQual\|UNEQual\|LESSthan\|MOREthan\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:CHAN2B:QUALifier {EQualUNEQualLESSthanMOREthan` | 1430 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:CHAN2B:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary fast | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:CHAN2B:VALue <value>` | 1431 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:COUNTer:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the high binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:COUNTer:HIVALue <value>` | 1431 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:COUNTer:QUALifier {EQual \|UNEQual \|LESSthan \|MOREthan \|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:COUNTer:QUALifier {EQual UNEQual LESSthan MOREthan ` | 1432 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:COUNTer:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary fast | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:COUNTer:VALue <value>` | 1433 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:FAST:STATus:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary status | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:FAST:STATus:VALue <value>` | 1434 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:PAUSE:QUALifier {EQual\|UNEQual\|LESSthan\|MOREthan\|LESSEQual\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:PAUSE:QUALifier {EQualUNEQualLESSthanMOREthanLESSEQual` | 1435 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:PAUSE:TICKs:HIVALue <NR1>` | `<x>, <NR1>` | Sets or queries the maximum | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:PAUSE:TICKs:HIVALue <value>` | 1435 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:PAUSE:TICKs:VALue <NR1>` | `<x>, <NR1>` | Sets or queries the minimum | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:PAUSE:TICKs:VALue <value>` | 1436 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:SLOW:DATA:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the high binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:SLOW:DATA:HIVALue <value>` | 1437 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:SLOW:DATA:QUALifier {EQual\|UNEQual\|LESSthan\|MOREthan\|LESSEQual\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:SLOW:DATA:QUALifier {EQualUNEQualLESSthanMOREthanLESSEQual` | 1437 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:SLOW:DATA:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary slow | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:SLOW:DATA:VALue <value>` | 1438 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SENT:SLOW:IDentifier:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary Slow | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SENT:SLOW:IDentifier:VALue <value>` | 1439 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:ADDRess:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:ADDRess:VALue <value>` | 1439 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:COMMand:VALue<QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:COMMand:VALue<value>` | 1440 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:CONDition {STARt \|REPEATSTARt \|ADDRess \|HOSTADDR \|DEVICEADDR \|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:CONDition {STARt REPEATSTARt ADDRess HOSTADDR DEVICEADDR ` | 1440 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:DATa:SIZe <value>` | 1441 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:DATa:VALue <value>` | 1442 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:DEVICEADDR:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:DEVICEADDR:VALue <value>` | 1442 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:ERROr:TYPe {ANY\|ACK\|NACK\|PEC}` | `{ANY\|ACK\|NACK\|PEC}` | Sets or queries the Error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:ERROr:TYPe ANY` | 1443 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:FIELDBYTe {ONE\|TWO\|FOUR}` | `{ONE\|TWO\|FOUR}` | Sets or queries the field byte for a | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:FIELDBYTe ONE` | 1443 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SMBUS:UDIDDATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SMBUS:UDIDDATa:VALue <value>` | 1444 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SOUrce B<x>` | `<x>` | Sets or queries the bus source for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SOUrce B<value>` | 1444 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPACEWIRe:CONDition {SYNC\|DATa\|ERRors\|CONTROLCODe\|CONTROLCHAR}` | `{SYNC\|DATa\|ERRors\|CONTROLCODe\|CONTROLCHAR}` | Sets or queries the field or | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPACEWIRe:CONDition SYNC` | 1445 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPACEWIRe:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPACEWIRe:DATa:SIZe <value>` | 1446 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPACEWIRe:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPACEWIRe:DATa:VALue <value>` | 1447 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPACEWIRe:ERRORTYPe {EEP\|ESC\|PARity}` | `{EEP\|ESC\|PARity}` | Sets or queries the error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPACEWIRe:ERRORTYPe EEP` | 1448 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPACEWIRe:TIMECode:VALue <QString>` | `<x>, <QString>` | Sets or queries the binary data | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPACEWIRe:TIMECode:VALue <value>` | 1448 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPI:CONDition {DATA\|SS\|STARTofframe}` | `{DATA\|SS\|STARTofframe}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPI:CONDition DATA` | 1449 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPI:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPI:DATa:SIZe <value>` | 1449 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPI:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the data value of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPI:DATa:VALue <value>` | 1450 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPI:SOURCETYpe {MISo\|MOSi}` | `{MISo\|MOSi}` | Sets or queries trigger Source for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPI:SOURCETYpe MISo` | 1450 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPMI:CONDition {SSC \|RESet \|SLEep \| SHUTdown \|WAKeup \|MASTERREAd \|` | `<x>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPMI:CONDition {SSC RESet SLEep  SHUTdown WAKeup MASTERREAd ` | 1451 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPMI:DATa:VALue <QString>` | `<x>, <QString>` | This command specifies the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPMI:DATa:VALue <value>` | 1452 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPMI:MASTERADDRess:VALue <QString>` | `<x>, <QString>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPMI:MASTERADDRess:VALue <value>` | 1453 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPMI:NORESPonse <QString>` | `<x>, <QString>` | This command sets or queries | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPMI:NORESPonse <value>` | 1454 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPMI:REGISTERADDRess:VALue <QString>` | `<x>, <QString>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPMI:REGISTERADDRess:VALue <value>` | 1454 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SPMI:SLAVEADDRess:VALue <QString>` | `<x>, <QString>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SPMI:SLAVEADDRess:VALue <value>` | 1455 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SVID:COMMand:TYPe {GET\|SET\|OPTional}` | `{GET\|SET\|OPTional}` | Sets or queries the command type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SVID:COMMand:TYPe GET` | 1456 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SVID:CONDition {STARTCONDition\| SLAVEADDRess\| COMMand\| PAYLoad\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SVID:CONDition {STARTCONDition SLAVEADDRess COMMand PAYLoad` | 1457 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SVID:ERRor:TYPe {ANY\| NACK\| REJect\| MIXed\| PARity}` | `{ANY\| NACK\| REJect\| MIXed\| PARity}` | Sets or queries the error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SVID:ERRor:TYPe ANY` | 1458 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SVID:PAYLoad:TYPe {MASTer\|SLAVe\|EITHer}` | `{MASTer\|SLAVe\|EITHer}` | Sets or queries the payload type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SVID:PAYLoad:TYPe MASTer` | 1458 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SVID:PAYLoad:VALue <QString>` | `<x>, <QString>` | Sets or queries the payload value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SVID:PAYLoad:VALue <value>` | 1459 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:SVID:SLAVE:ADDRESS <QString>` | `<x>, <QString>` | Sets or queries the slave address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:SVID:SLAVE:ADDRESS <value>` | 1459 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:ADDress:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the address value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:ADDress:HIVALue <value>` | 1460 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:ADDress:VALue <QString>` | `<x>, <QString>` | Sets or queries the address value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:ADDress:VALue <value>` | 1460 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:CHARacter {COM\| EDB\| END\| EPF\| SDP\| SHP\| SKP\| SLC\| SUB\| Any}` | `{COM\| EDB\| END\| EPF\| SDP\| SHP\| SKP\| SLC\| SUB\| Any}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:CHARacter COM` | 1461 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:CHEADer {CONTRol\|DATa\|EITHer}` | `{CONTRol\|DATa\|EITHer}` | Sets or queries the Sync header | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:CHEADer CONTRol` | 1462 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:COMPliance {CP1\| CP3\| CP4\| CP56\| CP78\| CP9\| CP10\| CP11\| CP12\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:COMPliance {CP1 CP3 CP4 CP56 CP78 CP9 CP10 CP11 CP12` | 1462 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:CONDition {COMPATTern\| CONTROLCH\| CUSTom\| DATAPacket\| EOP\|` | `<x>` | Sets or queries the search | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:CONDition {COMPATTern CONTROLCH CUSTom DATAPacket EOP` | 1463 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:CRCTYPe {CRC5\| CRC16\| CRC32}` | `{CRC5\| CRC16\| CRC32}` | Sets or queries the USB3 CRC | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:CRCTYPe CRC5` | 1464 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:CUSTom:CHARacters <QString>` | `<x>, <QString>` | Sets or queries the pattern of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:CUSTom:CHARacters <value>` | 1465 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:CUSTom:HEXVALue <QString>` | `<x>, <QString>` | Sets or queries the pattern of Hex | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:CUSTom:HEXVALue <value>` | 1465 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:CUSTom:NUMSYMbols <NR1>` | `<x>, <NR1>` | Sets or queries the number of | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:CUSTom:NUMSYMbols <value>` | 1466 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:DATa:HIVALue <QString>` | `<x>, <QString>` | Sets or queries the data value for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:DATa:HIVALue <value>` | 1466 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:DATa:OFFSet <NR1>` | `<x>, <NR1>` | Sets or queries data offset for the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:DATa:OFFSet <value>` | 1467 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:DATa:SIZe <NR1>` | `<x>, <NR1>` | Sets or queries the length of the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:DATa:SIZe <value>` | 1468 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:DATa:TYPe {ANY\|DATA0\|DATA1\|DATA2\|MDATA}` | `{ANY\|DATA0\|DATA1\|DATA2\|MDATA}` | Sets or queries the data packet | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:DATa:TYPe ANY` | 1469 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:DATa:VALue <QString>` | `<x>, <QString>` | Sets or queries the data value for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:DATa:VALue <value>` | 1469 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:ENDPoint:VALue <QString>` | `<x>, <QString>` | Sets or queries the endpoint value | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:ENDPoint:VALue <value>` | 1470 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:ERR8B10B:TYPe {CHARacter\|DISParity}` | `{CHARacter\|DISParity}` | Sets or queries the USB3 8b10b | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:ERR8B10B:TYPe CHARacter` | 1470 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:ERRTYPE {BITSTUFFing\| CRC5\| CRC16\| CRCTYPes\| ERR8B10B\| PID}` | `{BITSTUFFing\| CRC5\| CRC16\| CRCTYPes\| ERR8B10B\| PID}` | Sets or queries the error type for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:ERRTYPE BITSTUFFing` | 1471 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:HANDSHAKEType {ACK\|ANY\|NAK\|NYET\|STALL}` | `{ACK\|ANY\|NAK\|NYET\|STALL}` | Sets or queries the handshake | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:HANDSHAKEType ACK` | 1471 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:HEADERTYPe {CONTRol\| DATa\| INVALid}` | `{CONTRol\| DATa\| INVALid}` | Sets or queries the Sync header | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:HEADERTYPe CONTRol` | 1472 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:KEYPADTYPe {KCODe\|DATa}` | `{KCODe\|DATa}` | Sets or queries whether the | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:KEYPADTYPe KCODe` | 1472 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:LANE {USB32G1\| USB32G2\| ZERo\| ONE}` | `{USB32G1\| USB32G2\| ZERo\| ONE}` | Specifies the lane to search on for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:LANE USB32G1` | 1473 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:ORDered:SET {TSEQ\| TS1\| TS2\| SDS\| SKP\| SYNC\| DPHSTART\| DPPSTART\|` | `<x>` | Sets or queries the USB trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:ORDered:SET {TSEQ TS1 TS2 SDS SKP SYNC DPHSTART DPPSTART` | 1473 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:PACKet:TYPEOFLMP {PORTCAP\| PORTCFG\| PORTRSP\| PRECTM\| SETLF\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:PACKet:TYPEOFLMP {PORTCAP PORTCFG PORTRSP PRECTM SETLF` | 1475 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:PACKet:TYPEOFTP {ACK\| DEVNOTif\| ERDY\| NRDY\| PING\| PINGRSP\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:PACKet:TYPEOFTP {ACK DEVNOTif ERDY NRDY PING PINGRSP` | 1475 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:PACKETTYPe {LMP\| TP\| DP\| ITP\| ANY}` | `{LMP\| TP\| DP\| ITP\| ANY}` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:PACKETTYPe LMP` | 1474 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:SOFFRAMENUMber <QString>` | `<x>, <QString>` | Sets or queries the frame number | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:SOFFRAMENUMber <value>` | 1476 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:SPECIALType {ANY\|ERROr\|PING\|PREamble\|RESERVed\|SPLit}` | `{ANY\|ERROr\|PING\|PREamble\|RESERVed\|SPLit}` | Sets or queries the PID value for | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:SPECIALType ANY` | 1477 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:SPLIT:ET:VALue {BULK\|CONTROL\|NOCARE\|INTERRUPT\|ISOchronous}` | `{BULK\|CONTROL\|NOCARE\|INTERRUPT\|ISOchronous}` | Sets or queries the Endpoint Type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:SPLIT:ET:VALue BULK` | 1477 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:SPLIT:HUB:VALue <QString>` | `<x>, <QString>` | Sets or queries the hub address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:SPLIT:HUB:VALue <value>` | 1478 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:SPLIT:PORT:VALue <QString>` | `<x>, <QString>` | Sets or queries the port address | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:SPLIT:PORT:VALue <value>` | 1478 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:SPLIT:SC:VALue {CSPLIT\|NOCARE\|SSPLIT}` | `{CSPLIT\|NOCARE\|SSPLIT}` | Sets or queries the Start/ | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:SPLIT:SC:VALue CSPLIT` | 1479 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:SPLIT:SE:VALue {NOCARE\| FULLSPEED\| ISOALL\| ISOEND\| ISOMID\|` | `<x>` | Sets or queries the Start/End | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:SPLIT:SE:VALue {NOCARE FULLSPEED ISOALL ISOEND ISOMID` | 1479 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:TOKENType {ANY\|IN\|OUT\|SETUP\|SOF}` | `{ANY\|IN\|OUT\|SETUP\|SOF}` | Sets or queries the token type | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:TOKENType ANY` | 1480 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:USB3G2CHARacter {COM\| EDB\| END\| EPF\| SDP\| SHP\| SKP\| SLC\| SUB\|` | `<x>` | Sets or queries the trigger | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:USB3G2CHARacter {COM EDB END EPF SDP SHP SKP SLC SUB` | 1481 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:BURSTDETectmethod {DQDQS\|ChipSelect\|LogicState}` | `{DQDQS\|ChipSelect\|LogicState}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:BURSTDETectmethod DQDQS` | 1481 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:BURSTLatency <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:BURSTLatency <value>` | 1482 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:BURSTLENGTH <NR1>` | `<x>, <NR1>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:BURSTLENGTH <value>` | 1483 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:CSActive {LOW\|HIGH}` | `{LOW\|HIGH}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:CSActive LOW` | 1483 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:CSLevel <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:CSLevel <value>` | 1484 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:CSMode {Auto\|Manual}` | `{Auto\|Manual}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:CSMode Auto` | 1485 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:CSSource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:CSSource CH<value>` | 1485 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:DATARate {333\|800\|1066\|1200\|1333\|1466\|1600\|1866\|2133}` | `{333\|800\|1066\|1200\|1333\|1466\|1600\|1866\|2133}` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:DATARate 333` | 1486 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:DATASource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:DATASource CH<value>` | 1487 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:HYSteresis <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:HYSteresis <value>` | 1488 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:LOGIC1SOUrce:SYMBol {H\|L\|X}` | `{H\|L\|X}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:LOGIC1SOUrce:SYMBol H` | 1488 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:LOGIC2SOUrce:SYMBol {H\|L\|X}` | `{H\|L\|X}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:LOGIC2SOUrce:SYMBol H` | 1489 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:LOGIC3SOUrce:SYMBol {H\|L\|X}` | `{H\|L\|X}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:LOGIC3SOUrce:SYMBol H` | 1490 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:LOGIC4SOUrce:SYMBol {H\|L\|X}` | `{H\|L\|X}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:LOGIC4SOUrce:SYMBol H` | 1490 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:MARgin <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:MARgin <value>` | 1491 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:MAXCAS <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:MAXCAS <value>` | 1491 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:MINCas <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:MINCas <value>` | 1492 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:POSTAMBLE:LENGth {500E-3\|500E-1.5\|500E-1}` | `{500E-3\|500E-1.5\|500E-1}` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:POSTAMBLE:LENGth 500E-3` | 1493 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:PREAMBLE:TYPE {STATIC\|DYNAMIC}` | `{STATIC\|DYNAMIC}` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:PREAMBLE:TYPE STATIC` | 1493 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:REFLevel:DATA:HIGH <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:REFLevel:DATA:HIGH <value>` | 1494 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:REFLevel:DATA:LOW <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:REFLevel:DATA:LOW <value>` | 1494 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:REFLevel:DATA:MID <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:REFLevel:DATA:MID <value>` | 1495 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:REFLevel:STROBE:HIGH <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:REFLevel:STROBE:HIGH <value>` | 1496 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:REFLevel:STROBE:LOW <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:REFLevel:STROBE:LOW <value>` | 1497 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:REFLevel:STROBE:MID <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:REFLevel:STROBE:MID <value>` | 1497 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:REFLEVELMode {AUTO\|MANUAL}` | `{AUTO\|MANUAL}` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:REFLEVELMode AUTO` | 1496 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:STANdard {DDR3\|LPDDR3}` | `{DDR3\|LPDDR3}` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:STANdard DDR3` | 1498 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:STROBESource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the DDR read | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:STROBESource CH<value>` | 1498 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREAD:TOLERance <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREAD:TOLERance <value>` | 1499 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:BURSTLatency <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:BURSTLatency <value>` | 1500 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:BURSTLENGTH <NR1>` | `<x>, <NR1>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:BURSTLENGTH <value>` | 1501 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:CSActive {LOW\|HIGH}` | `{LOW\|HIGH}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:CSActive LOW` | 1502 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:CSLevel <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:CSLevel <value>` | 1502 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:CSMode {Auto\|Manual}` | `{Auto\|Manual}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:CSMode Auto` | 1503 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:CSSource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:CSSource CH<value>` | 1504 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:DATARate {333\|800\|1066\|1200\|1333\|1466\|1600\|1866\|2133}` | `{333\|800\|1066\|1200\|1333\|1466\|1600\|1866\|2133}` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:DATARate 333` | 1505 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:DATASource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:DATASource CH<value>` | 1505 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:HYSteresis <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:HYSteresis <value>` | 1506 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:MARgin <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:MARgin <value>` | 1510 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:MAXCAS <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:MAXCAS <value>` | 1510 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:MINCas <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:MINCas <value>` | 1511 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:POSTAMBLE:LENGth {500E-3\|500E-1.5\|500E-1}` | `{500E-3\|500E-1.5\|500E-1}` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:POSTAMBLE:LENGth 500E-3` | 1511 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:PREAMBLE:TYPE {STATIC\|DYNAMIC}` | `{STATIC\|DYNAMIC}` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:PREAMBLE:TYPE STATIC` | 1512 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:REFLevel:DATA:HIGH <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:REFLevel:DATA:HIGH <value>` | 1513 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:REFLevel:DATA:LOW <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:REFLevel:DATA:LOW <value>` | 1513 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:REFLevel:DATA:MID <NR3>` | `<x>, <NR3>` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:REFLevel:DATA:MID <value>` | 1514 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:REFLEVELMode {AUTO\|MANUAL}` | `{AUTO\|MANUAL}` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:REFLEVELMode AUTO` | 1514 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:STANdard {DDR3\|LPDDR3}` | `{DDR3\|LPDDR3}` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:STANdard DDR3` | 1517 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:STROBESource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the DDR read/ | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:STROBESource CH<value>` | 1517 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRREADWRITE:TOLERance <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRREADWRITE:TOLERance <value>` | 1518 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:BURSTDETectmethod {DQDQS\|ChipSelect\|LogicState}` | `{DQDQS\|ChipSelect\|LogicState}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:BURSTDETectmethod DQDQS` | 1519 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:BURSTLatency <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:BURSTLatency <value>` | 1519 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:BURSTLENGTH <NR1>` | `<x>, <NR1>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:BURSTLENGTH <value>` | 1520 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:CSActive {LOW\|HIGH}` | `{LOW\|HIGH}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:CSActive LOW` | 1521 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:CSLevel <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:CSLevel <value>` | 1521 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:CSMode {Auto\|Manual}` | `{Auto\|Manual}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:CSMode Auto` | 1522 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:CSSource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:CSSource CH<value>` | 1523 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:DATARate {333\|800\|1066\|1200\|1333\|1466\|1600\|1866\|2133}` | `{333\|800\|1066\|1200\|1333\|1466\|1600\|1866\|2133}` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:DATARate 333` | 1523 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:DATASource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:DATASource CH<value>` | 1524 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:HYSteresis <NR3>` | `<x>, <NR3>` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:HYSteresis <value>` | 1525 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:MARgin <NR3>` | `<x>, <NR3>` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:MARgin <value>` | 1528 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:MAXCAS <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:MAXCAS <value>` | 1529 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:MINCas <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:MINCas <value>` | 1529 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:POSTAMBLE:LENGth {500E-3\|500E-1.5\|500E-1}` | `{500E-3\|500E-1.5\|500E-1}` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:POSTAMBLE:LENGth 500E-3` | 1530 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:PREAMBLE:TYPE {STATIC\|DYNAMIC}` | `{STATIC\|DYNAMIC}` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:PREAMBLE:TYPE STATIC` | 1531 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:REFLEVELMode {AUTO\|MANUAL}` | `{AUTO\|MANUAL}` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:REFLEVELMode AUTO` | 1533 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:STANdard {DDR3\|LPDDR3}` | `{DDR3\|LPDDR3}` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:STANdard DDR3` | 1535 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:STROBESource {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the DDR write | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:STROBESource CH<value>` | 1536 |
| `SEARCH:SEARCH<x>:TRIGger:A:DDRWRITE:TOLERance <NR3>` | `<x>, <NR3>` | This command sets or queries the | `SEARCH:SEARCH<value>:TRIGger:A:DDRWRITE:TOLERance <value>` | 1536 |
| `SEARCH:SEARCH<x>:TRIGger:A:EDGE:SLOpe {RISe\|FALL\|EITher}` | `{RISe\|FALL\|EITher}` | Sets or queries the slope for an | `SEARCH:SEARCH<value>:TRIGger:A:EDGE:SLOpe RISe` | 1537 |
| `SEARCH:SEARCH<x>:TRIGger:A:EDGE:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:EDGE:SOUrce CH<value>` | 1538 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:FUNCtion {AND\|NANd\|NOR\|OR}` | `{AND\|NANd\|NOR\|OR}` | Sets or queries the logic operator | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:FUNCtion AND` | 1539 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:USEClockedge {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets whether or not Logic search | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:USEClockedge OFF` | 1544 |
| `SEARCH:SEARCH<x>:TRIGger:A:RUNT:WHEn {OCCURS\|LESSthan\|MOREthan\|EQual\|NOTEQual}` | `{OCCURS\|LESSthan\|MOREthan\|EQual\|NOTEQual}` | Sets or queries the condition | `SEARCH:SEARCH<value>:TRIGger:A:RUNT:WHEn OCCURS` | 1550 |
| `SEARCH:SEARCH<x>:TRIGger:A:RUNT:WIDth <NR3>` | `<x>, <NR3>` | Sets or queries the width setting | `SEARCH:SEARCH<value>:TRIGger:A:RUNT:WIDth <value>` | 1550 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:CLOCk:EDGE {FALL\|RISe}` | `{FALL\|RISe}` | Sets or queries the clock slope | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:CLOCk:EDGE FALL` | 1551 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:CLOCk:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets or queries the clock source | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:CLOCk:SOUrce CH<value>` | 1551 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:HOLDTime <NR3>` | `<x>, <NR3>` | Sets or queries the hold time | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:HOLDTime <value>` | 1552 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:SETTime <NR3>` | `<x>, <NR3>` | Sets or queries the setup time | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:SETTime <value>` | 1556 |
| `SEARCH:SEARCH<x>:TRIGger:A:TIMEOut:TIMe <NR3>` | `<x>, <NR3>` | Sets or queries the time setting for | `SEARCH:SEARCH<value>:TRIGger:A:TIMEOut:TIMe <value>` | 1559 |
| `SEARCH:SEARCH<x>:TRIGger:A:TRANsition:DELTATime <NR3>` | `<x>, <NR3>` | Sets or queries the transition time | `SEARCH:SEARCH<value>:TRIGger:A:TRANsition:DELTATime <value>` | 1559 |
| `SEARCH:SEARCH<x>:TRIGger:A:TRANsition:WHEn {FASTERthan\|SLOWERthan\|EQual\|UNEQual}` | `{FASTERthan\|SLOWERthan\|EQual\|UNEQual}` | Sets or queries the condition | `SEARCH:SEARCH<value>:TRIGger:A:TRANsition:WHEn FASTERthan` | 1562 |
| `SEARCH:SEARCH<x>:TRIGger:A:TYPe {EDGE\| RUNT\| TRANsition\| PULSEWidth\| TIMEOut\| LOGIc\| SETHold\|` | `<x>` | Sets or queries the trigger type | `SEARCH:SEARCH<value>:TRIGger:A:TYPe {EDGE RUNT TRANsition PULSEWidth TIMEOut LOGIc SETHold` | 1562 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:WIDth <NR3>` | `<x>, <NR3>` | Sets or queries the width setting | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:WIDth <value>` | 1567 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:LIN:CONDition{DATA\|IDANDDATA\|ERRor\|IDentifier\|SLEEP\|SYNCfield\|` | `<x>` | Sets or queries the LIN bus | `SEARCH:SEARCH<value>:TRIGger:A:BUS:LIN:CONDition{DATAIDANDDATAERRorIDentifierSLEEPSYNCfield` | 1355 |
| `SEARCH:SEARCH<x>:TRIGger:A:BUS:USB:DATa:QUALifier {EQual\| UNEQual\| LESSthan\| MOREthan\|LESSEQual\|` | `<x>` | Sets or queries the qualifier to be | `SEARCH:SEARCH<value>:TRIGger:A:BUS:USB:DATa:QUALifier {EQual UNEQual LESSthan MOREthanLESSEQual` | 1356 |
| `SEARCH:SEARCH<x>:TRIGger:A:EDGE:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:EDGE:THReshold <value>` | 1538 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the logic clock | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:CLOCk:THReshold <value>` | 1538 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:DELTatime <NR3>` | `<x>, <NR3>` | Specifies the Logic search delta | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:DELTatime <value>` | 1539 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:INPUT:CLOCK:SOUrce {CH<x>\|CH<x>_D<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|REF<x>_D<x>}` | Sets or queries the channel to use | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:INPUT:CLOCK:SOUrce CH<value>` | 1540 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:LEVel:CH<x> <NR3>` | `<x>, <NR3>` | Sets or queries the voltage level | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:LEVel:CH<value> <value>` | 1540 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:LEVel:MATH<x> <NR3>` | `<x>, <NR3>` | Sets the voltage level to use for | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:LEVel:MATH<value> <value>` | 1541 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:LEVel:REF<x> <NR3>` | `<x>, <NR3>` | Sets the voltage level to use for | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:LEVel:REF<value> <value>` | 1541 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:LOGICPattern:CH<x> {H\|L\|X}` | `{H\|L\|X}` | Sets or queries the conditions | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:LOGICPattern:CH<value> H` | 1541 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:LOGICPattern:CH<x>_D<x> {H\|L\|X}` | `{H\|L\|X}` | Sets or queries the conditions | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:LOGICPattern:CH<value>_D<value> H` | 1542 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:LOGICPattern:MATH<x> {H\|L\|X}` | `{H\|L\|X}` | Sets or queries the conditions | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:LOGICPattern:MATH<value> H` | 1542 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:LOGICPattern:REF<x> {H\|L\|X}` | `{H\|L\|X}` | Sets or queries the conditions | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:LOGICPattern:REF<value> H` | 1543 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:POLarity {POSitive\|NEGative\|EITher}` | `{POSitive\|NEGative\|EITher}` | Sets or queries the polarity for the | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:POLarity POSitive` | 1543 |
| `SEARCH:SEARCH<x>:TRIGger:A:LOGIc:WHEn {TRUe\|FALSe\|MOREthan\|LESSThan\|EQual\|UNEQual}` | `{TRUe\|FALSe\|MOREthan\|LESSThan\|EQual\|UNEQual}` | Sets or queries the condition for | `SEARCH:SEARCH<value>:TRIGger:A:LOGIc:WHEn TRUe` | 1544 |
| `SEARCH:SEARCH<x>:TRIGger:A:PULSEWidth:HIGHLimit <NR3>` | `<x>, <NR3>` | Specifies the upper limit to use, in | `SEARCH:SEARCH<value>:TRIGger:A:PULSEWidth:HIGHLimit <value>` | 1545 |
| `SEARCH:SEARCH<x>:TRIGger:A:PULSEWidth:LOGICQUALification {ON\|OFF}` | `{ON\|OFF}` | Specifies whether or not to use | `SEARCH:SEARCH<value>:TRIGger:A:PULSEWidth:LOGICQUALification ON` | 1545 |
| `SEARCH:SEARCH<x>:TRIGger:A:PULSEWidth:LOWLimit <NR3>` | `<x>, <NR3>` | Specifies the lower limit to use, in | `SEARCH:SEARCH<value>:TRIGger:A:PULSEWidth:LOWLimit <value>` | 1545 |
| `SEARCH:SEARCH<x>:TRIGger:A:PULSEWidth:POLarity {POSitive\|NEGative}` | `{POSitive\|NEGative}` | Specifies the polarity for a pulse | `SEARCH:SEARCH<value>:TRIGger:A:PULSEWidth:POLarity POSitive` | 1546 |
| `SEARCH:SEARCH<x>:TRIGger:A:PULSEWidth:SOUrce {CH<x>\|CH<x>_D<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|REF<x>\|REF<x>_D<x>}` | Sets and queries the source for | `SEARCH:SEARCH<value>:TRIGger:A:PULSEWidth:SOUrce CH<value>` | 1546 |
| `SEARCH:SEARCH<x>:TRIGger:A:PULSEWidth:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:PULSEWidth:THReshold <value>` | 1547 |
| `SEARCH:SEARCH<x>:TRIGger:A:PULSEWidth:WHEn {LESSthan\|MOREthan\|EQual\|UNEQual\|WIThin\|OUTside}` | `{LESSthan\|MOREthan\|EQual\|UNEQual\|WIThin\|OUTside}` | Specifies to search for a pulse | `SEARCH:SEARCH<value>:TRIGger:A:PULSEWidth:WHEn LESSthan` | 1547 |
| `SEARCH:SEARCH<x>:TRIGger:A:RUNT:LOGICQUALification {ON\|OFF}` | `{ON\|OFF}` | Specifies whether or not to use | `SEARCH:SEARCH<value>:TRIGger:A:RUNT:LOGICQUALification ON` | 1548 |
| `SEARCH:SEARCH<x>:TRIGger:A:RUNT:POLarity{POSitive\|NEGative\|EITher}` | `{POSitive\|NEGative\|EITher}` | Specifies the polarity for the runt | `SEARCH:SEARCH<value>:TRIGger:A:RUNT:POLarityPOSitive` | 1548 |
| `SEARCH:SEARCH<x>:TRIGger:A:RUNT:SOUrce {CH<x>\|REF<x>}` | `{CH<x>\|REF<x>}` | Sets and queries the source for | `SEARCH:SEARCH<value>:TRIGger:A:RUNT:SOUrce CH<value>` | 1548 |
| `SEARCH:SEARCH<x>:TRIGger:A:RUNT:THReshold:HIGH <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:RUNT:THReshold:HIGH <value>` | 1549 |
| `SEARCH:SEARCH<x>:TRIGger:A:RUNT:THReshold:LOW <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:RUNT:THReshold:LOW <value>` | 1549 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:CLOCk:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the clock | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:CLOCk:THReshold <value>` | 1552 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:LEVel:CH<x> <NR3>` | `<x>, <NR3>` | Sets or queries the voltage level | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:LEVel:CH<value> <value>` | 1553 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:LEVel:MATH<x> <NR3>` | `<x>, <NR3>` | Sets or queries the voltage level | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:LEVel:MATH<value> <value>` | 1553 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:LEVel:REF<x> <NR3>` | `<x>, <NR3>` | Sets or queries the voltage level | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:LEVel:REF<value> <value>` | 1553 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:LOGICPattern:CH<x> {INCLude\|DONTInclude}` | `{INCLude\|DONTInclude}` | Sets or queries the conditions | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:LOGICPattern:CH<value> INCLude` | 1554 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:LOGICPattern:CH<x>_D<x> {INCLude\|DONTInclude}` | `{INCLude\|DONTInclude}` | Sets or queries the conditions | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:LOGICPattern:CH<value>_D<value> INCLude` | 1554 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:LOGICPattern:MATH<x> {INCLude\|DONTInclude}` | `{INCLude\|DONTInclude}` | Sets or queries the conditions | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:LOGICPattern:MATH<value> INCLude` | 1555 |
| `SEARCH:SEARCH<x>:TRIGger:A:SETHold:LOGICPattern:REF<x> {INCLude\|DONTInclude}` | `{INCLude\|DONTInclude}` | Sets and returns the conditions | `SEARCH:SEARCH<value>:TRIGger:A:SETHold:LOGICPattern:REF<value> INCLude` | 1555 |
| `SEARCH:SEARCH<x>:TRIGger:A:STATE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the enabled state | `SEARCH:SEARCH<value>:TRIGger:A:STATE <value>` | 1556 |
| `SEARCH:SEARCH<x>:TRIGger:A:STOPAcq {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries whether | `SEARCH:SEARCH<value>:TRIGger:A:STOPAcq <value>` | 1556 |
| `SEARCH:SEARCH<x>:TRIGger:A:TIMEOut:LOGICQUALification {ON\|OFF}` | `{ON\|OFF}` | Sets whether or not to use logic | `SEARCH:SEARCH<value>:TRIGger:A:TIMEOut:LOGICQUALification ON` | 1557 |
| `SEARCH:SEARCH<x>:TRIGger:A:TIMEOut:POLarity {STAYSHigh\|STAYSLow\|EITher}` | `{STAYSHigh\|STAYSLow\|EITher}` | Sets or queries the polarity to be | `SEARCH:SEARCH<value>:TRIGger:A:TIMEOut:POLarity STAYSHigh` | 1557 |
| `SEARCH:SEARCH<x>:TRIGger:A:TIMEOut:SOUrce {CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>\|MATH<x>\|REF<x>\|REF<x>_D<x>}` | Sets and queries the source for | `SEARCH:SEARCH<value>:TRIGger:A:TIMEOut:SOUrce CH<value>` | 1558 |
| `SEARCH:SEARCH<x>:TRIGger:A:TIMEOut:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:TIMEOut:THReshold <value>` | 1558 |
| `SEARCH:SEARCH<x>:TRIGger:A:TRANsition:LOGICQUALification {ON\|OFF}` | `{ON\|OFF}` | Specifies whether or not to use | `SEARCH:SEARCH<value>:TRIGger:A:TRANsition:LOGICQUALification ON` | 1559 |
| `SEARCH:SEARCH<x>:TRIGger:A:TRANsition:POLarity {POSitive\|NEGative\|EITher}` | `{POSitive\|NEGative\|EITher}` | Specifies the polarity for the | `SEARCH:SEARCH<value>:TRIGger:A:TRANsition:POLarity POSitive` | 1560 |
| `SEARCH:SEARCH<x>:TRIGger:A:TRANsition:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets and queries the source for | `SEARCH:SEARCH<value>:TRIGger:A:TRANsition:SOUrce CH<value>` | 1560 |
| `SEARCH:SEARCH<x>:TRIGger:A:TRANsition:THReshold:HIGH <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:TRANsition:THReshold:HIGH <value>` | 1561 |
| `SEARCH:SEARCH<x>:TRIGger:A:TRANsition:THReshold:LOW <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:TRANsition:THReshold:LOW <value>` | 1561 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:CROSSIng {UPPer\|LOWer\|EITher\|NONe}` | `{UPPer\|LOWer\|EITher\|NONe}` | Sets or queries the window trigger | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:CROSSIng UPPer` | 1563 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:LOGICQUALification {ON\|OFF}` | `{ON\|OFF}` | Specifies or queries whether or | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:LOGICQUALification ON` | 1564 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:POLarity {UPPer\|LOWer\|EITher\|NONe}` | `{UPPer\|LOWer\|EITher\|NONe}` | Sets or queries the window trigger | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:POLarity UPPer` | 1564 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets and queries the source for | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:SOUrce CH<value>` | 1565 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:THReshold:HIGH <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:THReshold:HIGH <value>` | 1565 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:THReshold:LOW <NR3>` | `<x>, <NR3>` | Sets or queries the source | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:THReshold:LOW <value>` | 1566 |
| `SEARCH:SEARCH<x>:TRIGger:A:WINdow:WHEn {ENTERSWindow\|EXITSWindow\| INSIDEGreater\|OUTSIDEGreater}` | `{ENTERSWindow\|EXITSWindow\| INSIDEGreater\|OUTSIDEGreater}` | Sets or queries the window | `SEARCH:SEARCH<value>:TRIGger:A:WINdow:WHEn ENTERSWindow` | 1566 |
| `SEARCH:SELected SEARCH1` | `See manual` | Sets or queries the selected | `SEARCH:SELected SEARCH1` | 1567 |

### 3.49 SECURITY (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SECurity:LOGger:STATe {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the state of the security log. | `SECurity:LOGger:STATe <value>` | 1568 |

### 3.50 SELECT (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SELect:CH<x> {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Turns on or off the specified waveform or returns whether the | `SELect:CH<value> ON` | 1569 |

### 3.51 SET (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SET?` | `None (query)` | Returns a listing of instrument settings. | `SET?` | 1569 |

### 3.52 SOCKETSERVER (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SOCKETServer:ENAble {0\|1\|OFF\|ON}` | `{0\|1\|OFF\|ON}` | Enables or disables the socket server which supports a telnet or other TCPIP | `SOCKETServer:ENAble 0` | 1570 |
| `SOCKETServer:PORT <NR1>` | `<NR1>` | Sets the TCPIP port for the socket server connection. | `SOCKETServer:PORT <value>` | 1570 |
| `SOCKETServer:PROTOCol {TERMinal\|NONe}` | `{TERMinal\|NONe}` | Sets or queries the protocol for the socket server. | `SOCKETServer:PROTOCol TERMinal` | 1571 |

### 3.53 SV (37 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `SV:CH<x>:RF_AVErage:NUMAVg <NR1>` | `<x>, <NR1>` | Sets or queries the number of acquisitions to be used when creating | `SV:CH<value>:RF_AVErage:NUMAVg <value>` | 1573 |
| `SV:CH<x>:RF_MAGnitude:FORMat {AMPLINear\|POWLINear\|POWLOG}` | `{AMPLINear\|POWLINear\|POWLOG}` | Sets or queries the format of the Magnitude vs. Time trace for the | `SV:CH<value>:RF_MAGnitude:FORMat AMPLINear` | 1573 |
| `SV:CH<x>:RF_PHASe:REFerence:DEGrees <NR3>` | `<x>, <NR3>` | Sets or queries the channel Phase Reference value in degrees. | `SV:CH<value>:RF_PHASe:REFerence:DEGrees <value>` | 1574 |
| `SV:CH<x>:RF_PHASe:REFerence:POSition {TRIGger\|CURSor}` | `{TRIGger\|CURSor}` | Sets or queries whether the channel Phase Reference is located at | `SV:CH<value>:RF_PHASe:REFerence:POSition TRIGger` | 1574 |
| `SV:CH<x>:RF_PHASe:REFerence:TIMe <NR3>` | `<x>, <NR3>` | Sets or queries the channel Phase Reference time in seconds. | `SV:CH<value>:RF_PHASe:REFerence:TIMe <value>` | 1575 |
| `SV:CH<x>:RF_PHASe:WRAP:DEGrees <NR3>` | `<x>, <NR3>` | Sets or queries the Phase Wrap limit for the Phase vs. Time trace for | `SV:CH<value>:RF_PHASe:WRAP:DEGrees <value>` | 1575 |
| `SV:CH<x>:RF_PHASe:WRAP:STATE {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether Phase Wrap is applied to the Phase vs. Time | `SV:CH<value>:RF_PHASe:WRAP:STATE ON` | 1576 |
| `SV:CH<x>:SELect:RF_AVErage {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries whether the Average trace is displayed for the | `SV:CH<value>:SELect:RF_AVErage ON` | 1577 |
| `SV:CH<x>:SELect:RF_FREQuency {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether the Frequency vs. Time trace for the specified | `SV:CH<value>:SELect:RF_FREQuency ON` | 1577 |
| `SV:CH<x>:SELect:RF_MAGnitude {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether the Magnitude vs. Time trace for the specified | `SV:CH<value>:SELect:RF_MAGnitude ON` | 1578 |
| `SV:CH<x>:SELect:RF_MAXHold {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries whether the Max Hold trace is displayed for the | `SV:CH<value>:SELect:RF_MAXHold ON` | 1578 |
| `SV:CH<x>:SELect:RF_MINHold {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries whether the Min Hold trace is displayed for the | `SV:CH<value>:SELect:RF_MINHold ON` | 1579 |
| `SV:CH<x>:SELect:RF_NORMal {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries whether the Normal trace is displayed for the specified | `SV:CH<value>:SELect:RF_NORMal ON` | 1579 |
| `SV:CH<x>:SELect:RF_PHASe {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether the Phase vs. Time trace for the specified | `SV:CH<value>:SELect:RF_PHASe ON` | 1580 |
| `SV:CH<x>:SELect:SPECtrogram {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether the spectrogram plot for the specified channel | `SV:CH<value>:SELect:SPECtrogram ON` | 1580 |
| `SV:CH<x>:SELTrace {NORMal\|MAXHold\|MINHold\|AVErage}` | `{NORMal\|MAXHold\|MINHold\|AVErage}` | Sets or queries the spectrum trace type to show for the specified | `SV:CH<value>:SELTrace NORMal` | 1581 |
| `SV:CH<x>:SQUELCH:STATE {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether Squelch is enabled for the RF vs Time traces | `SV:CH<value>:SQUELCH:STATE ON` | 1581 |
| `SV:CH<x>:SQUELCH:THReshold <NR3>` | `<x>, <NR3>` | Sets or queries the Squelch threshold value for the RF vs Time traces | `SV:CH<value>:SQUELCH:THReshold <value>` | 1582 |
| `SV:CH<x>:UNIts {DBM\|DBUW\|DBMV\|DBUV\|DBMA\|DBUA}` | `{DBM\|DBUW\|DBMV\|DBUV\|DBMA\|DBUA}` | Sets or queries the vertical units to be used in the Spectrum View for | `SV:CH<value>:UNIts DBM` | 1582 |
| `SV:LOCKCenter {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries whether the Center Frequency value is locked across | `SV:LOCKCenter ON` | 1583 |
| `SV:LOCKSpectrum {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries whether the Spectrum Time value is locked across all | `SV:LOCKSpectrum ON` | 1584 |
| `SV:MARKER:PEAK:EXCURsion <NR3>` | `<NR3>` | Sets or queries the minimum peak excursion value, in dB, for the | `SV:MARKER:PEAK:EXCURsion <value>` | 1584 |
| `SV:MARKER:PEAK:MAXimum <NR1>` | `<NR1>` | Sets or queries the maximum number of Spectrum View trace peaks | `SV:MARKER:PEAK:MAXimum <value>` | 1585 |
| `SV:MARKER:PEAK:STATE {ON\|1\|OFF\|0}` | `{ON\|1\|OFF\|0}` | Sets or queries the visibility of peak markers for Spectrum View traces. | `SV:MARKER:PEAK:STATE ON` | 1586 |
| `SV:MARKER:PEAK:THReshold <NR3>` | `<NR3>` | Sets or queries the threshold value of the peak markers available for | `SV:MARKER:PEAK:THReshold <value>` | 1587 |
| `SV:MARKER:REFERence:AMPLITUDE?` | `None (query)` | Sets the Center Frequency of the currently selected Spectrum View | `SV:MARKER:REFERence:AMPLITUDE?` | 1587 |
| `SV:MARKER:TYPe {DELta\|ABSolute}` | `{DELta\|ABSolute}` | Sets or queries the peak marker type (either DELTa or ABSolute). | `SV:MARKER:TYPe DELta` | 1588 |
| `SV:RBW <NR3>` | `<NR3>` | Sets or queries the resolution bandwidth (RBW) when the RBW mode | `SV:RBW <value>` | 1589 |
| `SV:RBWMode {AUTOmatic\|MANual}` | `{AUTOmatic\|MANual}` | Sets or queries the resolution bandwidth (RBW) mode, either | `SV:RBWMode AUTOmatic` | 1589 |
| `SV:RF_PHASe:REFerence:MASTer {CH<x>\|NONE}` | `{CH<x>\|NONE}` | Sets or queries the channel used as the Master Phase Reference. | `SV:RF_PHASe:REFerence:MASTer CH<value>` | 1590 |
| `SV:SPAN <NR3>` | `<NR3>` | Sets or queries the span setting for all channels in the Spectrum View. | `SV:SPAN <value>` | 1590 |
| `SV:SPANRBWRatio <NR3>` | `<NR3>` | This command specifies the ratio of the span to the resolution | `SV:SPANRBWRatio <value>` | 1590 |
| `SV:SPECtrogram:CSCale:MAX <NR3>` | `<NR3>` | Sets or queries the maximum color scale value. | `SV:SPECtrogram:CSCale:MAX <value>` | 1591 |
| `SV:SPECtrogram:CSCale:MIN <NR3>` | `<NR3>` | Sets or queries the minimum color scale value. | `SV:SPECtrogram:CSCale:MIN <value>` | 1591 |
| `SV:SPECtrogram:CURSor:A {1\|0\|ON\|OFF}` | `{1\|0\|ON\|OFF}` | Sets or queries whether the spectrum trace at cursor A position is | `SV:SPECtrogram:CURSor:A 1` | 1592 |
| `SV:SPECtrogram:CURSor:B {1\|0\|ON\|OFF}` | `{1\|0\|ON\|OFF}` | Sets or queries whether the spectrum trace at cursor B position is | `SV:SPECtrogram:CURSor:B 1` | 1593 |
| `SV:WINDOW {KAISerbessel\|RECTangular\|HAMMing\|HANNing\|BLACkmanharris\|FLATtop2}` | `{KAISerbessel\|RECTangular\|HAMMing\|HANNing\|BLACkmanharris\|FLATtop2}` | Sets or queries the window type used by the windowing function of the | `SV:WINDOW KAISerbessel` | 1593 |

### 3.54 TIME (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `TIMe <QString>` | `<QString>` | Queries the time displayed by the instrument. | `TIMe <value>` | 1594 |
| `TIMe:ZONe <QString>` | `<QString>` | Sets the time zone to the one specified. | `TIMe:ZONe <value>` | 1595 |
| `TIMe:ZONe:UTCDELTa <NR3>` | `<NR3>` | Sets or queries the time zone using the difference between the desired time | `TIMe:ZONe:UTCDELTa <value>` | 1595 |

### 3.55 TOUCHSCREEN (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `TOUCHSCReen:STATe {0\|1\|OFF\|ON}` | `{0\|1\|OFF\|ON}` | Sets or queries the enabled state of the touch screen. | `TOUCHSCReen:STATe 0` | 1596 |

### 3.56 TRIGGER (18 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `TRIGger FORCe` | `See manual` | Forces a trigger event to occur or returns current trigger | `TRIGger FORCe` | 1597 |
| `TRIGger:A:HOLDoff:BY {TIMe\|RANDom\|USER}` | `{TIMe\|RANDom\|USER}` | Sets or queries the type of holdoff for the A trigger. | `TRIGger:A:HOLDoff:BY TIMe` | 1724 |
| `TRIGger:A:HOLDoff:TIMe <NR3>` | `<NR3>` | Sets or queries the A trigger holdoff time. | `TRIGger:A:HOLDoff:TIMe <value>` | 1725 |
| `TRIGger:A:LOGICQUALification {AND\|OR\|NANd\|NOR}` | `{AND\|OR\|NANd\|NOR}` | Sets or queries the type of logic qualification to perform. | `TRIGger:A:LOGICQUALification AND` | 1725 |
| `TRIGger:A:MODe {AUTO\|NORMal}` | `{AUTO\|NORMal}` | Sets or queries the A trigger mode. | `TRIGger:A:MODe AUTO` | 1726 |
| `TRIGger:AUXLevel {<NR3>\|ECL\|TTL}` | `{<NR3>\|ECL\|TTL}` | Sets or queries the Auxiliary Input voltage level to use for an edge | `TRIGger:AUXLevel <value>` | 1726 |
| `TRIGger:B:BY {EVENTS\| TIMe}` | `{EVENTS\| TIMe}` | Sets or queries B trigger time or event qualifiers. | `TRIGger:B:BY EVENTS` | 1726 |
| `TRIGger:B:EVENTS:COUNt <NR1>` | `<NR1>` | Sets or queries the number of events that must occur before the B | `TRIGger:B:EVENTS:COUNt <value>` | 1727 |
| `TRIGger:B:RESET:EDGE:COUPling {DC\|HFRej\|LFRej\|NOISErej}` | `{DC\|HFRej\|LFRej\|NOISErej}` | Sets or queries the trigger coupling for a sequential edge trigger | `TRIGger:B:RESET:EDGE:COUPling DC` | 1728 |
| `TRIGger:B:RESET:EDGE:LEVel <NR3>` | `<NR3>` | Sets the voltage level to use for an Edge Reset trigger when | `TRIGger:B:RESET:EDGE:LEVel <value>` | 1728 |
| `TRIGger:B:RESET:EDGE:SLOpe {RISe\|FALL\|EITher}` | `{RISe\|FALL\|EITher}` | Sets or queries the trigger slope for a sequential edge trigger | `TRIGger:B:RESET:EDGE:SLOpe RISe` | 1729 |
| `TRIGger:B:RESET:EDGE:SOUrce {CH<x>\|CH<x>_D<x>}` | `{CH<x>\|CH<x>_D<x>}` | Sets or queries the trigger source for the A→B sequential edge | `TRIGger:B:RESET:EDGE:SOUrce CH<value>` | 1729 |
| `TRIGger:B:RESET:TIMEOut:TIMe <NR3>` | `<NR3>` | Sets or queries the reset timer for a sequential time out trigger | `TRIGger:B:RESET:TIMEOut:TIMe <value>` | 1729 |
| `TRIGger:B:RESET:TYPe {NONe\|TIMEOut\|EDGE\|STATE}` | `{NONe\|TIMEOut\|EDGE\|STATE}` | Sets or queries the type of A→B sequential trigger reset. | `TRIGger:B:RESET:TYPe NONe` | 1730 |
| `TRIGger:B:STATE {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Queries the current state of the triggering system. | `TRIGger:B:STATE ON` | 1730 |
| `TRIGger:B:TIMe <NR3>` | `<NR3>` | Sets or queries the B trigger delay time. | `TRIGger:B:TIMe <value>` | 1731 |
| `TRIGger:HYSTeresis:USER:STATe {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Enables or disables user-defined trigger hysteresis. | `TRIGger:HYSTeresis:USER:STATe ON` | 1731 |
| `TRIGger:HYSTeresis:USER:VALue <NR1>` | `<NR1>` | Sets or returns the height of the user-defined trigger hysteresis | `TRIGger:HYSTeresis:USER:VALue <value>` | 1732 |

### 3.57 TSTAMPTABLE (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `TSTamptable:LIST?` | `None (query)` | Returns the list of History time stamp results tables has been added. | `TSTamptable:LIST?` | 1734 |

### 3.58 USBDEVICE (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `USBDevice:CONFigure {DISabled\|USBTmc}` | `{DISabled\|USBTmc}` | Used to configure the rear USB port to be off or enabled as a USBTMC device. | `USBDevice:CONFigure DISabled` | 1735 |

### 3.59 VERBOSE (1 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `VERBose {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the verbose state. | `VERBose <value>` | 1736 |

### 3.60 VERTICAL (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `VERTical:DESKew:TO:CUSTOMPROPAgation <NR3>` | `<NR3>` | Sets or queries a target (TO) delay that can be specified by the | `VERTical:DESKew:TO:CUSTOMPROPAgation <value>` | 1737 |
| `VERTical:DESKew:FROM:SOUrce CH<x>` | `<x>` | Sets or queries the source channel for performing channel-to- | `VERTical:DESKew:FROM:SOUrce CH<value>` | 1737 |
| `VERTical:DESKew:TO:SOUrce CH<x>` | `<x>` | Sets or queries the target channel for performing channel-to- | `VERTical:DESKew:TO:SOUrce CH<value>` | 1738 |

### 3.61 VISUAL (14 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `VISual:AREA<x>:ASPEctratio {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries whether the aspect ratio of the specified Visual | `VISual:AREA<value>:ASPEctratio ON` | 1738 |
| `VISual:AREA<x>:HEIGht <NR3>` | `<x>, <NR3>` | Sets or queries the height of the specified Visual Trigger area. | `VISual:AREA<value>:HEIGht <value>` | 1739 |
| `VISual:AREA<x>:HITType {IN\|OUT\|DONTcare}` | `{IN\|OUT\|DONTcare}` | Sets or queries the area hit logic true condition for the specified | `VISual:AREA<value>:HITType IN` | 1740 |
| `VISual:AREA<x>:ROTAtion <NR3>` | `<x>, <NR3>` | Sets or queries the rotation angle of the specified Visual Trigger | `VISual:AREA<value>:ROTAtion <value>` | 1741 |
| `VISual:AREA<x>:SHAPE {TRIAngle\|RECTangle\|TRAPezoid\|HEXAgon}` | `{TRIAngle\|RECTangle\|TRAPezoid\|HEXAgon}` | Sets or queries the current shape of the area. | `VISual:AREA<value>:SHAPE TRIAngle` | 1741 |
| `VISual:AREA<x>:SOUrce CH<x>` | `<x>` | Sets or queries the signal source for the specified Visual Trigger | `VISual:AREA<value>:SOUrce CH<value>` | 1742 |
| `VISual:AREA<x>:VERTICES “<NR3>, <NR3>, <NR3>, <NR3>, <NR3>, <NR3> [,<NR3>, <NR3>, ...]"` | `<x>, <NR3>` | Sets or queries the X and Y vertex coordinate values for all | `VISual:AREA<value>:VERTICES “<value>, <value>, <value>, <value>, <value>, <value> ,<value>, <value>, ..."` | 1742 |
| `VISual:AREA<x>:WIDTH <NR3>` | `<x>, <NR3>` | Sets or queries the width of the specified Visual Trigger area. | `VISual:AREA<value>:WIDTH <value>` | 1743 |
| `VISual:AREA<x>:XPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the horizontal (X-axis) center position of the | `VISual:AREA<value>:XPOSition <value>` | 1743 |
| `VISual:AREA<x>:YPOSition <NR3>` | `<x>, <NR3>` | Sets or queries the vertical (Y-axis) center position of the specified | `VISual:AREA<value>:YPOSition <value>` | 1743 |
| `VISual:ENAble {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries the status (on or off) of the Visual Trigger mode. | `VISual:ENAble ON` | 1744 |
| `VISual:SHOWAReas {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Shows or hides all Visual Trigger areas. | `VISual:SHOWAReas ON` | 1745 |
| `VISual:SHOWCRiteria {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Sets or queries display of the area names and hit criteria for all | `VISual:SHOWCRiteria ON` | 1745 |
| `VISual:SHOWEQuation {ON\|OFF\|<NR1>}` | `{ON\|OFF\|<NR1>}` | Shows or hides the Visual Trigger area combination logic | `VISual:SHOWEQuation ON` | 1746 |

### 3.62 VXI (3 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `VXI:ENAble {ON\|OFF\|1\|0}` | `{ON\|OFF\|1\|0}` | Sets or queries the state of the VXI-11 server. | `VXI:ENAble ON` | 1746 |
| `VXI:PORT:HIGH <NR1>` | `<NR1>` | Sets or queries the higher end of the port range for the VXI-11 server. | `VXI:PORT:HIGH <value>` | 1747 |
| `VXI:PORT:LOW <NR1>` | `<NR1>` | Sets or queries the lower end of the port range for the VXI-11 server. | `VXI:PORT:LOW <value>` | 1747 |

### 3.63 Waveform channels (78 documented entries)

| CMD | Range / Parameters | Functions | Sample | Manual page |
|---|---|---|---|---:|
| `MATH:MATH<x>:AUDIO:SUPPortedfields {LCHannel\|RCHannel\|TDMChannel}` | `{LCHannel\|RCHannel\|TDMChannel}` | Sets or queries the field type for the math for the bus source for Audio | `MATH:MATH<value>:AUDIO:SUPPortedfields LCHannel` | 683 |
| `MATH:MATH<x>:AVG:MODE {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the math average mode flag. | `MATH:MATH<value>:AVG:MODE <value>` | 684 |
| `MATH:MATH<x>:AVG:WEIGht <NR1>` | `<x>, <NR1>` | Sets or queries the number of acquisitions at which the averaging | `MATH:MATH<value>:AVG:WEIGht <value>` | 685 |
| `MATH:MATH<x>:CAN:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for CAN | `MATH:MATH<value>:CAN:SUPPortedfields DATa` | 685 |
| `MATH:MATH<x>:CXPI:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for CXPI | `MATH:MATH<value>:CXPI:SUPPortedfields DATa` | 686 |
| `MATH:MATH<x>:ESPI:SUPPortedfields {DATa\|CDATa\|RDATa}` | `{DATa\|CDATa\|RDATa}` | Sets or queries the field type for the math for the bus source for ESPI | `MATH:MATH<value>:ESPI:SUPPortedfields DATa` | 687 |
| `MATH:MATH<x>:ETHERnet:SUPPortedfields {DATa\|IPData\|TDATa}` | `{DATa\|IPData\|TDATa}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:ETHERnet:SUPPortedfields DATa` | 687 |
| `MATH:MATH<x>:EUSB:SUPPortedfields {DATa\|DDATa}` | `{DATa\|DDATa}` | Sets or queries the field type for the math for the bus source for EUSB | `MATH:MATH<value>:EUSB:SUPPortedfields DATa` | 688 |
| `MATH:MATH<x>:FILTer:CFReq <NR3>` | `<x>, <NR3>` | Sets or queries the filter cutoff frequency. | `MATH:MATH<value>:FILTer:CFReq <value>` | 688 |
| `MATH:MATH<x>:FILTer:DELay <NR3>` | `<x>, <NR3>` | Sets or queries the delay for all pass filter. | `MATH:MATH<value>:FILTer:DELay <value>` | 689 |
| `MATH:MATH<x>:FILTer:HCFReq <NR3>` | `<x>, <NR3>` | Sets or queries the high cutoff frequency for bandpass or band stop | `MATH:MATH<value>:FILTer:HCFReq <value>` | 690 |
| `MATH:MATH<x>:FILTer:LCFReq <NR3>` | `<x>, <NR3>` | Sets or queries the low cutoff frequency for bandpass or band stop | `MATH:MATH<value>:FILTer:LCFReq <value>` | 691 |
| `MATH:MATH<x>:FILTer:LOAD:RESPonse {1\|0}` | `{1\|0}` | Loads the filter responses and automatically apply filter option. | `MATH:MATH<value>:FILTer:LOAD:RESPonse 1` | 691 |
| `MATH:MATH<x>:FILTer:ORDer <NR1>` | `<x>, <NR1>` | Sets or queries the filter order. | `MATH:MATH<value>:FILTer:ORDer <value>` | 692 |
| `MATH:MATH<x>:FILTer:PRIPple <NR3>` | `<x>, <NR3>` | Sets or queries the pass band ripple in the filter response. | `MATH:MATH<value>:FILTer:PRIPple <value>` | 692 |
| `MATH:MATH<x>:FILTer:RESPonse {BUTTerworth\| CHEBYONe\| CHEBYTWo\| ELLiptical\| GAUSsian\| BESSelCUSTom}` | `{BUTTerworth\| CHEBYONe\| CHEBYTWo\| ELLiptical\| GAUSsian\| BESSelCUSTom}` | Specifies or returns the filter response. | `MATH:MATH<value>:FILTer:RESPonse BUTTerworth` | 693 |
| `MATH:MATH<x>:FILTer:ROFactor <NR1>` | `<x>, <NR1>` | Sets or queries roll off factor for raised cosine or root raised cosine | `MATH:MATH<value>:FILTer:ROFactor <value>` | 693 |
| `MATH:MATH<x>:FILTer:SATTenuation <NR3>` | `<x>, <NR3>` | Sets or queries the stop band attenuation in the filter response. | `MATH:MATH<value>:FILTer:SATTenuation <value>` | 694 |
| `MATH:MATH<x>:FILTer:SAVe <QString>` | `<x>, <QString>` | Saves the filter file. | `MATH:MATH<value>:FILTer:SAVe <value>` | 694 |
| `MATH:MATH<x>:FILTer:SAVe:RESPonse {1\|0}` | `{1\|0}` | Sets the filter response images to be saved while saving the filter file. | `MATH:MATH<value>:FILTer:SAVe:RESPonse 1` | 695 |
| `MATH:MATH<x>:FILTer:SDEViation <NR3>` | `<x>, <NR3>` | Sets or queries the standard deviation in Gaussian filter. | `MATH:MATH<value>:FILTer:SDEViation <value>` | 695 |
| `MATH:MATH<x>:FILTer:SDURation <NR3>` | `<x>, <NR3>` | Sets or queries the symbol duration for raised cosine or root raised | `MATH:MATH<value>:FILTer:SDURation <value>` | 696 |
| `MATH:MATH<x>:FILTer:SOURce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries color of the specified math filter source. | `MATH:MATH<value>:FILTer:SOURce CH<value>` | 696 |
| `MATH:MATH<x>:FILTer:SYMBols <NR1>` | `<x>, <NR1>` | Sets or queries the symbol for raised cosine or root raised cosine filter. | `MATH:MATH<value>:FILTer:SYMBols <value>` | 697 |
| `MATH:MATH<x>:FILTer:TWIDth <NR3>` | `<x>, <NR3>` | Sets or queries the filter transition width for Custom filter response. | `MATH:MATH<value>:FILTer:TWIDth <value>` | 697 |
| `MATH:MATH<x>:FILTer:TYPe {LPASs\| HPASs\| BPASs\| BSTop\| APASs\| HILBert\| DIFFerentiator\| RC\| RRC}` | `{LPASs\| HPASs\| BPASs\| BSTop\| APASs\| HILBert\| DIFFerentiator\| RC\| RRC}` | Specifies or returns the filter type. | `MATH:MATH<value>:FILTer:TYPe LPASs` | 697 |
| `MATH:MATH<x>:FLEXray:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:FLEXray:SUPPortedfields DATa` | 698 |
| `MATH:MATH<x>:FUNCtion {ADD\|SUBtract\|MULTiply\|DIVide}` | `{ADD\|SUBtract\|MULTiply\|DIVide}` | Sets or queries the basic math arithmetic function. | `MATH:MATH<value>:FUNCtion ADD` | 698 |
| `MATH:MATH<x>:I2C:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for I2C | `MATH:MATH<value>:I2C:SUPPortedfields DATa` | 700 |
| `MATH:MATH<x>:I3C:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for I3C | `MATH:MATH<value>:I3C:SUPPortedfields DATa` | 700 |
| `MATH:MATH<x>:INTERpolation {ON\|OFF}` | `{ON\|OFF}` | Sets or queries whether sinc interpolation is enabled for math on bus | `MATH:MATH<value>:INTERpolation ON` | 700 |
| `MATH:MATH<x>:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries color of the specified math's label. | `MATH:MATH<value>:LABel:COLor <value>` | 701 |
| `MATH:MATH<x>:LABel:FONT:BOLD {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries bold state of the specified math label. | `MATH:MATH<value>:LABel:FONT:BOLD <value>` | 701 |
| `MATH:MATH<x>:LABel:FONT:ITALic {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries italic state of the specified math label. | `MATH:MATH<value>:LABel:FONT:ITALic <value>` | 702 |
| `MATH:MATH<x>:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries font size of the specified math label. | `MATH:MATH<value>:LABel:FONT:SIZE <value>` | 702 |
| `MATH:MATH<x>:LABel:FONT:UNDERline {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the underline state of the specified math label. | `MATH:MATH<value>:LABel:FONT:UNDERline <value>` | 703 |
| `MATH:MATH<x>:LABel:XPOS <NR1>` | `<x>, <NR1>` | Sets or queries the X screen offset where the math waveform label is | `MATH:MATH<value>:LABel:XPOS <value>` | 704 |
| `MATH:MATH<x>:LABel:YPOS <NR1>` | `<x>, <NR1>` | Sets or queries the Y screen offset where the math waveform label is | `MATH:MATH<value>:LABel:YPOS <value>` | 704 |
| `MATH:MATH<x>:DEFine <QString>` | `<x>, <QString>` | Defines new waveforms using mathematic expressions. | `MATH:MATH<value>:DEFine <value>` | 686 |
| `MATH:MATH<x>:GATing {NONE\|SCREEN\|CURSor}` | `{NONE\|SCREEN\|CURSor}` | Specifies or returns the gating setting. | `MATH:MATH<value>:GATing NONE` | 699 |
| `MATH:MATH<x>:LABel:NAMe <QString>` | `<x>, <QString>` | Sets or queries the label string. | `MATH:MATH<value>:LABel:NAMe <value>` | 703 |
| `MATH:MATH<x>:LIN:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for LIN | `MATH:MATH<value>:LIN:SUPPortedfields DATa` | 705 |
| `MATH:MATH<x>:MDIO:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for MDIO | `MATH:MATH<value>:MDIO:SUPPortedfields DATa` | 705 |
| `MATH:MATH<x>:MIL1553B:SUPPortedfields {DATa\|PAYLoad}` | `{DATa\|PAYLoad}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:MIL1553B:SUPPortedfields DATa` | 705 |
| `MATH:MATH<x>:ONEWIRe:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:ONEWIRe:SUPPortedfields DATa` | 706 |
| `MATH:MATH<x>:PARallel:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:PARallel:SUPPortedfields DATa` | 706 |
| `MATH:MATH<x>:PSIFIVe:SUPPortedfields {DATa\|DRA\|DRB\|SDATa}` | `{DATa\|DRA\|DRB\|SDATa}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:PSIFIVe:SUPPortedfields DATa` | 707 |
| `MATH:MATH<x>:RS232C:SUPPortedfields {DATa\|TXData\|RXData}` | `{DATa\|TXData\|RXData}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:RS232C:SUPPortedfields DATa` | 707 |
| `MATH:MATH<x>:SDLC:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for SDLC | `MATH:MATH<value>:SDLC:SUPPortedfields DATa` | 708 |
| `MATH:MATH<x>:SENT:SUPPortedfields {FCData\|FCDFirst\|FCDTwo\|SDATa}` | `{FCData\|FCDFirst\|FCDTwo\|SDATa}` | Sets or queries the field type for the math for the bus source for SENT | `MATH:MATH<value>:SENT:SUPPortedfields FCData` | 708 |
| `MATH:MATH<x>:SIGNeddata {ON\|OFF}` | `{ON\|OFF}` | Sets or queries value to denote that bus field is decoded as signed/ | `MATH:MATH<value>:SIGNeddata ON` | 708 |
| `MATH:MATH<x>:SMBUS:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for | `MATH:MATH<value>:SMBUS:SUPPortedfields DATa` | 709 |
| `MATH:MATH<x>:SOUrce<x> {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the specified math source. | `MATH:MATH<value>:SOUrce<value> CH<value>` | 709 |
| `MATH:MATH<x>:SPECTral:HORZ {LOG\|LINEAr}` | `{LOG\|LINEAr}` | Sets or queries the horizontal display scale of the spectral math | `MATH:MATH<value>:SPECTral:HORZ LOG` | 710 |
| `MATH:MATH<x>:SPECTral:MAG {LINEAr\|DBM}` | `{LINEAr\|DBM}` | Sets or queries the units of the SpectralMag function in the specified | `MATH:MATH<value>:SPECTral:MAG LINEAr` | 711 |
| `MATH:MATH<x>:SPECTral:PHASE {DEGrees\| RADians\| GROUPDelay}` | `{DEGrees\| RADians\| GROUPDelay}` | Sets or queries the units of a SpectralPhase function in the specified | `MATH:MATH<value>:SPECTral:PHASE DEGrees` | 711 |
| `MATH:MATH<x>:SPECTral:SOUrce {CH<x>\|MATH<x>\|REF<x>}` | `{CH<x>\|MATH<x>\|REF<x>}` | Sets or queries the specified spectral math source. | `MATH:MATH<value>:SPECTral:SOUrce CH<value>` | 712 |
| `MATH:MATH<x>:SPECTral:SUPPress {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries whether suppression threshold for the specified math | `MATH:MATH<value>:SPECTral:SUPPress OFF` | 712 |
| `MATH:MATH<x>:SPECTral:SUPPress:VALue <NR3>` | `<x>, <NR3>` | Sets or queries in volts the value of suppression threshold of the | `MATH:MATH<value>:SPECTral:SUPPress:VALue <value>` | 713 |
| `MATH:MATH<x>:SPECTral:TYPE {MAGNitude\|PHASe\|REAL\|IMAGinary}` | `{MAGNitude\|PHASe\|REAL\|IMAGinary}` | Sets or queries the FFT type selected for spectral analysis. | `MATH:MATH<value>:SPECTral:TYPE MAGNitude` | 713 |
| `MATH:MATH<x>:SPECTral:UNWRap {OFF\|ON\|0\|1}` | `{OFF\|ON\|0\|1}` | Sets or queries whether phase unwrap of the spectral analyzer output | `MATH:MATH<value>:SPECTral:UNWRap OFF` | 714 |
| `MATH:MATH<x>:SPECTral:WINdow {RECTANGular\|HAMMing\| HANNing\|BLACKMANHarris\|KAISERBessel\|GAUSSian\|` | `<x>` | Sets or queries the window function used to multiply the spectral | `MATH:MATH<value>:SPECTral:WINdow {RECTANGularHAMMing HANNingBLACKMANHarrisKAISERBesselGAUSSian` | 715 |
| `MATH:MATH<x>:SPI:SUPPortedfields {DATa\|MOSIdata\|MISOdata}` | `{DATa\|MOSIdata\|MISOdata}` | Sets or queries the field type for the math for the bus source for SPI | `MATH:MATH<value>:SPI:SUPPortedfields DATa` | 715 |
| `MATH:MATH<x>:SPMI:SUPPortedfields {DATa\|CDATa\|RDATa}` | `{DATa\|CDATa\|RDATa}` | Sets or queries the field type for the math for the bus source for SPMI | `MATH:MATH<value>:SPMI:SUPPortedfields DATa` | 716 |
| `MATH:MATH<x>:SVID:SUPPortedfields {MPAYload\|SPAYload}` | `{MPAYload\|SPAYload}` | Sets or queries the field type for the math for the bus source for SVID | `MATH:MATH<value>:SVID:SUPPortedfields MPAYload` | 716 |
| `MATH:MATH<x>:TYPe {BASic\|FILTER\|FFT\|ADVanced}` | `{BASic\|FILTER\|FFT\|ADVanced}` | Sets or queries the math type. | `MATH:MATH<value>:TYPe BASic` | 717 |
| `MATH:MATH<x>:USB:SUPPortedfields {DATa}` | `{DATa}` | Sets or queries the field type for the math for the bus source for USB | `MATH:MATH<value>:USB:SUPPortedfields DATa` | 717 |
| `MATH:MATH<x>:VUNIT <QString>` | `<x>, <QString>` | Sets or queries the math custom vertical units. | `MATH:MATH<value>:VUNIT <value>` | 718 |
| `REF:REF<x>:DESKew <NR3>` | `<x>, <NR3>` | Sets or queries the deskew time for the specified reference. | `REF:REF<value>:DESKew <value>` | 1160 |
| `REF:REF<x>:LABel:COLor <QString>` | `<x>, <QString>` | Sets or queries the color of the specified ref label. | `REF:REF<value>:LABel:COLor <value>` | 1161 |
| `REF:REF<x>:LABel:FONT:BOLD {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the bold state of the specified reference label. | `REF:REF<value>:LABel:FONT:BOLD <value>` | 1161 |
| `REF:REF<x>:LABel:FONT:ITALic {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the italic state of the specified reference label. | `REF:REF<value>:LABel:FONT:ITALic <value>` | 1162 |
| `REF:REF<x>:LABel:FONT:SIZE <NR1>` | `<x>, <NR1>` | Sets or queries the font size of the specified reference label. | `REF:REF<value>:LABel:FONT:SIZE <value>` | 1162 |
| `REF:REF<x>:LABel:FONT:UNDERline {<NR1>\|OFF\|ON}` | `{<NR1>\|OFF\|ON}` | Sets or queries the underline state of the specified reference | `REF:REF<value>:LABel:FONT:UNDERline <value>` | 1163 |
| `REF:REF<x>:LABel:NAMe <QString>` | `<x>, <QString>` | Sets or queries the label of the designated waveform. | `REF:REF<value>:LABel:NAMe <value>` | 1163 |
| `REF:REF<x>:LABel:XPOS <NR1>` | `<x>, <NR1>` | Sets or queries the position of the reference waveform label on | `REF:REF<value>:LABel:XPOS <value>` | 1164 |
| `REF:REF<x>:LABel:YPOS <NR1>` | `<x>, <NR1>` | Sets or queries the position of the reference waveform label on | `REF:REF<value>:LABel:YPOS <value>` | 1164 |
| `REF:REF<x>:SOUrce <QString>` | `<x>, <QString>` | Sets or queries the filename used by the given reference. | `REF:REF<value>:SOUrce <value>` | 1164 |

## 4. Source and validation notes

- Source: *4/5/6 Series MSO Programmer Manual*, Tektronix, 077-1898-05, September 2026.
- Detailed command descriptions begin on printed page 214 and continue through the command reference.
- This catalog uses only command headings with a matching **Syntax** block, so undocumented commands are not generated.
- Numeric limits and optional feature requirements are model-dependent and are not fabricated when absent from the index or syntax line.
- Some commands have separate query forms listed under the same detailed manual entry; consult that entry for exact query syntax and returned values.
- Automated extraction can omit commands with nonstandard multiline syntax; this reference is a documented command catalog, not a certified exhaustive device driver.
