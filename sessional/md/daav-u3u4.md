## Unit III Data Acquisition

Real-time data acquisition: transducers, instrumentation systems, the data acquisition system (DAS) block by block, signal conditioners (DA, IA), ADC, sample and hold, pressure and temperature DAS designs, and the data logger.

### 3.1 Real-time data acquisition

Real-time acquisition means the reading, the processing and the response all happen while the event is still going on, not hours later. (jab ho raha hai, usi waqt pakdo)

> **Definition: Real-time data acquisition** is collecting sensor data and processing it within a fixed time limit, called the **deadline**, so that the result is available while the physical process is still running.

**Fig 3.1 Â· One cycle of a real-time acquisition loop: every step must finish before the next tick**

Diagram labels: Timer tick (fixed interval) | Read sensor (take a sample) | Convert with ADC | Process: scale, filter, check limits | Output: display, alarm or control action | Log the sample to memory | Wait for next tick, then repeat

Draw it: oval at top, 5 process boxes in a column with arrows, a shaded box for the output step, oval at the bottom; arrow back up to the top oval for the loop.

- **Deadline**: the time allowed for one full cycle. With a sampling rate $f_s$ the sample period is $T_s = \frac{1}{f_s}$, and the whole loop must finish within $T_s$. (agla sample kab aayega)
- **Hard real time**: missing a deadline is a failure, for example a patient ventilator alarm or an airbag controller.
- **Soft real time**: an occasional late result is tolerable, for example a live chart on a laptop screen.
- **Latency**: the delay between the event and the output. It must be small enough for the use.
- **Sampling rate**: samples per second. The sampling theorem gives the minimum: $f_s \ge 2 f_{max}$, where $f_{max}$ is the highest frequency in the signal.
- **Steady timing**: the gap between samples must stay the same (small jitter). Uneven gaps distort any frequency measured from the data.
- **Buffer**: data keeps arriving while the processor is busy, so samples wait in memory until they are handled.

| Point | Real-time acquisition | Offline (batch) acquisition |
|---|---|---|
| When the data is used | While the process runs | After the test, or later |
| Deadline | Fixed and must be met | None |
| Response | Can raise an alarm or drive a control output | Analysis only |
| Main design concern | Timing and latency | Storage size and file format |
| Example | ICU patient monitor | Weather readings downloaded next day |

Examples from practice:

- **Patient monitor**: ECG and oxygen readings are drawn live, and an alarm sounds when a limit is crossed.
- **Industrial process**: a furnace temperature loop reads a thermocouple and changes the heater power on every cycle.
- **Weather station**: temperature, humidity and wind are sampled at regular intervals, shown live and also logged for later study.

> **Example: sampling rate for a vibration sensor**

> Highest frequency in the signal: 2 kHz.

> Minimum sampling rate: $f_s \ge 2 \times 2\ \text{kHz} = 4\ \text{kS/s}$.

> Chosen rate: 10 kS/s (a safe margin above the minimum, a design choice).

> Sample period: $T_s = \frac{1}{10\,000} = 100\ \mu\text{s}$.

> Each cycle of read, convert, process and output must take less than 100 Âµs.

> **Common mistake:** real time does not mean fast. A very fast system that sometimes misses its deadline is not real-time. The test is "on time every time".

> **Quick recall** Real time = result before the deadline; deadline = $1/f_s$; minimum rate $f_s \ge 2 f_{max}$; hard real time = a miss is a failure, soft = a late result is tolerated.

### 3.2 Review of transducers

Every measurement starts with a transducer, the device that touches the physical quantity and turns it into something electrical. (pehli kadi: cheez ko bijli ke signal mein badlo)

> **Definition:** A **transducer** is a device that converts one form of energy into another, usually into an electrical signal, so that a physical quantity (the **measurand**) can be measured, recorded or processed.

**Fig 3.2 Â· Active and passive transducers, with examples**

Diagram labels: Transducers | Active (generates its own output) | Thermocouple | Piezoelectric | Photovoltaic cell | Passive (needs external excitation) | RTD | Thermistor | Strain gauge | LVDT | Potentiometer

Draw it: root box at top, two boxes below it (Active, Passive), then the examples under each as a row of small boxes.

- **Sensor and transducer**: the class notes treat the two words as the same input device ("a sensor is also called a transducer"). In a DAS, the primary sensing element senses the quantity and gives an electrical output. (dono shabd class mein ek hi cheez ke liye)
- **Active transducer**: its output comes from the measurand itself, with no external supply. The thermocouple produces an emf from a temperature difference (Seebeck effect); a piezoelectric element produces charge under force or pressure; a photovoltaic cell produces a voltage from light.
- **Passive transducer**: its electrical property changes, and an external supply or excitation is needed to read the change. An RTD changes resistance with temperature; a strain gauge changes resistance with strain; an LVDT needs an AC excitation.
- **Analog or digital output**: analog output is a continuous voltage, current or resistance; digital output is a coded or pulsed signal, such as an encoder.
- **Primary or secondary** (textbook split): the primary element senses the measurand and moves or deforms; the secondary element converts that motion or deformation into an electrical signal. In a DAS the two together form the one sensing element described above.
- **By measurand**: the quantities a DAS measures are temperature, voltage, current, strain and pressure, shock and vibration, distance and displacement, RPM, angle and discrete events, and weight. Other measurands include light and images, sound, mass, position and speed.

#### Static characteristics (steady input)

- **Accuracy**: closeness of the reading to the true value.
- **Precision**: closeness of repeated readings to each other.
- **Sensitivity**: change in output for a unit change in input, for example mV per Â°C.
- **Linearity**: how close the output stays to a straight line through the input range.
- **Resolution**: the smallest change in the input that gives a visible change in the output.
- **Hysteresis**: the output for the same input differs when the input is approached from below and from above.
- **Drift**: slow change of the output at a constant input, over time.

Range (span) is also a static term: the range is the lowest to highest measurable input, and the span is the highest minus the lowest.

> **Mnemonic All Pupils Study Like Really Hard Daily** = Accuracy, Precision, Sensitivity, Linearity, Resolution, Hysteresis, Drift (static characteristics).

#### Dynamic characteristic

- **Response time**: how quickly the output follows a change in the input. A slow sensor smooths out fast changes and can miss them.

| Measurand | Transducer | Principle | Output | Type |
|---|---|---|---|---|
| Temperature | Thermocouple | Seebeck effect | Small voltage (mV) | Active |
| Temperature | RTD (Pt100) | Resistance rises with temperature, $R_T = R_0(1+\alpha T)$ | Resistance | Passive |
| Temperature | Thermistor (NTC) | Resistance falls steeply as temperature rises | Resistance | Passive |
| Force, pressure, load | Strain gauge (in a load cell) | Resistance changes with strain | Resistance, then voltage in a bridge | Passive |
| Displacement | LVDT | Inductive coupling moves with the core | AC voltage proportional to position | Passive |
| Displacement | Potentiometer | Slider moves along a resistance track | Voltage (divider) | Passive |
| Vibration, shock | Accelerometer (piezoelectric type) | Crystal produces charge under acceleration | Charge, read as voltage | Active |
| Light | Photovoltaic cell | Light creates a voltage | Voltage or current | Active |
| Sound | Microphone | Diaphragm moves with sound pressure | Small voltage | Active (dynamic type); passive (condenser type, needs bias) |
| Current (AC or DC) | Current transducer (shunt type) | Voltage across a precision resistor proportional to current | Voltage | Passive |

Selection criteria, in short:

- Range and span of the measurand.
- Accuracy, sensitivity and linearity needed.
- Response time for the fastest change expected.
- Working environment: temperature, humidity, vibration, corrosion.
- Output form, so the signal conditioner can take it directly.
- Size, mounting, cost and calibration effort.

> **Example: sensitivity of an illustrative sensor**

> Output: 0 V at 0 Â°C and 1.0 V at 100 Â°C.

> Sensitivity $= \frac{\Delta V}{\Delta T} = \frac{1.0\ \text{V}}{100\ \text{Â°C}}$.

> $= 0.01\ \text{V/Â°C} = 10\ \text{mV/Â°C}$. (Illustrative numbers, not a real device.)

> **Common mistake:** do not write the sensor and the transducer as two separate blocks of the chain. In a DAS they are the same first element.

> **Quick recall** Transducer converts the measurand, usually to electrical; active makes its own output, passive needs excitation; static: accuracy, precision, sensitivity, linearity, resolution, hysteresis, drift; dynamic: response time.

### 3.3 Introduction to instrumentation systems

An instrumentation system is a chain of small jobs: sense, convert, manipulate, transmit, present. Each job has one element, and the chain ends with a reading a person or a machine can use. (naapo, badlo, saaf karo, bhejo, dikhao)

> **Definition:** An **instrumentation system** is an arrangement of functional elements that together sense a physical quantity, convert and condition it, transmit it, and present it in a usable form.

**Fig 3.3 Â· Functional elements of a temperature instrument, with a Pt100 as the sensor**

Diagram labels: Primary sensing element | Pt100 senses temperature | Variable conversion | bridge: resistance to voltage | Variable manipulation | amplifier and scaling | Data transmission | cable or bus | Data presentation | display, recorder or PC

Draw it: five boxes in a row joined by arrows, each with its name and a small label; shade the last box.

- **Primary sensing element**: the first element, in contact with the measurand. It senses the quantity (a bulb, a diaphragm, a thermocouple junction, a strain gauge). This is the sensor (transducer) of 3.2: it senses the quantity and gives an electrical output. (sabse pehle cheez ko chhoota hai)
- **Variable conversion element**: converts the sensed quantity into a form that is easy to process, usually electrical. A bridge turns a resistance change into a small voltage change.
- **Variable manipulation element**: changes the size or shape of the signal: amplifying, filtering, scaling or linearising. In a DAS this job is done by the signal conditioner (3.6).
- **Data transmission element**: carries the signal to where it is needed, by cable, wireless link, or a bus to a controller.
- **Data presentation element**: shows or records the result: a pointer meter, a digital display, a chart recorder, or a file on a computer.

> **Mnemonic Some Cats Make Tasty Pizza** = Sensing, Conversion, Manipulation, Transmission, Presentation (the five elements in order).

> **Example: Pt100 temperature instrument at 100 Â°C**

> Sensing: $R_T = R_0(1 + \alpha T) = 100 \times (1 + 0.00385 \times 100)$.

> Sensing result: $R_T = 138.5\ \Omega$.

> Conversion: the bridge turns the change from 100 Î© into a small voltage.

> Manipulation: the amplifier scales that voltage to a standard range.

> Transmission and presentation: the value is sent to a controller and shown as 100 Â°C.

> Five elements, five jobs, one reading.

#### How the functional elements map to a DAS

| Functional element | Matching DAS block (3.6) |
|---|---|
| Primary sensing | Transducer |
| Variable conversion | Bridge or excitation part of the signal conditioner |
| Variable manipulation | Amplifier, filter and linearisation in the signal conditioner |
| Data transmission | Multiplexer and wiring to the ADC |
| Data presentation | Processor, display and storage |

> **Common mistake:** writing "transducer" for every element. The transducer is only the first (sensing) element. The other four elements are separate jobs, even when they sit in one box.

> **Quick recall** Sense, convert, manipulate, transmit, present. The first element senses, the last element shows.

### 3.4 Types of instrumentation systems

Instruments differ in two ways: the kind of signal they handle, and how much of the work the operator does by hand. (signal kaisa hai, aur kaam kaun karta hai)

> **Definition:** An **analog instrument** works on a continuous signal and shows its reading on a moving scale or pen; a **digital instrument** works on coded numbers and shows its reading as digits. The class notes use this analog and digital split for data acquisition systems.

**Fig 3.4 Â· Two ways to classify instrumentation systems**

Diagram labels: Instrumentation systems | By signal | Digital: coded numbers; digital multimeter, digital DAS | By operation | Manual: operator sets range, reads and writes the value | Intelligent: microprocessor with self-check and calibration

Draw it: root box at top, two boxes (By signal, By operation) below, then two or three leaf boxes under each.

#### Analog or digital

- **Analog**: the signal is continuous, so the reading can take any value. A pointer on a scale moves smoothly.
- **Digital**: the signal is a number. The ADC gives a code, and the display shows digits.
- **Resolution**: an analog reading is limited by the scale marks and by reading by eye. A digital reading is limited by the number of bits or digits.
- **Noise**: a digital signal is coded, so small noise on the line does not change the stored value, while analog signals pick up noise directly.
- **Copies**: a digital record can be copied without loss; an analog record (tape, chart) loses quality with each copy.

| Point | Analog instrument | Digital instrument |
|---|---|---|
| Signal | Continuous voltage or current | Coded numbers |
| Display | Pointer and scale | Digits or a screen |
| Limit on reading | Scale marks, reading error | Number of bits or digits |
| Storage and transfer | Chart or magnetic tape | Files, network, computer |
| Example | Analog voltmeter, paper chart recorder | Digital multimeter, digital DAS |

#### Manual, automatic or intelligent

Instruments are also grouped by how much of the work the operator does.

- **Manual**: the operator selects the range, takes each reading and writes it down.
- **Automatic**: the system takes a set of readings in a fixed sequence and records them, with no operator for each sample. A data logger is an example.
- **Intelligent**: a microprocessor inside the instrument adds self-test, self-calibration, linearisation, auto-ranging and digital communication (see 3.5).

> **Common mistake:** "automatic" does not mean "intelligent". An automatic instrument follows a fixed sequence. An intelligent instrument also checks itself and corrects its own readings.

> **Quick recall** Analog = continuous signal, pointer; digital = coded numbers, digits; manual = operator does each step; automatic = fixed sequence, no operator per sample; intelligent = microprocessor with self-check and calibration.

### 3.5 Data acquisition system and its use in intelligent instrumentation

A data acquisition system (DAS) takes many sensor signals, turns them into numbers, and stores, shows and analyses them in a computer. (bahut sensors, ek computer, ek record)

> **Definition:** A **data acquisition system** is the set of hardware and software that measures physical phenomena with sensors, converts the signals to digital form, and performs conversion, storage, transmission and processing of the data.

**Fig 3.5 Â· Digital DAS: the measurement chain from sensor to computer**

Diagram labels: Transducer | measures | Signal conditioner | amplify, filter | Multiplexer | one channel at a time | Sample and hold | holds the level | ADC | analog to digital | Computer | store, show, analyse

Draw it: six boxes in a row with arrows, the last box shaded; write one short label under each box.

- **Four core parts** (class notes): sensors, signal conditioning, analog-to-digital converter, and a computer with DAQ software for logging and analysis.
- **Compared with tape and paper** (class notes): data acquisition is distinct from earlier recording to tape or paper charts. The signals are converted from analog to digital and then recorded to a digital medium such as ROM, flash media or hard disk drives.
- **Multi-channel signal conditioning**: a typical DAS has several channels of conditioning circuitry between the sensors and the A/D subsystem, one channel per sensor.
- **Multiplexer**: connects one of many channel inputs to the shared path at a time, so one ADC can serve many channels.
- **Sample and hold**: a circuit between the multiplexer and the ADC that keeps the level steady during conversion. Fig 3.5 shows it as a block; its job is set out in 3.6.
- **What the computer does**: stores the stream, scales the codes into engineering units, draws the waveform, and produces reports.

#### Single-channel and multi-channel

- **Single-channel DAS**: one sensor, one conditioner and one converter path. Used when one quantity is measured.
- **Multi-channel DAS**: many sensors share the same ADC through a multiplexer, or each has its own conditioner. Used in testing a vehicle or a machine, where many points are measured together.

> **Example: data rate of an 8-channel DAS**

> 8 channels, each at 1 000 samples per second, each sample 12 bits.

> Bit rate: 8 Ã— 1 000 Ã— 12 = 96 000 bit/s = 96 kbit/s.

> Byte rate: 96 000 Ã· 8 = 12 000 B/s = 12 kB/s.

> In one hour: 12 000 Ã— 3 600 = 43.2 MB (rough; headers and timestamps not counted).

#### Analog DAS and digital DAS

The class notes divide DAS into analog and digital systems. The analog one has no ADC, so its output goes straight to display and recorders.

**Fig 3.6 Â· Analog DAS: no converter, the conditioned signal goes to three outputs**

Diagram labels: Transducer | Signal | conditioner | Multiplexer | Visual display | Graphic recorder | Magnetic recorder

Draw it: three boxes in a row, one arrow between each pair, then a branch from the Multiplexer to three boxes stacked on the right.

| Point | Analog DAS | Digital DAS |
|---|---|---|
| Conversion | None; the signal stays analog | ADC converts the signal to numbers |
| Output | Visual display, graphic recorder, magnetic tape | Digital recorder, files on SSD or HDD, network |
| Processing | Limited, by hand or by a separate instrument | By computer, any formula or filter |
| Copies | Lose quality with each copy | Copied without loss |
| Typical example | Paper chart recorder | PC with a DAQ card |

A digital DAS performs three operations (class notes): acquisition of the analog signals, conversion of the analog signals into digital data, and processing of the digital data.

#### What makes an instrument intelligent

- **Self-calibration**: the instrument checks its zero and gain against a reference and corrects them.
- **Linearisation**: the instrument corrects a non-linear sensor output, using a stored table or a formula.
- **Auto-ranging**: the instrument chooses the gain or measurement range by itself.
- **Diagnostics**: the instrument detects faults such as a broken sensor wire.
- **Communication**: the instrument sends its readings over a bus or network.

> **Mnemonic Smart Lines Are Dependable, Connected** = Self-calibration, Linearisation, Auto-ranging, Diagnostics, Communication.

#### Uses

- Product testing: automobiles, aircraft, medical devices, large machinery (class notes). Measured data replaced subjective opinions, such as a test driver's view of a suspension.
- Biomedical and aerospace applications (class notes).
- Six capabilities, present in different proportions: data recording, data storing, real-time visualisation, post-recording review, data analysis, and report generation.

A data logger is a stand-alone DAS with its own memory and battery; the full comparison is in 3.12.

> **Common mistake:** an analog DAS is not "a DAS with no sensor". The analog DAS also has a transducer; only the ADC is missing.

> **Quick recall** DAS = sensors, conditioning, multiplexer, ADC, computer; analog DAS has no ADC; intelligent instrument = self-calibration, linearisation, auto-ranging, diagnostics, communication.

### 3.6 Blocks of a DAS in detail

Each block of a DAS has one job and leaves the signal in a known form for the next block. Learn the job and the output form of each block, and the whole chain can be drawn from memory. (har block ka ek kaam, aur output ka roop yaad rakho)

> **Definition:** The **blocks of a DAS** are the stages that carry a physical signal from the transducer to digital storage or display. Each stage amplifies, selects, holds, converts, stores or shows the signal in one defined way.

#### Stage 1: from the quantity to a clean signal

**Fig 3.7 Â· Stage 1: transducer and signal conditioner**

Diagram labels: Physical quantity | temperature, force | mV or mA, small | Transducer | converts to electrical | noisy, weak | Signal conditioner | clean, scaled voltage

Draw it: three boxes in a row with two labelled arrows between them; shade the conditioner box.

- **Transducer**: converts the measurand to an electrical signal. Its output may be a few millivolts, a current, or a resistance.

**Signal conditioner**: prepares the sensor output for digitising. Its tasks are:

  - **Amplification**: raises a small signal, for example a few millivolts, to a nominal level such as 0 to 5 V.
  - **Filtering**: removes electrical interference and noise. The four basic filters are low-pass (rolls off above a frequency), high-pass (passes frequencies above a value), band-pass (passes a band) and band-reject (stops a band).
  - **Isolation**: separates the sensor circuit electrically from the rest of the system, for safety and to avoid ground loops.
  - **Linearisation**: corrects a non-linear sensor such as a thermocouple so that the output is proportional to the measurand.
  - **Excitation**: supplies the voltage or current that a bridge or RTD needs.

#### Stage 2: select, hold and convert

**Fig 3.8 Â· Stage 2: channel select, hold and convert**

Diagram labels: Multiplexer | one channel | one at a time | Sample and hold | freezes the level | held voltage | ADC | n-bit code | digital word | Digital code

Draw it: four boxes in a row with three labelled arrows; shade the last box.

- **Multiplexer**: selects one of the channel inputs and passes it on. It only switches; it does not convert.
- **Sample and hold**: takes a snapshot of the voltage and holds it steady while the ADC works. Its terms (acquisition, hold, droop) are in 3.9.
- **ADC**: converts the held voltage into an n-bit code. Its resolution is set by the number of bits $n$.

> **ADC resolution:** the smallest voltage step, one LSB, is $\text{LSB} = \frac{V_{FS}}{2^{n}}$, where $V_{FS}$ is the full-scale input range and $n$ the number of bits. A rounding converter has a quantization error of $\pm \frac{1}{2}\,\text{LSB}$. A truncating converter has an error between 0 and 1 LSB.

> **Example: 10-bit ADC on a 0 to 5 V input**

> Levels: $2^{10} = 1024$.

> $\text{LSB} = \frac{5}{1024} = 0.0048828125\ \text{V} = 4.883\ \text{mV}$.

> Rounding error limit: $\pm \frac{1}{2} \times 4.883 = \pm 2.441\ \text{mV}$.

> Input 2.5 V: code $= 2.5 / 0.0048828 = 512$, binary 1000000000.

> Input 3.3 V (truncating): $3.3 / 0.0048828 = 675.84$, code 675, binary 1010100011. Decoded value $675 \times 0.0048828\ \text{V} = 3.2959\ \text{V}$, error $3.3 - 3.2959 = 0.0041\ \text{V} = 4.1\ \text{mV}$ (less than one LSB).

> Same input with a rounding converter: code 676, decoded 3.3008 V, error $-0.78$ mV.

> Resolution 4.883 mV per step; the code for 3.3 V is 675 (truncating) or 676 (rounding).

#### Stage 3: the sampling rate

- **Sampling rate** $f_s$ is how often the ADC takes a value. It is not the resolution, which is the number of bits.
- **Minimum**: for a 1 kHz signal, $f_s \ge 2\ \text{kHz}$. At 2 kHz there are 2 samples per cycle, the theoretical minimum with no margin. In practice the signal is sampled several times faster, for example 5 to 10 times the signal frequency (a design choice, not a fixed standard).
- At 8 kHz there are 8 samples per cycle, one every 125 Âµs. At 10 kHz there are 10 samples per cycle, one every 100 Âµs (10 kHz is an illustrative choice).

> **Example: multiplexed ADC throughput**

> One ADC at 100 kS/s, shared by 8 channels.

> Per-channel rate: $100\ \text{kS/s} \div 8 = 12.5\ \text{kS/s}$.

> Each channel gets a new sample every 80 Âµs (8 slots of 10 Âµs each).

The ADC slots of 10 Âµs are the same 100 kS/s shared among channels. The sample-and-hold keeps each value steady for the duration of one conversion.

#### Stage 4: process, store, display

**Fig 3.9 Â· Stage 4: processor feeds storage and display; DAC drives an actuator for control**

Diagram labels: Processor | (MCU or PC) | From ADC | Storage | SSD / HDD | Display | or recorder | DAC | digital to analog | Actuator | valve, motor

Draw it: a central box (Processor) with an input arrow from the left; three arrows from its right side to Storage, Display and DAC stacked on the right; an arrow from DAC to a last box, Actuator.

- **Processor**: a microcontroller or PC that scales codes into engineering units, applies calibration, averages readings, checks alarm limits and computes FFT graphs.
- **Storage**: an SSD or HDD streams the data from the ADC to permanent storage, so it can be analysed after the test. Files are exported as CSV or UNV (class notes).
- **Display**: waveforms are drawn as Y/T graphs against a grid, with numeric readouts, bar-graph meters and FFT frequency graphs (class notes).
- **DAC**: the digital-to-analog converter runs the other way. It turns a digital control value back into an analog voltage or current for a valve, motor or heater.

> **Mnemonic Tom Can Make Some Awesome Pictures Stored Digitally** = Transducer, Conditioner, Multiplexer, Sample-hold, ADC, Processor, Storage, Display (the measurement chain in order; the DAC is the return path for control).

> **Common mistake:** the multiplexer is not a converter, and sampling rate is not resolution. The ADC converts. The sampling rate sets how often; the number of bits sets how finely each value is measured.

> **Quick recall** Transducer, conditioner (amplify, filter, isolate, linearise), multiplexer (select one), sample and hold (freeze), ADC (code), processor, storage and display; DAC goes back to analog for control. LSB = $V_{FS}/2^n$.

### 3.7 Signal conditioners: differential and instrumentation amplifiers

The sensor output is only a few millivolts, noisy and often non-linear. The conditioner fixes it before the ADC sees it. (sensor ka signal kamzor, shor wala aur tedha hota hai)

> **Definition: Signal conditioning** is the set of circuits that take the raw output of a transducer and **amplify, filter, linearise, isolate and excite** it, so that it becomes a clean voltage in the range the ADC can digitise.

**Fig 3.10 Â· Signal conditioning chain between sensor and ADC**

Diagram labels: Sensor | mV, noisy | Amplify | small to volts | Filter | remove noise | Linearise and isolate | clean signal | ADC | volts to number

Draw it: five boxes in one row with arrows; shade the ADC box at the end.

- **Amplification**: raises the millivolt signal to a usable level, for example 20 mV to 5 V.
- **Filtering**: removes electrical noise and unwanted frequencies. Mains pickup at 50 Hz is the usual case in India. (bijli ki hum)
- **Linearisation**: corrects the non-linear output of sensors such as thermocouples and thermistors.
- **Isolation**: separates the sensor circuit electrically from the computer. It protects the computer and breaks ground loops.
- **Excitation**: supplies a stable voltage or current to passive sensors such as bridges and RTDs. (sensor ko bijli dena)
- **Scaling and offset**: maps the sensor range onto the input range of the ADC.

#### Four basic filter types

A filter is named by the band it passes. (kaunsi frequency pass hogi)

**Fig 3.11 Â· The four basic filter types**

Diagram labels: Signal filters | Low-pass: passes below cut-off fc, rolls off above | High-pass: passes above fc, blocks below | Band-pass: passes one band between two cut-offs | Band-reject (notch): blocks one band between two cut-offs

Draw it: root box "Signal filters", four leaf boxes below it, one per type.

- Cut-off frequency fc is the point where the output falls to 70.7 percent of the input amplitude (the -3 dB point).
- Low-pass is the usual choice before an ADC: it keeps the signal and removes noise above the signal band.

#### Differential amplifier (DA)

- **Two inputs, one output**: the output is proportional to the difference V2 - V1.
- **Common-mode rejection**: a voltage that appears equally on both inputs (noise, ground shift) is largely cancelled.
- **One op-amp and four matched resistors**: R1 = R3 and R2 = R4. Mismatch spoils the rejection.

> **Output:** $V_o = \frac{R_2}{R_1}\,(V_2 - V_1)$ with R1 = R3 and R2 = R4.

**Fig 3.12 Â· Differential amplifier: one op-amp, four matched resistors, output (R2/R1)(V2 - V1)**

Diagram labels: R1 | V1 | - | + | Vo | R2 | R3 | V2 | R4 | Matched pairs: R1 = R3, R2 = R4

Draw it: op-amp triangle; V1 to the minus input through R1; V2 to the plus input through R3; feedback R2 from output to minus input; R4 from plus input to ground; write R1 = R3 and R2 = R4.

- **CMRR** (common-mode rejection ratio) = $\frac{A_d}{A_c}$, where Ad is the differential gain and Ac the common-mode gain.
- In decibels: $20\log_{10}\frac{A_d}{A_c}$ dB. A larger value means better rejection.
- **Limits**: the input resistors load the sensor (low input impedance), and any mismatch lowers CMRR.

> **Example**

> R1 = R3 = 10 kÎ©, R2 = R4 = 100 kÎ©, V1 = 1.00 V, V2 = 1.25 V.

> Gain $\frac{R_2}{R_1} = \frac{100}{10} = 10$, so $V_o = 10 \times (1.25 - 1.00) = 2.5$ V.

> Ad = 10 (the gain R2/R1 = 10) and Ac = 0.01 give CMRR $= \frac{10}{0.01} = 1000$.

> In decibels: $20\log_{10}(1000) = 60$ dB.

> Vo = 2.5 V; CMRR = 1000, which is 60 dB.

#### Instrumentation amplifier (IA)

- **Three op-amps**: two input buffers (A1, A2) joined by a gain resistor Rg, followed by a difference stage (A3).
- **High input impedance**: the inputs go straight into the plus pins of the first stage, so the sensor is not loaded.
- **One resistor sets the gain**: Rg alone changes the gain. R1, R2 and R3 stay fixed, so matching is not disturbed.
- **High CMRR**: used for weak signals from bridges and thermocouples.

> **Output:** $V_o = \left(1 + \frac{2R_1}{R_g}\right)\frac{R_3}{R_2}\,(V_2 - V_1)$

**Fig 3.13 Â· Three-op-amp instrumentation amplifier: stage 1 sets the gain with Rg, stage 2 is a difference amplifier**

Diagram labels: + | - | V1 | V2 | Rg | R1 | R2 | R3 | Vo | Stage 1: 1 + 2R1/Rg | Stage 2: R3/R2

Draw it: two input triangles with Rg joining their minus inputs, a third triangle on the right; R2 inputs and R3 feedback in stage 2; label stage 1 and stage 2.

> **Example**

> Rg = 1 kÎ©, R1 = 12 kÎ©, R2 = 10 kÎ©, R3 = 100 kÎ©.

> Stage 1 gain: $1 + \frac{2 \times 12}{1} = 25$.

> Stage 2 gain: $\frac{R_3}{R_2} = \frac{100}{10} = 10$.

> Total gain: $25 \times 10 = 250$.

> Bridge output 20 mV: $V_o = 250 \times 0.020 = 5.0$ V, the full 0 to 5 V range of the ADC.

> Change only Rg to 2 kÎ©: stage 1 gain $1 + \frac{24}{2} = 13$, total gain 130.

> Gain 250 with Rg = 1 kÎ©; output 5.0 V for a 20 mV input.

| Point | Differential amplifier | Instrumentation amplifier |
|---|---|---|
| Op-amps | 1 | 3 |
| Input impedance | Low (input resistors load the source) | High (inputs go to the plus pins) |
| Gain set by | R2/R1, matched pairs must change together | One resistor Rg |
| CMRR | Depends on resistor matching | High |
| Typical use | Differential signal from a low-impedance source | Weak sensor signals: bridge, thermocouple |

> **Mnemonic** DA = 1 op-amp, 4 matched resistors. IA = 3 op-amps, 1 gain resistor (Rg). "One for DA, three for IA."

> **Common mistake:** writing the DA output as V1 - V2, or taking the gain as R3/R1. The output is (R2/R1)(V2 - V1): gain is R2 over R1 and the difference is V2 minus V1.

> **Quick recall** Conditioning = amplify, filter, linearise, isolate, excite. DA: one op-amp, four matched resistors, low input impedance. IA: three op-amps, high input impedance, gain set by Rg.

### 3.8 Signal converters: ADC

An ADC turns a voltage into a number. Resolution is how many steps the input range is split into. (voltage ko number mein badalna)

> **Definition:** An **analog-to-digital converter (ADC)** takes a continuous voltage, **samples** it at regular instants, **quantizes** each sample to the nearest of 2^n levels, and **encodes** the level as an n-bit binary code.

**Fig 3.14 Â· Sampling and quantization: a 3-bit ADC (8 levels) on a 0 to 5 V sine; each step is one LSB = 0.625 V**

Diagram labels: 5 V | 0 V | time | dashed: analog input solid: 3-bit output | LSB = 0.625 V

Draw it: axes first; dashed sine curve from 2.5 V centre to 0.1 V and 4.9 V peaks; then the solid staircase, flat across each sample, jumping to the nearest level.

#### Three steps: sampling, quantization, encoding

1. **Sampling**: read the input at instants spaced 1/fs apart. fs is the sampling rate in samples per second (Hz).
2. **Quantization**: round each sample to the nearest of 2^n levels. The difference is the quantization error.
3. **Encoding**: write the level number in binary using n bits.
- **Resolution**: n bits give 2^n levels. 8-bit gives 256, 10-bit gives 1024, 12-bit gives 4096.
- **LSB** (least significant bit, one step): LSB = V_FS / 2^n, where V_FS is the full-scale range.
- **Quantization error**: at most Â±Â½ LSB when the ADC rounds to the nearest level.
- **Sampling theorem**: fs â‰¥ 2 f_max. Below this rate a false, lower frequency appears in the samples (aliasing). Designers usually sample several times above 2 f_max; that margin is a design choice, not part of the theorem.
- **Multiplexed ADC**: one ADC shared by many channels through a multiplexer (see the last heading of this topic).

> **Example: 10-bit ADC on 0 to 5 V**

> Levels = 2^10 = 1024.

> LSB = 5 V / 1024 = 4.8828 mV.

> Maximum quantization error = Â±Â½ LSB = Â±2.44 mV.

> Input 3.3 V: code = round(3.3 V / 4.8828 mV) = round(675.84) = 676.

> 676 in binary = 1010100100.

> Quantized voltage = 676 Ã— 4.8828 mV = 3.3008 V. Error = 3.3000 - 3.3008 = -0.78 mV, inside Â±2.44 mV.

> Code 676 (1010100100); LSB 4.8828 mV; error -0.78 mV (rounded to 2 decimals).

> **Example: sampling a 1 kHz tone**

> Minimum rate = 2 Ã— 1 kHz = 2 kHz (sampling theorem).

> Chosen rate fs = 10 kHz gives 10 samples per cycle, one sample every 100 Âµs.

> fs = 10 kHz is five times the minimum of 2 kHz.

#### Flash ADC (parallel)

- Input is compared with 2^n - 1 reference levels at the same time.
- 3-bit flash needs 7 comparators; 8-bit flash needs 255.
- Fastest type (one comparison step), but the hardware and power grow quickly with n.

**Fig 3.15 Â· Flash ADC: all comparators work in parallel, then an encoder gives the binary code**

Diagram labels: Analog input Vin | Resistor ladder gives 2^n - 1 reference levels | 2^n - 1 comparators compare all at once | Priority encoder | n-bit binary output

Draw it: input at top, reference ladder and comparator bank as one box, encoder box, binary output at bottom.

#### Successive approximation (SAR)

- A binary search: the SAR sets one bit at a time, starting from the MSB (most significant bit).
- Each trial value from the DAC is compared with Vin; the bit is kept if the trial is less than or equal to Vin, otherwise cleared.
- Takes n clock cycles per conversion. Uses one comparator, one DAC and a SAR register. Common in data acquisition.

**Fig 3.16 Â· Successive approximation ADC: the DAC output is compared with Vin, one bit at a time**

Diagram labels: Vin | comparator | + | - | SAR logic | SAR register | DAC | n-bit output code

Draw it: comparator triangle at top left; DAC box bottom left; SAR register and SAR logic on the right; arrows: comparator to logic, logic to register, register to DAC, DAC back to comparator.

> **Example: 4-bit SAR, Vfs = 5 V, Vin = 3.3 V**

> Bit weights for 5 V: 2.5 V, 1.25 V, 0.625 V, 0.3125 V (MSB first).

| Step | Code tried | Trial voltage | Trial at most Vin? | Bit kept |
|---|---|---|---|---|
| 1 | 1000 | 2.5000 V | yes | 1 |
| 2 | 1100 | 3.7500 V | no | 0 |
| 3 | 1010 | 3.1250 V | yes | 1 |
| 4 | 1011 | 3.4375 V | no | 0 |

> Output 1010 = 10, which is 3.125 V. Four clock cycles for a 4-bit conversion.

#### Dual-slope (integrating) ADC

- Phase 1: the input is integrated for a fixed time t1.
- Phase 2: a reference of opposite polarity is integrated until the integrator output returns to zero. The time t2 is counted.
- Slow, because it has two phases. Integration averages out noise: if t1 is a whole number of 20 ms periods (one cycle of 50 Hz mains), mains hum is rejected.

> **Result:** $V_{in} = V_{ref}\,\frac{t_2}{t_1}$

**Fig 3.17 Â· Dual-slope ADC: the integrator output rises for the fixed time t1, then falls until it reaches zero after t2**

Diagram labels: output | phase 1: input, time t1 = 1000 counts | phase 2: reference, t2 = 360 | peak

Draw it: time axis; one rising ramp to a peak; then a falling ramp to zero; mark t1 under the first ramp and t2 under the second.

> **Example**

> Vref = 2.5 V, t1 = 1000 clock counts, t2 = 360 clock counts measured.

> Vin = Vref Ã— t2/t1 = 2.5 Ã— 360/1000 = 0.9 V.

> Vin = 0.9 V.

#### Counter (ramp) ADC

- A counter drives a DAC. The count rises by one each clock cycle until the DAC output reaches Vin; the count is the output code.
- Simple and cheap, but slow: up to 2^n - 1 clock cycles per conversion.

**Fig 3.18 Â· Counter ADC: increase and compare repeat until the DAC output reaches Vin**

Diagram labels: Start | Reset counter to 0 | Increase counter by 1 (repeat the compare) | DAC output at least Vin? | Stop: count = digital output

Draw it: oval Start, four process or decision boxes top to bottom, oval Stop; draw a loop arrow from the decision "No" back to the increase box.

> **Example: 8-bit counter ADC, Vfs = 5 V, Vin = 3.3 V**

> LSB = 5 V / 256 = 19.53 mV.

> Count 168: DAC = 168 Ã— 19.53 mV = 3.2813 V, less than 3.3 V, so continue.

> Count 169: DAC = 169 Ã— 19.53 mV = 3.3008 V, at least 3.3 V, so stop.

> Output 169 (10101001). Worst case is 255 clock cycles.

#### Comparison of the four ADC types

| Type | Method | Clock cycles per conversion | Speed | Hardware | Typical use |
|---|---|---|---|---|---|
| Flash | All comparators at once | About 1 | Fastest | 2^n - 1 comparators | Very high-speed sampling |
| SAR | Binary search with a DAC | n | Medium to fast | One comparator, DAC, register | General data acquisition |
| Dual-slope | Integrate, then de-integrate | Two phases, count depends on input | Slow | Integrator, counter | Digital multimeters, noisy places |
| Counter (ramp) | Count until DAC matches Vin | Up to 2^n - 1 | Slow | Counter, DAC, comparator | Simple low-cost systems |

#### DAC in brief

- A DAC turns a digital code D into a voltage: $V_{out} = V_{ref}\,\frac{D}{2^n}$ (unipolar form).
- Used for control outputs such as set-points and actuator drive, and inside SAR and counter ADCs.

#### Multiplexed ADC

- A multiplexer connects one of many analog inputs to the single ADC at a time. One ADC then serves N channels, which is cheaper than one ADC per channel.
- The class notes give two options: a single converter per channel, or one multiplexed ADC shared by several channels (the notes say both are used).
- The notes' analog block diagram feeds the multiplexer output to three devices: visual display, graphic recorder and magnetic recorder. The digital recorder is the last block of the digital chain, not a fourth multiplexer output.
- Cost: the channels are sampled one after another. With R conversions per second and N channels, each channel gets R/N samples per second.
- Example (assumed rate): 100,000 conversions per second shared by 8 channels gives 12,500 samples per second per channel.
- Chain in the class notes (digital DAS): transducer, signal conditioner, multiplexer, signal converter, A/D converter, digital recorder. A programmer sends timing to the multiplexer, converter and ADC.

> **Mnemonic F-S-D-C**: Flash (all at once, 2^n - 1 comparators), SAR (Steps: n trials), Dual slope (two slopes), Counter (Count up to 2^n - 1).

> **Common mistake:** the class notes say the multiplexer "acts as a parallel to serial converter". That wording is loose. A multiplexer is a many-to-one selector: it selects one channel at a time and does not convert analog to digital. Write it as: many inputs, one output, one selected at a time.

> **Quick recall** Levels = 2^n; LSB = V_FS / 2^n; error at most Â±Â½ LSB; fs â‰¥ 2 f_max. SAR takes n steps; flash uses 2^n - 1 comparators; counter takes up to 2^n - 1 cycles.

### 3.9 Sample and hold

The ADC needs a steady voltage while it converts. A sample-and-hold freezes the input for that time. (conversion ke time input ko sthir rakhna)

> **Definition:** A **sample-and-hold (S/H)** circuit **samples** the analog input (switch closed, the hold capacitor follows the input), then **holds** the captured voltage (switch open) while the ADC converts.

**Fig 3.19 Â· Sample-and-hold: input buffer, switch, hold capacitor, output buffer. Switch closed = sample; switch open = hold**

Diagram labels: Vin | buffer | switch | sample / hold | C (hold) | Vout

Draw it: Vin into a buffer triangle, then a switch box, a node with a capacitor (two plates) to ground, then a second buffer triangle and Vout. Label the switch "sample / hold".

#### Why it is needed

- A successive-approximation ADC takes several clock cycles. If the input moves during that time, the result is wrong.
- Example: a 1 kHz sine of 5 V peak has a maximum slope of 2Ï€fA = 2Ï€ Ã— 1000 Ã— 5 = 31,416 V/s.
- In 12 Âµs (12 cycles of a 1 MHz clock) the input changes by 31,416 Ã— 12 Ã— 10â»â¶ = 0.377 V, which is about 309 LSB of a 12-bit, 5 V ADC.

**Fig 3.20 Â· S/H output follows the input while sampling and stays flat while holding**

Diagram labels: 5 V | 0 V | time | dashed: input solid: S/H output (droop exaggerated)

Draw it: dashed sine; the solid line follows the sine in a short track part at each sample instant, then runs flat (a hold step) until the next sample.

#### Terms to define

- **Acquisition time**: the time the capacitor needs to charge to the new input value within the required accuracy (Â½ LSB).
- **Aperture time**: the delay between the hold command and the switch actually opening. Its variation is the aperture jitter.
- **Droop rate**: the slow fall of the held voltage, caused by leakage current. $\frac{dV}{dt} = \frac{I_{leak}}{C}$
- **Hold step (pedestal)**: a small jump in the output when the switch opens, because of the charge the switch injects.
- **Feedthrough**: a part of the changing input leaks through the switch capacitance to the output while the circuit is in hold.

> **Example: droop check for a 12-bit, 5 V ADC**

> C = 0.1 ÂµF, I_leak = 2 nA: dV/dt = 2 Ã— 10â»â¹ / (0.1 Ã— 10â»â¶) = 0.02 V/s = 20 mV/s.

> Droop during a 10 ms hold = 20 mV/s Ã— 0.010 s = 0.2 mV.

> LSB = 5 V / 4096 = 1.2207 mV, so Â½ LSB = 0.6104 mV. Droop 0.2 mV is below Â½ LSB, so it is acceptable.

> Longest hold that keeps droop within Â½ LSB: t = (Â½ LSB) Ã— C / I_leak = 0.6104 mV Ã— 0.1 ÂµF / 2 nA = 30.5 ms.

> Conversion takes 12 cycles Ã— 1 Âµs = 12 Âµs, much less than 30.5 ms.

> With I_leak = 10 nA the droop in 10 ms is 1.0 mV, which is above Â½ LSB, so the error would be larger than the quantization error.

> With 2 nA leakage the hold is good. With 10 nA it is not.

| Point | Without S/H | With S/H |
|---|---|---|
| Input during conversion | Keeps changing | Held constant |
| Error for a fast sine | Large, input moves during conversion | Only droop and hold step |
| Extra parts | None | Switch, hold capacitor, two buffers |
| Output during conversion | Follows input | Flat |

> **Mnemonic A-A-D-P-F**: Acquisition, Aperture, Droop, Pedestal (hold step), Feedthrough.

> **Common mistake:** droop and hold step are different. Droop is a slow fall during the hold, caused by leakage. The hold step is an instant jump when the switch opens.

> **Quick recall** Track (sample), then hold, then convert. Droop = I_leak / C. Keep the droop during conversion below Â½ LSB.

### 3.10 Designing a pressure measurement system using DAS

A pressure reading is a chain: diaphragm strain, then millivolts from a bridge, then gain, then an ADC code, then bar on the screen. (strain se mV, mV se gain, gain se code, code se bar)

> **Definition:** A **pressure measurement DAS** uses a pressure sensor to turn pressure into a small voltage, conditions that voltage (bridge, instrumentation amplifier, filter), digitises it (sample-and-hold and ADC), and lets a processor convert the code to pressure, then display and log it.

#### Step 1: choose the sensor

- **Strain-gauge diaphragm (metal foil)**: gauges bonded to a diaphragm. Pressure bends the diaphragm, the gauges strain, and their resistance changes. Gauge factor about 2 for metal foil.
- **Piezoresistive (semiconductor) gauges**: diffused into a silicon diaphragm. Much larger gauge factor than metal foil (the exact value depends on the device), but more temperature-sensitive, so it needs compensation.
- Choose by pressure range, accuracy, temperature range, size and cost.

#### Step 2: the bridge

- A full bridge uses four active gauges, one in each arm. Gauges on one diagonal stretch together; gauges on the other diagonal compress together.
- Output: $V_o = V_{ex} \cdot GF \cdot \varepsilon$ for a full bridge, which is four times the quarter-bridge output $\frac{V_{ex}}{4} GF \varepsilon$.

**Fig 3.21 Â· Full bridge: G1 and G3 on one diagonal, G2 and G4 on the other; Vo = Vex Ã— GF Ã— strain**

Diagram labels: G1 | G2 | G3 | G4 | Vo+ | Vo- | +Vex | 0 V

Draw it: a diamond with corners top (+Vex), right (Vo+), bottom (0 V), left (Vo-); put one resistor box on each side; label G1 top-right, G2 bottom-right, G3 bottom-left, G4 top-left.

#### Step 3: the complete chain

**Fig 3.22 Â· Pressure DAS: sensor, conditioning, digitising, processing**

Diagram labels: Pressure | Diaphragm with strain gauges (strain, change in R) | Full bridge: mV output, Vex = 5 V | Instrumentation amplifier: gain 250 | Low-pass filter (anti-alias) | Sample-and-hold and 12-bit ADC | Processor: code to bar, display, log

Draw it: pressure input oval, seven boxes top to bottom with arrows; shade the processor box.

#### Step 4: design numbers

- **Assumed specification** (for this exercise only): range 0 to 10 bar, full-scale strain 2000 ÂµÎµ, gauge factor 2, excitation Vex = 5 V.
- **Bridge output at full scale**: 5 Ã— 2 Ã— 0.002 = 0.020 V = 20 mV.
- **Gain needed**: 5 V / 20 mV = 250.
- **Amplifier resistors**: Rg = 1 kÎ©, R1 = 12 kÎ©, R2 = 10 kÎ©, R3 = 100 kÎ©. Gain = (1 + 2 Ã— 12 / 1) Ã— (100 / 10) = 25 Ã— 10 = 250.
- **Sampling**: pressure assumed to change up to 20 Hz, so fs â‰¥ 40 Hz. Choose 200 Hz. The anti-alias filter cut-off sits above 20 Hz and well below fs/2 = 100 Hz.

> **Example: 12-bit ADC, 0 to 5 V, 10 bar full scale**

> LSB = 5 V / 4096 = 1.2207 mV.

> Pressure per LSB = 10 bar / 4096 = 0.00244 bar = 2.44 mbar.

> Bridge output = 2 mV per bar Ã— pressure. Output after gain = 250 Ã— bridge output. Code = round(output / LSB).

| Pressure | Bridge output | Amplifier output | ADC code | Code back to bar (code Ã— 10 / 4096) |
|---|---|---|---|---|
| 3 bar | 6 mV | 1.500 V | 1229 | 3.000 bar |
| 5 bar | 10 mV | 2.500 V | 2048 | 5.000 bar |
| 8 bar | 16 mV | 4.000 V | 3277 | 8.000 bar |

> Processor rule: pressure (bar) = code Ã— 10 / 4096.

> **Common mistake:** a 12-bit ADC has codes 0 to 4095, so 10 bar (code 4096) is outside the converter. Treat the top of the range as code 4095, or scale the range to 9.99 bar.

- **Calibration**: the processor applies an offset and a gain correction (from a known-pressure test) before showing bar.
- **Logging**: each code is stored with a time stamp, so the record can be checked later.

> **Quick recall** Strain gauges on a diaphragm, full bridge (20 mV at full scale), instrumentation amplifier (gain 250, 5 V), low-pass filter, S/H and 12-bit ADC, processor: bar = code Ã— 10 / 4096.

### 3.11 Designing a temperature measurement system using DAS

Temperature sensors give very different signals: microvolts, millivolts, ohms or a ready voltage. The conditioning changes with the sensor. (har sensor ka output alag hai)

> **Definition:** A temperature DAS converts temperature into an electrical signal with a sensor, conditions it (bridge, amplifier, cold-junction compensation or linearisation, filter), digitises it with a sample-and-hold and ADC, and lets a processor convert the code to Â°C for display and logging.

#### Step 1: choose the sensor

| Sensor | Electrical output | Linearity | Conditioning needed | Typical use |
|---|---|---|---|---|
| Thermocouple | Voltage, about 41 ÂµV/Â°C for type K near room temperature | Non-linear | Amplifier, cold-junction compensation, linearisation | Wide temperature range, furnaces, engines |
| RTD (Pt100) | Resistance: 100 Î© at 0 Â°C, Î± = 0.00385 /Â°C | Close to linear over a moderate range | Bridge or current excitation, IA, lead compensation | Accurate lab and process measurement |
| Thermistor (NTC) | Resistance, falls sharply as temperature rises | Strongly non-linear | Bridge, linearisation | Narrow to moderate range, high sensitivity |
| LM35 | Voltage, 10 mV per Â°C | Linear | Amplifier or direct to ADC, no cold junction | Simple low-cost monitoring, limited range |

> **Mnemonic T-R-T-L**: Thermocouple (microvolts, needs cold junction), RTD (ohms, linear-ish), Thermistor (ohms, steep, non-linear), LM35 (10 mV per Â°C).

#### Step 2: the chain

**Fig 3.23 Â· Temperature DAS chain: sensor, conditioning, digitising, processing**

Diagram labels: Temperature | Sensor (TC, RTD, thermistor or LM35) | Bridge (RTD) or cold-junction sensor (TC) | Instrumentation amplifier | Linearise (table or formula), filter | ADC (10 or 12 bit) | Processor: counts to Â°C, display, log

Draw it: temperature oval, six boxes top to bottom with arrows; the TC branch goes through a cold-junction sensor box.

#### Cold-junction compensation (thermocouple)

- A thermocouple gives a voltage that depends on the difference between the hot junction (measured) and the cold (reference) junction.
- Measure the cold-junction temperature with a separate sensor (for example an IC sensor), convert it to an equivalent voltage, and add it to the thermocouple voltage.
- Without compensation: a cold junction at 25 Â°C makes the reading about 25 Â°C too low. Check: 25 Â°C Ã— 41 ÂµV/Â°C = 1.03 mV, which the system reads as 25 Â°C of temperature.

#### Step 3: the design examples

> **Example 1: Pt100 at 100 Â°C**

> R_T = R_0 (1 + Î±T) = 100 Ã— (1 + 0.00385 Ã— 100).

> R_T = 100 Ã— 1.385 = 138.5 Î©.

> Near 0 Â°C the change is 0.385 Î© per Â°C, so the bridge and amplifier must resolve small resistance changes.

> Pt100 = 138.5 Î© at 100 Â°C (50 Â°C gives 119.25 Î©).

> **Example 2: LM35 at 25 Â°C and 100 Â°C, 10-bit ADC on 0 to 5 V**

> LSB = 5 V / 1024 = 4.8828 mV. One LSB = 4.8828 mV / 10 mV per Â°C = 0.4883 Â°C.

> At 25 Â°C: output = 10 mV Ã— 25 = 250 mV. Code = round(250 / 4.8828) = round(51.2) = 51.

> Back-calculation: 51 Ã— 4.8828 mV = 249.02 mV, which the processor reads as 249.02 / 10 = 24.90 Â°C.

> At 100 Â°C: output = 1000 mV. Code = round(1000 / 4.8828) = round(204.8) = 205. Reading: 205 Ã— 4.8828 / 10 = 100.10 Â°C.

> Codes 51 (25 Â°C, reads 24.90 Â°C) and 205 (100 Â°C, reads 100.10 Â°C). Rule: Â°C = code Ã— 0.4883.

- **Sensor selection** also depends on response time, accuracy, cost, the environment and the size of the sensor.
- **Processor**: stores the conversion (for example a table for the thermistor) and corrects the reading before display.

> **Common mistake:** reading the LM35 output as a temperature. The output is a voltage (10 mV per Â°C). The processor must scale it to Â°C; the ADC only gives counts.

> **Quick recall** TC: microvolts plus cold-junction compensation. RTD: R = R0(1 + Î±T), Pt100 gives 138.5 Î© at 100 Â°C. LM35: 10 mV per Â°C. Always convert counts to Â°C in the processor.

### 3.12 Data logger

A data logger is a DAS that runs on its own. It records on a timer and you collect the file later. (akela chalta hai, time par record karta hai, file baad mein nikalte hain)

> **Definition:** A **data logger** is a stand-alone, usually battery-powered data acquisition device. It measures one or more sensor channels at set intervals, time-stamps each reading and stores it in internal memory for later download and analysis.

**Fig 3.24 Â· Data logger blocks: the data path (top row) and the support blocks (below)**

Diagram labels: Sensors | channels | Signal conditioning | amplify, filter | MUX + ADC | one channel at a time | Microprocessor | time stamp, record | Memory | internal store | Real-time clock | gives the time stamp for each record | Battery and power | runs the logger without mains | Communication | USB, serial or network download | Display (optional) | shows the latest reading

Draw it: five boxes in a row with arrows (sensors to memory); below it four cards, each joined to the microprocessor box above.

#### Working steps

**Fig 3.25 Â· Working cycle of a data logger, repeated at each sampling interval**

Diagram labels: Clock signal at each sampling interval | Multiplexer selects channel 1; conditioning; ADC converts | Repeat for each channel in turn | Microprocessor adds time stamp and channel number | Record written to memory | Sleep until next interval, then repeat

Draw it: oval at the top, five process boxes, oval at the bottom; write "repeat" beside the arrow back to the top.

- **Channels**: the number of sensor inputs. The multiplexer and one ADC serve them in turn.
- **Sampling interval**: the time between two records, set by the real-time clock (for example every 60 s).
- **Storage**: records = memory size / bytes per record. The memory limits how long data can be kept before download.
- **Power**: battery operation lets the device stand alone in the field. Between records the processor can sleep to save power.
- **Communication**: data is downloaded by USB, serial or network, then exported (for example to CSV) for analysis.

> **Example: how long a 1 MB memory lasts (assumed record layout)**

> Record = 4 channels Ã— 2 bytes + 4-byte time stamp = 12 bytes.

> Records per day at one record per 60 s = 24 Ã— 60 = 1440. Bytes per day = 1440 Ã— 12 = 17,280 bytes (about 17.3 kB).

> Records in 1 MB (1,048,576 bytes) = 1,048,576 / 12 = 87,381 (rounded down).

> Days = 87,381 / 1440 = 60.7 days.

> About 60 days of data before the memory is full, with this layout.

#### Data logger and DAS compared

| Point | DAS (computer-based) | Data logger |
|---|---|---|
| Operation | Usually connected to a computer | Stand-alone, runs without a PC |
| Display and analysis | Real-time display and analysis on the PC | Little or no real-time display; analysis after download |
| Storage | Hard disk or large storage on the PC | Internal memory, limited in size |
| Power | Mains, with the computer | Battery, portable |
| Processing | Full PC software | Small microprocessor with basic functions |
| Typical use | Lab tests and process monitoring with an operator | Long-term or remote monitoring |

- Applications of data loggers: weather stations, cold-chain monitoring (temperature of stored food or medicine), industrial and laboratory monitoring over long periods.

> **Mnemonic C-I-S-B-D**: Channels, Interval, Storage, Battery, Download.

> **Common mistake:** a data logger is not just a memory card. It has its own sensor inputs, conditioning, ADC and clock, so it digitises the signal itself.

> **Quick recall** Logger = sensors, conditioning, MUX, ADC, microprocessor, memory, real-time clock, battery, communication. It records on a timer; a DAS is usually tied to a PC for real-time work.

### 3.13 Short answers (1.5 marks)

- **1. What is real-time data acquisition?**: Collecting and processing sensor data within a fixed deadline, so the result is available while the process is still running. Hard real time: a missed deadline is a failure. Soft real time: a late result is tolerated.

- **2. Define data sampling rate.**: The number of samples the ADC takes per second, written $f_s$ (in S/s or Hz). It must satisfy $f_s \ge 2 f_{max}$. It is not the resolution, which is the number of bits.

- **3. What is a transducer?**: A device that converts one form of energy into another, usually an electrical signal, so that a measurand such as temperature or force can be measured.

- **4. Active and passive transducers, with one example each.**: Active: generates its own output with no external supply (thermocouple, Seebeck emf). Passive: needs an external excitation and its property changes (RTD, resistance rises with temperature).

- **5. Name the static characteristics of a transducer.**: Accuracy, precision, sensitivity, linearity, resolution, hysteresis and drift. Range (span) is also a static term.

- **6. Differentiate accuracy and precision.**: Accuracy: closeness of the reading to the true value. Precision: closeness of repeated readings to each other. A precise instrument can be consistently wrong.

- **7. Name the five functional elements of an instrumentation system.**: Primary sensing element, variable conversion element, variable manipulation element, data transmission element, data presentation element.

- **8. What is a data acquisition system (DAS)?**: Hardware and software that measure physical phenomena with sensors, convert the signals to digital form, and store, display and analyse the data.

- **9. Differentiate single-channel and multi-channel DAS.**: Single-channel: one sensor, one conditioning path, one converter path; measures one quantity. Multi-channel: many sensors share an ADC through a multiplexer, or each has its own conditioner.

- **10. Differentiate analog and digital DAS.**: Analog DAS has no ADC; the conditioned signal goes to a display and recorders. Digital DAS converts with an ADC and stores, processes and transmits digital data.

- **11. What makes an instrument intelligent?**: A microprocessor that gives self-calibration, linearisation, auto-ranging, diagnostics and communication.

- **12. Role of the multiplexer in a DAS.**: It selects one of many channel inputs at a time and passes it on along one path, so one ADC can serve many channels. It switches only; it does not convert.

- **13. Define signal conditioning and list its tasks.**: Preparing the sensor output for digitising: amplification, filtering (low-pass, high-pass, band-pass, band-reject), isolation, linearisation and excitation.

- **14. Write the ADC resolution formula.**: LSB $= V_{FS} / 2^{n}$, where $V_{FS}$ is the full-scale range and $n$ the number of bits. Quantization error is $\pm \frac{1}{2}$ LSB for a rounding converter.

- **15. Define signal conditioning.**: Circuits between the transducer and the ADC that amplify, filter, linearise, isolate and excite the sensor signal so that it is a clean voltage the ADC can digitise.

- **16. List the four basic types of signal filter.**: Low-pass (passes below the cut-off, rolls off above), high-pass (passes above the cut-off), band-pass (passes one band between two cut-offs) and band-reject or notch (blocks one band between two cut-offs).

- **17. Differentiate between a differential amplifier and an instrumentation amplifier.**: The differential amplifier uses one op-amp and four matched resistors, with low input impedance. The instrumentation amplifier uses three op-amps, has high input impedance, and its gain is set by one resistor Rg.

- **18. Give the output of a differential amplifier.**: $V_o = \frac{R_2}{R_1}(V_2 - V_1)$ with R1 = R3 and R2 = R4. The output depends on the difference of the two inputs.

- **19. Give the gain of a three-op-amp instrumentation amplifier.**: $V_o = \left(1 + \frac{2R_1}{R_g}\right)\frac{R_3}{R_2}(V_2 - V_1)$. Changing Rg alone changes the gain.

- **20. What is CMRR and how is it given in decibels?**: Common-mode rejection ratio, the ratio of differential gain to common-mode gain, $\frac{A_d}{A_c}$. In decibels it is $20\log_{10}\frac{A_d}{A_c}$ dB; a larger value is better.

- **21. Define the resolution of an ADC in terms of the LSB.**: Resolution is the step size, LSB = V_FS / 2^n, where V_FS is the full-scale range and n the number of bits. An n-bit ADC has 2^n levels.

- **22. State the sampling theorem.**: The sampling rate must be at least twice the highest signal frequency: fs â‰¥ 2 f_max. Below this, aliasing creates a false lower-frequency signal in the samples.

- **23. Define sampling rate.**: The number of samples taken per second (Hz). The sampling interval is its reciprocal; for a 1 kHz tone sampled at 10 kHz, one sample is taken every 100 Âµs.

- **24. Explain the role of the multiplexer in a data acquisition system.**: It connects one of many analog inputs to the shared sample-and-hold and ADC at a time. One converter can then serve many channels, which reduces cost; each channel is sampled in turn.

- **25. What is a sample-and-hold and why is it needed?**: A circuit that samples the input and holds it constant on a capacitor while the ADC converts. Without it, a changing input would change during the conversion and cause an error.

- **26. Name the four types of ADC.**: Flash (all comparators at once, 2^n - 1 comparators), successive approximation (n trial steps with a DAC), dual-slope (integrate then de-integrate) and counter or ramp (count until the DAC matches the input).

- **27. Define a data logger.**: A stand-alone, usually battery-powered device that measures sensor channels at set intervals, time-stamps each reading and stores it in internal memory for later download.

- **28. Differentiate between a DAS and a data logger.**: A DAS is usually connected to a computer for real-time display and analysis. A data logger runs alone on battery, records on a timer into internal memory, and is downloaded later.

### 3.14 Long-answer frames (15 marks)

#### Q1. Explain the components of a data acquisition system with a suitable diagram. How are DAS different from data loggers?

1. Definition: a DAS measures physical phenomena with sensors, converts them to digital form, and stores, displays and analyses the data.
2. Transducer (sensor): converts the physical quantity (temperature, strain, displacement) into an electrical signal.
3. Signal conditioner: amplifies the weak signal, filters noise, isolates and linearises it, so it is ready to digitise.
4. Multiplexer: selects one channel at a time from many inputs, so one converter can serve several sensors.
5. Sample and hold, then ADC: the held voltage is converted into an n-bit code; sampling rate sets how often.
6. Computer with DAQ software: stores the codes, scales them into engineering units, and shows waveforms.
7. Draw Fig 3.5 (the digital DAS chain: transducer, conditioner, multiplexer, ADC, computer), with one label per box.
8. Example: 8 channels, each 1 000 samples per second and 12 bits, give 96 kbit/s, or 43.2 MB per hour.
9. Data logger: a stand-alone DAS with its own sensor inputs, memory and battery, that records readings over time with little or no computer attached.
10. Difference in brief: a DAS is usually a computer-based system for live display and analysis; a logger is a self-contained recorder for long unattended runs (full comparison in 3.12).
11. Conclusion: the chain is sensor, conditioning, multiplexing, conversion, then storage and analysis.
12. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-10 and the logger difference.

#### Q2. Differentiate between analog and digital data acquisition systems, with block diagrams.

1. Analog DAS: the signal stays continuous; there is no analog-to-digital converter.
2. Analog DAS blocks: transducer, signal conditioner, multiplexer, then visual display, graphic recorder and magnetic recorder.
3. Draw Fig 3.6 (analog DAS: multiplexer feeding three outputs).
4. Digital DAS: the signal is converted to numbers and kept as digital data.
5. Digital DAS blocks: transducer, signal conditioner, multiplexer, signal converter, A/D converter, display device, digital recorder, with a programmer that controls the multiplexer and the converters. The notes' diagram shows the signal converter block; the notes give no definition for it, so it is named here and not described.
6. Draw Fig 3.5 (digital DAS chain).
7. Operations of a digital DAS: acquisition of analog signals, conversion into digital data, processing of digital data.
8. Table: conversion (none or ADC), output (display and tape or files), processing (limited or by computer), copies (degrade or lossless).
9. Example: a paper chart recorder fed from a bridge amplifier is analog; a PC with a DAQ card is digital.
10. Conclusion: analog for simple display and recording; digital when the data must be stored, processed or transmitted.
11. If asked as 7.5 + 7.5: (a) = points 1-4 and the Fig 3.6 diagram, (b) = points 5-10.

#### Q3. Explain the functional elements of an instrumentation system with a suitable example.

1. Definition: an arrangement of elements that senses, converts, conditions, transmits and presents a physical quantity.
2. Primary sensing element: the first element, in contact with the measurand (here a Pt100 RTD).
3. Variable conversion element: turns the sensed change into a convenient form (a bridge turns resistance change into voltage).
4. Variable manipulation element: amplifies, filters, scales or linearises the signal.
5. Data transmission element: carries the signal by cable or bus.
6. Data presentation element: displays or records the result.
7. Draw Fig 3.3 (five boxes in a row, each named).
8. Example: at 100 Â°C, $R = 100 \times (1 + 0.00385 \times 100) = 138.5\ \Omega$; the bridge, amplifier, cable and display then give the reading 100 Â°C.
9. Mapping: the transducer is the sensing element; conditioning covers conversion and manipulation; processor, display and storage cover presentation.
10. Conclusion: the sensor only senses; the other four elements make the reading usable.
11. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-10.

#### Q4. Explain real-time data acquisition and its requirements.

1. Definition: collecting and processing sensor data within a fixed deadline, so the result is available during the process.
2. Hard real time: a missed deadline is a failure (for example, a ventilator alarm). Soft real time: a late result is tolerated (for example, a live chart).
3. Draw Fig 3.1 (the acquisition loop: tick, read, convert, process, output, log, wait).
4. Sampling rate: must satisfy $f_s \ge 2 f_{max}$ (sampling theorem).
5. Example: a signal with 2 kHz maximum needs at least 4 kS/s; 10 kS/s is chosen, so the sample period is $\frac{1}{10\,000} = 100\ \mu\text{s}$.
6. Latency: the delay from event to output must be small enough for the use.
7. Steady timing: the gap between samples must not vary, or frequencies come out wrong.
8. Buffering: samples wait in memory while the processor is busy.
9. Examples: a patient monitor, an industrial furnace loop, a weather station that displays live and logs data.
10. Real-time vs offline table: deadline, use of data, response, design concern.
11. Conclusion: real time means on time every time; a fast system that misses deadlines is not real time.
12. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-11.

#### Q5. Classify transducers with examples. Differentiate active and passive transducers.

1. Definition: a transducer converts one form of energy into another, usually electrical.
2. Draw Fig 3.2 (root Transducers, branches Active and Passive, examples under each).
3. Active transducers generate their own output with no external supply: thermocouple (Seebeck emf), piezoelectric element (charge), photovoltaic cell (voltage from light).
4. Passive transducers change an electrical property and need excitation: RTD, thermistor, strain gauge, LVDT (AC excitation), potentiometer.
5. Other classifications: analog or digital output; primary or secondary element; by measurand.
6. Static characteristics: accuracy, precision, sensitivity, linearity, resolution, hysteresis, drift.
7. Dynamic characteristic: response time.
8. Table: active versus passive, with principle and example for each.
9. Example: sensitivity 1.0 V over 100 Â°C is 10 mV/Â°C (illustrative numbers).
10. Selection: range, accuracy, response time, environment, output form, cost.
11. Conclusion: the transducer choice fixes the signal conditioning that follows.
12. If asked as 7.5 + 7.5: (a) = points 1-5 and the diagram, (b) = points 6-11.

#### Q6. Explain the blocks of a DAS in detail, with the ADC resolution for a 10-bit converter on 0 to 5 V.

1. Transducer: converts the measurand to a small electrical signal.
2. Signal conditioner: amplification, filtering (four basic filters), isolation, linearisation, excitation.
3. Draw Fig 3.7 (transducer and conditioner, with labels for the signal at each step).
4. Multiplexer: selects one channel at a time; it does not convert.
5. Sample and hold: freezes the level during conversion.
6. ADC: $\text{LSB} = \frac{V_{FS}}{2^{n}} = \frac{5}{1024} = 4.883\ \text{mV}$; rounding error $\pm 2.441\ \text{mV}$.
7. Draw Fig 3.8 (multiplexer, sample and hold, ADC, digital code).
8. Sampling example: 100 kS/s shared by 8 channels gives 12.5 kS/s per channel, one sample every 80 Âµs.
9. Processor, storage and display: scaling and analysis; SSD or HDD; Y/T waveforms, bar graphs, FFT.
10. DAC: returns a digital control value to an analog output for a valve or motor; draw Fig 3.9 with it.
11. Conclusion: each block changes the signal in one defined way.
12. If asked as 7.5 + 7.5: (a) = points 1-6 with Fig 3.7 and 3.8, (b) = points 7-11 with Fig 3.9.

#### Q7. Write a short note on signal conditioning.

1. Definition: signal conditioning prepares the output of an analog sensor so that it can be sampled digitally.
2. Why needed: sensor outputs are weak, noisy and non-linear; the converter needs a clean signal at a nominal level.
3. Draw Fig 3.7 (transducer then conditioner, labelled signal steps).
4. Amplification: raises a few millivolts to a nominal range such as 0 to 5 V.
5. Filtering: noise comes from electromagnetic fields and voltage potentials; the four filters are low-pass, high-pass, band-pass and band-reject.
6. Isolation: separates the sensor circuit electrically, for safety and to break ground loops.
7. Linearisation: corrects non-linear sensors such as thermocouples.
8. Excitation: supplies a bridge or RTD.
9. Each sensor type needs its own conditioner, designed to match it.
10. Effect on the digital result: a clean, scaled signal gives a correct code.
11. Conclusion: conditioning is the bridge between the sensor and the ADC.
12. If asked as 7.5 + 7.5: (a) = points 1-4 and Fig 3.7, (b) = points 5-10.

#### Q8. Write short notes on signal conditioning. (Past paper May 2025, Q7(c))

1. Define: circuits between the transducer and the ADC that amplify, filter, linearise, isolate and excite the signal.
2. Why needed: sensor output is a few mV, noisy and often non-linear; the ADC needs volts inside its range.
3. Draw Fig 3.10 (sensor, amplify, filter, linearise and isolate, ADC) as five boxes with arrows.
4. Amplification: raises the signal to a usable level, for example 20 mV to 5 V with a gain of 250.
5. Filtering: removes electrical noise; mains hum at 50 Hz is the usual case in India.
6. Draw Fig 3.11 (the tree of the four filter types): low-pass, high-pass, band-pass, band-reject; cut-off is the 70.7 percent point.
7. Linearisation: corrects the non-linear output of a thermocouple or thermistor.
8. Isolation: separates the sensor from the computer; protects it and breaks ground loops.
9. Excitation and scaling: a stable supply for passive sensors (bridge, RTD) and scaling to the ADC input range.
10. Amplifier circuits: differential amplifier (one op-amp, gain R2/R1) and instrumentation amplifier (three op-amps, gain set by Rg); see the next frame.
11. Conclusion: the conditioner makes the sensor signal clean, scaled and linear so that the ADC can digitise it.
12. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.10 and Fig 3.11, (b) = points 6-10 and the conclusion.

#### Q9. Differentiate between a differential amplifier and an instrumentation amplifier. Derive the output of each.

1. Define the differential amplifier: its output is proportional to the difference V2 minus V1, and it rejects a voltage common to both inputs.
2. Draw Fig 3.12: one op-amp, inputs through R1 and R3, feedback R2, R4 to ground, with R1 = R3 and R2 = R4.
3. Apply the ideal op-amp rules (no current into the inputs, the two inputs at the same voltage) to get Vo = (R2/R1)(V2 - V1).
4. Define CMRR = Ad/Ac; in decibels 20 log10(Ad/Ac). Example: Ad = 10 (the gain R2/R1), Ac = 0.01 gives CMRR 1000, which is 60 dB.
5. Limitations of the differential amplifier: low input impedance (the resistors load the sensor), and gain depends on matched resistors.
6. Define the instrumentation amplifier: three op-amps, high input impedance, high CMRR.
7. Draw Fig 3.13: two input stages joined by Rg, followed by a difference stage A3.
8. State the IA gain: Vo = (1 + 2R1/Rg)(R3/R2)(V2 - V1). Rg alone changes the gain.
9. Worked example: Rg = 1 kÎ©, R1 = 12 kÎ©, R2 = 10 kÎ©, R3 = 100 kÎ© gives 25 Ã— 10 = 250; a 20 mV input gives 5.0 V.
10. Table: op-amps (1 or 3), input impedance (low or high), gain set by (R2/R1 or Rg), CMRR, typical use (low-impedance differential signal or bridge and thermocouple).
11. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.12, (b) = points 6-11 with Fig 3.13 and the table.

#### Q10. Explain sampling, quantization and encoding in an ADC. A 10-bit ADC works on 0 to 5 V; find its LSB and the error for an input of 3.3 V.

1. Define the ADC: converts a continuous voltage into an n-bit binary number.
2. Sampling: read the input at intervals 1/fs; fs in samples per second.
3. Sampling theorem: fs at least 2 fmax; below this aliasing occurs.
4. Quantization: round each sample to the nearest of 2^n levels; error at most Â±Â½ LSB.
5. Draw Fig 3.14: dashed sine and the solid staircase on the same axes, with the LSB marked.
6. Encoding: write the level number in n-bit binary.
7. Resolution: 10 bits give 1024 levels; LSB = 5 V / 1024 = 4.8828 mV; maximum error Â±2.44 mV.
8. Input 3.3 V: code = round(675.84) = 676 = 1010100100; quantized voltage 3.3008 V; error -0.78 mV.
9. Multiplexed ADC: one ADC serves N channels, so each channel gets R/N samples per second.
10. Conclusion: the ADC resolution sets the smallest voltage it can distinguish.
11. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.14, (b) = points 6-10 with the worked numbers.

#### Q11. Explain the working of flash, successive approximation, dual-slope and counter ADCs with diagrams. Compare them.

1. Common idea: each converter turns the input into a binary code; they differ in how many steps and how long they take.
2. Flash: all 2^n - 1 comparators work at once, then a priority encoder gives the code. Draw Fig 3.15. Fastest; 3-bit needs 7 comparators, 8-bit needs 255.
3. Successive approximation: a binary search, one bit at a time from the MSB, DAC output compared with Vin. Draw Fig 3.16 (comparator, SAR logic, SAR register, DAC).
4. SAR example: 4-bit, Vfs = 5 V, Vin = 3.3 V: trials 2.5 (keep 1), 3.75 (clear), 3.125 (keep), 3.4375 (clear); code 1010 = 3.125 V in four clock cycles.
5. Dual-slope: integrate Vin for fixed t1, then integrate the reference until zero; Vin = Vref t2/t1. Draw Fig 3.17 (rise then fall of the integrator output).
6. Dual-slope example: Vref = 2.5 V, t1 = 1000 counts, t2 = 360 counts gives Vin = 0.9 V. Integration averages noise: if t1 is a whole number of 20 ms periods, mains hum at 50 Hz is rejected.
7. Counter (ramp): counter increases until the DAC output reaches Vin. Draw Fig 3.18 (start, reset, increase, compare, stop).
8. Counter example: 8-bit, Vfs = 5 V, Vin = 3.3 V stops at count 169 (DAC 3.3008 V); worst case 255 clock cycles.
9. Comparison table: method, clock cycles, speed, hardware and typical use for the four types.
10. Conclusion: flash is fastest and costliest; SAR is the common middle ground; dual-slope is slow and noise-tolerant; counter is simple and slow.
11. If asked as 7.5 + 7.5: (a) = flash and SAR with Fig 3.15 and Fig 3.16, (b) = dual-slope and counter with Fig 3.17 and Fig 3.18 and the table.

#### Q12. What is a sample-and-hold circuit? Explain with a diagram, the terms used, and a droop calculation.

1. Define: a circuit that samples the analog input and holds it constant on a capacitor while the ADC converts.
2. Why: the input moves during conversion. A 1 kHz, 5 V peak sine has a maximum slope of 31,416 V/s; in 12 Âµs it changes by 0.377 V (about 309 LSB of a 12-bit, 5 V ADC).
3. Draw Fig 3.19: input buffer, switch, hold capacitor to ground, output buffer; label sample and hold.
4. Modes: sample (switch closed, capacitor follows input); hold (switch open, capacitor keeps its voltage).
5. Draw Fig 3.20: dashed input, solid output that follows during the track part and stays flat during hold.
6. Terms: acquisition time (charge to within Â½ LSB), aperture time (delay before the switch opens, jitter), droop rate (dV/dt = I_leak/C), hold step (pedestal), feedthrough.
7. Droop example: C = 0.1 ÂµF, I_leak = 2 nA gives 20 mV/s; 0.2 mV in 10 ms, below Â½ LSB (0.6104 mV).
8. Longest hold within Â½ LSB: 0.6104 mV Ã— 0.1 ÂµF / 2 nA = 30.5 ms, much longer than the 12 Âµs conversion.
9. With 10 nA leakage the droop in 10 ms is 1.0 mV, which is too large for a 12-bit conversion.
10. Conclusion: the S/H keeps the input steady long enough for the ADC; the droop must stay below Â½ LSB.
11. If asked as 7.5 + 7.5: (a) = points 1-6 with Fig 3.19 and Fig 3.20, (b) = points 7-10 with the droop numbers.

#### Q13. Design a pressure measurement system using a DAS for a range of 0 to 10 bar.

1. Sensor: strain-gauge diaphragm; metal foil (gauge factor about 2) or piezoresistive (larger gauge factor, more temperature-sensitive).
2. Bridge: full bridge with four active gauges; Vo = Vex Ã— GF Ã— strain. Draw Fig 3.21 (diamond with G1 to G4).
3. Assumed specification: Vex = 5 V, GF = 2, strain 2000 ÂµÎµ at 10 bar, so Vo = 5 Ã— 2 Ã— 0.002 = 20 mV.
4. Gain needed: 5 V / 20 mV = 250. Amplifier with Rg = 1 kÎ©, R1 = 12 kÎ©, R2 = 10 kÎ©, R3 = 100 kÎ© gives 25 Ã— 10 = 250.
5. Draw Fig 3.22 (pressure, bridge, IA, filter, S/H and ADC, processor).
6. Sampling: pressure up to 20 Hz gives fs at least 40 Hz; choose 200 Hz; anti-alias cut-off above 20 Hz and below 100 Hz.
7. ADC: 12-bit, 0 to 5 V; LSB = 1.2207 mV; 1 LSB = 10 bar / 4096 = 2.44 mbar.
8. Codes: 3 bar gives 1229, 5 bar gives 2048, 8 bar gives 3277.
9. Processor: pressure (bar) = code Ã— 10 / 4096; calibrate with a known pressure; show and log with a time stamp.
10. Note: code 4096 is outside a 12-bit ADC, so treat 10 bar as code 4095.
11. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.22 and Fig 3.21, (b) = points 6-11 with the codes and the processing rule.

#### Q14. Design a temperature measurement system using a DAS. Compare the sensors and compute the readings for a Pt100 at 100 Â°C and an LM35 at 25 Â°C.

1. Sensors: thermocouple (microvolts, non-linear, needs cold-junction compensation), RTD (ohms, close to linear), thermistor (steep, non-linear), LM35 (10 mV per Â°C, linear).
2. Give the comparison table of output, linearity, conditioning and use.
3. Draw Fig 3.23: sensor, bridge or cold-junction sensor, IA, linearise and filter, ADC, processor.
4. Cold-junction compensation: measure the reference junction temperature and add its equivalent voltage; an uncompensated 25 Â°C cold junction reads about 25 Â°C low.
5. Pt100: R = R0(1 + Î±T) = 100 Ã— (1 + 0.00385 Ã— 100) = 138.5 Î© at 100 Â°C; the change is 0.385 Î© per Â°C near 0 Â°C.
6. LM35 with a 10-bit ADC on 0 to 5 V: LSB = 4.8828 mV = 0.4883 Â°C; at 25 Â°C output 250 mV, code 51, reads 24.90 Â°C.
7. LM35 at 100 Â°C: output 1000 mV, code 205, reads 100.10 Â°C.
8. Processor converts counts to Â°C, corrects the non-linear sensors with a table or formula, and logs the result.
9. Note: the LM35 output is a voltage, not a temperature; scale it.
10. If asked as 7.5 + 7.5: (a) = points 1-4 with the table and Fig 3.23, (b) = points 5-9 with the computed readings.

#### Q15. Explain a data logger. How does a DAS differ from a data logger? (Past paper May 2025, Q5(b): the DAS versus data logger part only; for the DAS components part see Â§3.5)

1. Define: a stand-alone, usually battery-powered device that measures sensor channels at set intervals, time-stamps each reading and stores it in internal memory.
2. Draw Fig 3.24: the data path (sensors, conditioning, MUX + ADC, microprocessor, memory) and the support blocks (real-time clock, battery, communication, display).
3. Working cycle: the clock triggers the cycle; the multiplexer selects each channel; conditioning and ADC convert; the processor adds the time stamp; the record is stored. Draw Fig 3.25.
4. Features: channels, sampling interval, storage (records = memory / bytes per record), battery, download.
5. Storage example (assumed layout): 12-byte records, one per minute gives 17,280 bytes per day; 1 MB holds about 60.7 days.
6. Difference, point by point: a DAS is usually tied to a computer for real-time display; a data logger runs alone on battery.
7. Second difference: a DAS stores on a PC disk; a data logger stores in limited internal memory and is downloaded later.
8. Third difference: a DAS has full PC processing; a data logger has a small microprocessor with basic functions.
9. Applications of data loggers: weather stations, cold-chain monitoring, long-term industrial and laboratory monitoring.
10. The components of a DAS, with the diagram asked in the same question, are in Unit 3 section 3.5 (not this section).
11. If asked as 7.5 + 7.5: (a) = points 1-4 with Fig 3.24 and Fig 3.25, (b) = points 5-9 with the table and applications.

## Unit IV Data Analysis

Data analysis techniques (classification, regression, clustering, association analysis, graph analysis) and how MapReduce runs them: workflows, the anatomy of a job run, and classic MapReduce.

### 4.1 Data analysis: introduction

Data analysis answers a question with data. The first decision is the type of question, because the type of question picks the technique. (sawaal kis tarah ka hai, usi se technique chuni jaati hai)

> **Definition: Data analysis** is the process of inspecting, cleaning, transforming and modelling data to find useful information, to answer a question and to support a decision.

**Steps of the analysis** (the same five steps as the data science process in Unit II, section 2.5):

1. **Acquire**: collect the data from its sources.
2. **Prepare**: remove duplicates, fill or drop missing values, correct invalid values.
3. **Analyse**: explore the data (summary statistics, plots), choose a technique, build the model and test it.
4. **Report**: show the results in a form the decision maker can read.
5. **Act**: take the decision and measure its effect.

**Fig 4.1 Â· Map of the techniques in this unit, grouped by what kind of data they use**

Diagram labels: Data analysis techniques | Supervised learning | (labelled data) | Classification | (output is a category) | Decision tree | Naive Bayes | Regression | (output is a number) | Linear regression | Unsupervised learning | (no labels) | Clustering | k-means | Hierarchical | Association rules | Apriori | Recommendation | Collaborative filtering | Graph analysis | PageRank | Shortest path

Draw it: one root box at top, four boxes under it (supervised, unsupervised, recommendation, graph). Under supervised, two boxes (classification, regression). Under unsupervised, two boxes (clustering, association). Add the leaf names in small text.

- **Supervised learning**: every training example has a label, the correct answer. The algorithm learns the mapping from input to label. The notes split it into **classification** (categorical output) and **regression** (numerical output).
- **Unsupervised learning**: no labels. The algorithm looks for structure in the data, such as groups (clustering) or items that occur together (association rules).
- **Reinforcement learning**: the algorithm learns by taking actions in an environment and getting feedback. It is named in the notes but is not a technique of this unit.
- **Semi-supervised learning**: a few labels are used together with many unlabelled points. The notes call it useful for novelty detection.

| Point of comparison | Supervised | Unsupervised |
|---|---|---|
| Input data | Labelled (input and correct output) | Unlabelled (input only) |
| Goal | Predict the output for new inputs | Find structure in the data |
| Examples | Decision tree, linear regression | k-means, Apriori |
| Evaluation | Compare predictions with known labels (accuracy, RMSE) | No labels to compare with; judge the groups or rules by their meaning and measures such as support |

**Four types of analytics**: the same data can be analysed to answer four different questions. Each type needs more work than the one before it.

**Fig 4.2 Â· The four types of analytics in order of effort**

Diagram labels: Descriptive | What happened? | Summary of past sales by city. | Diagnostic | Why did it happen? | Sales fell where stock ran out. | Predictive | What will happen? | Forecast of next month's demand. | Prescriptive | What should we do? | Restock plan for each city.

Draw it: four boxes in a row, each with its name on top and the question below it. Shade the last box.

| Type | Question it answers | Typical technique |
|---|---|---|
| Descriptive | What happened? | Averages, counts, charts |
| Diagnostic | Why did it happen? | Drill-down, correlation, comparison of groups |
| Predictive | What will happen? | Classification, regression |
| Prescriptive | What should be done? | Optimisation and rules built on a predictive model |

> **Example: the 5 bills of the notes (section 4.5)**

> Descriptive: diapers are in 4 of the 5 bills, beer in 3.

> Predictive: of the bills with diapers, 3 of 4 also contain beer, so the rule Diapers gives Beer has confidence 0.75.

> Prescriptive: place beer near diapers and offer a bundle.

> Each step uses the output of the one before it. Only the last step changes what the shop does.

> **Mnemonic Category, Number, Group, Basket**: classification predicts a category, regression predicts a number, clustering forms groups, association finds the items in a basket that go together.

> **Common mistake:** calling clustering a classification. Classification needs labelled examples. Clustering works on unlabelled data and creates the groups itself.

> **Quick recall** Labels given: supervised (classification, regression). No labels: unsupervised (clustering, association). Four analytics: descriptive, diagnostic, predictive, prescriptive.

### 4.2 Classification

A classifier learns from records whose class is already known, then names the class of a new record. (purane labelled records se naya record ka class batana)

> **Definition: Classification** is a supervised learning task in which a model learned from labelled records assigns each new record to one of a fixed set of **classes** (categories). The output is categorical.

**Steps of building and testing a classifier**:

**Fig 4.3 Â· Train and test flow of a classifier**

Diagram labels: Labelled records | input with known class | Split: 80% train, 20% test | Train the model on the 80% | Predict the class of each test record | Compare with the known classes | Accuracy and confusion matrix

Draw it: six boxes down the page with arrows between them. Put the test records on their own side so they never reach the training step.

- **Training set**: the part of the labelled data used to build the model (80% in the notes' example).
- **Test set**: the part held back. It is used only to measure the model on records it has not seen.
- **Validation set**: a third part used to tune the model. The notes use a plain train and test split.

**k-fold cross-validation** is used when the data set is small. The notes give these steps:

1. Split the data randomly into k subsets (for example 5).
2. Keep one subset aside and train the model on the other k minus 1 subsets.
3. Test the model on the subset kept aside and record the error.
4. Repeat until every subset has been the test set once.
5. Average the k recorded errors. This average is the cross-validation error.

#### Decision tree

A decision tree asks one question at each node and follows the answer down to a leaf that gives the class. (har node par ek sawal, jawab ke hisaab se aage)

> **Definition:** A **decision tree** is a tree-like model in which each internal node tests one variable, each branch is one outcome of the test, and each leaf (terminal node) gives a class. It can perform classification or regression.

**Fig 4.4 Â· Decision tree from the class notes: the day is a go day only if the shampoo is finished and it is not raining**

Diagram labels: Out of shampoo? | Is it raining? | Do not go | Go | Yes | No

Draw it: root box at top, a Yes branch to the left and a No branch to the right. Under "Is it raining?" draw Yes to a Do not go box and No to a Go box. Label each arrow.

**Parts of a tree**: the **root node** is the first test at the top. **Internal nodes** are the later tests. **Branches** are the outcomes of a test. **Leaf nodes** (terminal nodes) hold the final class. A tree with at most two children at each node is a binary tree.

**Steps to build a decision tree** (notes):

1. **Choose a variable** for the node. Pick the variable that separates the classes best, measured by information gain (below).
2. **Assign the data to nodes**. Each branch gets the records that have that outcome. Repeat the choice on each child node until no useful split is left.
3. **Prune the tree**. Remove branches that do not improve accuracy on new data. A pruned tree is smaller and overfits less.

**Measures for choosing a variable**:

- **Entropy**: $H(S) = -\sum p_i \log_2 p_i$, where $p_i$ is the share of records in class $i$. Entropy is 0 for a pure node and 1 for a 50-50 split of two classes.
- **Information gain**: $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$, the drop in entropy when the data is split on variable $A$.

> **Worked example: 9 days, class = go to market**

| Day | Out of shampoo | Raining | Go to market |
|---|---|---|---|
| 1 | Yes | Yes | No |
| 2 | Yes | No | Yes |
| 3 | No | Yes | No |
| 4 | No | No | No |
| 5 | Yes | No | Yes |
| 6 | Yes | Yes | No |
| 7 | No | No | No |
| 8 | Yes | No | Yes |
| 9 | No | No | No |

> Entropy of all 9 days: 3 Yes and 6 No. $H(S) = -\frac{3}{9}\log_2\frac{3}{9} - \frac{6}{9}\log_2\frac{6}{9} = 0.9183$

> Split on Out of shampoo. Yes: 5 days (3 Yes, 2 No), entropy $0.9710$. No: 4 days (all No), entropy 0. $IG(S,\text{Shampoo}) = 0.9183 - \frac{5}{9}(0.9710) - \frac{4}{9}(0) = 0.3789$

> Split on Raining. Yes: 3 days (all No), entropy 0. No: 6 days (3 Yes, 3 No), entropy 1. $IG(S,\text{Raining}) = 0.9183 - \frac{3}{9}(0) - \frac{6}{9}(1) = 0.2516$

> Shampoo has the higher gain (0.3789 against 0.2516), so it becomes the root.

> Under Shampoo = Yes, the 5 days split on Raining. Raining = Yes gives days 1 and 6 (both No). Raining = No gives days 2, 5 and 8 (all Yes). Both are pure leaves, so the tree stops. This is the tree in Fig 4.4.

> New day with shampoo finished and no rain: follow Yes, then No, to the leaf "Go". Answer: go to the market.

> **Common mistake:** reading the notes' algorithm list. The third algorithm is written as "Zero (developed by J.R. Quinlan)". The name is garbled. Quinlan developed ID3, C4.5 and C5.0, and the description (maximise information gain) fits those. CHAID stands for Chi-squared Automatic Interaction Detection; the notes print "Automation".

**Decision tree algorithms** (notes): CART (investigates all kinds of variables, classification and regression); the Quinlan family (maximises information gain); CHAID (for discrete, qualitative variables only).

#### Naive Bayes classifier

Naive Bayes counts how often each attribute value appears in each class, then picks the class with the largest product. (har class ka score nikaalo, sabse bada jeeta)

1. Prior of each class: $P(c) = \frac{\text{count of class } c}{N}$.
2. For each attribute value $x_i$ of the new record, find $P(x_i \mid c)$ from the counts inside class $c$.
3. Score each class: $P(c) \prod_i P(x_i \mid c)$. The "naive" assumption is that the attributes are independent given the class.
4. Pick the class with the largest score. Dividing by the sum of the scores gives probabilities.

> **Example on the 9-day table: new day has shampoo finished (Yes) and no rain (No)**

> Class Yes (3 days): $P(\text{Yes}) = \frac{3}{9}$, $P(\text{Shampoo}=\text{Yes} \mid \text{Yes}) = \frac{3}{3}$, $P(\text{Raining}=\text{No} \mid \text{Yes}) = \frac{3}{3}$. Score $= \frac{3}{9} \cdot 1 \cdot 1 = 0.3333$

> Class No (6 days): $P(\text{No}) = \frac{6}{9}$, $P(\text{Shampoo}=\text{Yes} \mid \text{No}) = \frac{2}{6}$, $P(\text{Raining}=\text{No} \mid \text{No}) = \frac{3}{6}$. Score $= \frac{6}{9} \cdot \frac{2}{6} \cdot \frac{3}{6} = 0.1111$

> Normalise: $P(\text{Yes} \mid x) = \frac{0.3333}{0.3333 + 0.1111} = 0.75$ and $P(\text{No} \mid x) = 0.25$.

> Predicted class: Yes (go to the market), with probability 0.75.

If a count is 0, the product becomes 0 for that class. Two fixes: add 1 to every count (Laplace smoothing), or use the m-estimate $\frac{n_c + m p}{n + m}$.

#### Other classifiers (one line each)

- **k-nearest neighbours**: the class is the majority class among the k closest training records.
- **Support vector machine**: finds the boundary between classes that keeps the largest margin from the nearest records.
- **Random forest**: many decision trees vote on the class.
- **Logistic regression**: a classifier with a linear score passed through a sigmoid (see 4.3).

#### Confusion matrix and accuracy

A confusion matrix counts right and wrong predictions for each class, so the errors are visible and not hidden inside one accuracy number.

> **Example (illustrative counts, 100 test records, class Yes = positive)**

|  | Predicted Yes | Predicted No |
|---|---|---|
| Actual Yes | TP = 40 | FN = 10 |
| Actual No | FP = 5 | TN = 45 |

> Accuracy $= \frac{TP + TN}{TP + TN + FP + FN} = \frac{40 + 45}{100} = 0.85$ (85%)

> Precision $= \frac{TP}{TP + FP} = \frac{40}{45} = 0.889$

> Recall $= \frac{TP}{TP + FN} = \frac{40}{50} = 0.80$

> F1 score $= \frac{2 \cdot \text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}} = 0.842$

> Accuracy 85%, error rate 15%, precision 88.9%, recall 80%.

> **Common mistake:** measuring accuracy on the training records. The model has seen them, so the score is too high. Measure on the test set or with cross-validation.

> **Mnemonic Split, Train, Predict, Compare, Measure** = the five steps of the train and test flow.

> **Quick recall** Classifier = labelled data, test set, class output. Tree: root, branches, leaves; choose variable by information gain, assign data, prune. Naive Bayes: prior times likelihoods, largest score wins.

### 4.3 Regression

Regression predicts a number. It draws the straight line through the points that makes the total squared error as small as possible. (number predict karna, sabse kam galti wali line)

> **Definition: Regression** is a supervised learning task whose output is a continuous numerical value. **Linear regression** models the output as a straight-line function of the input: $\hat{y} = \beta_0 + \beta_1 x$, where $\beta_0$ is the intercept and $\beta_1$ the coefficient (slope) of the predictor $x$.

The notes write the same model as $y = b_0 + b x + e$, where $e$ is the residual error. This unit uses $\beta$ for the coefficients, as in the ML notes.

- **Residual**: $e_i = y_i - \hat{y}_i$, the observed value minus the predicted value.
- **Ordinary least squares (OLS)**: the coefficients are chosen to minimise the sum of squared residuals, $SSE = \sum e_i^2$.
- Coefficients of the least squares line:

$\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2} \qquad \beta_0 = \bar{y} - \beta_1 \bar{x}$

**Fig 4.5 Â· Five points and the least squares line (computed in the worked example below)**

Diagram labels: 1 | 2 | 3 | 4 | 5 | 6 | hours studied (x) | test score (y) | fitted: y = 2.2 + 0.6x

Draw it: two axes with arrows, five dots, one straight line that passes near all of them. Mark the line with its equation.

> **Worked example: hours studied (x) and test score (y), 5 students**

| $x$ | $y$ | $x-\bar{x}$ | $y-\bar{y}$ | $(x-\bar{x})(y-\bar{y})$ | $(x-\bar{x})^2$ | $\hat{y} = 2.2 + 0.6x$ | $e = y-\hat{y}$ | $e^2$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | -2 | -2 | 4 | 4 | 2.8 | -0.8 | 0.64 |
| 2 | 4 | -1 | 0 | 0 | 1 | 3.4 | 0.6 | 0.36 |
| 3 | 5 | 0 | 1 | 0 | 0 | 4.0 | 1.0 | 1.00 |
| 4 | 4 | 1 | 0 | 0 | 1 | 4.6 | -0.6 | 0.36 |
| 5 | 5 | 2 | 1 | 2 | 4 | 5.2 | -0.2 | 0.04 |
| Sum |  |  |  | 6 | 10 |  |  | 2.40 |

> Means: $\bar{x} = 3$, $\bar{y} = 4$.

> $\beta_1 = \frac{6}{10} = 0.6$ and $\beta_0 = 4 - 0.6 \times 3 = 2.2$. Line: $\hat{y} = 2.2 + 0.6x$.

> Sum of squared errors $SSE = 2.40$. Total sum of squares $SST = \sum (y_i - \bar{y})^2 = 6$.

> $R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{2.40}{6} = 0.60$

> $RMSE = \sqrt{\frac{1}{n}\sum e_i^2} = \sqrt{\frac{2.40}{5}} = 0.69$

> Adjusted $R^2 = 1 - (1 - R^2)\frac{n-1}{n-p-1} = 1 - 0.40 \times \frac{4}{3} = 0.47$ (n = 5 records, p = 1 predictor)

> Prediction for x = 6: $\hat{y} = 2.2 + 0.6 \times 6 = 5.8$

> Line: $\hat{y} = 2.2 + 0.6x$. RÂ² = 0.60, RMSE = 0.69, adjusted RÂ² = 0.47. Prediction for 6 hours: 5.8.

**Reading the metrics**: RMSE is in the same unit as y, so 0.69 means the typical error is about 0.7 marks. A lower RMSE is better. Adjusted RÂ² is the share of the variation explained, corrected for the number of predictors; a higher value is better. The notes say both must be computed on new test data, not on the data used to fit the line.

#### Types of regression

**Fig 4.6 Â· Types of regression named in the class notes**

Diagram labels: Regression | Simple linear | one predictor x | Multiple linear | x1, x2,... predictors | Non-linear | polynomial, spline | Penalised | ridge, lasso | Logistic | output is a class, not a number

Draw it: a root box "Regression" with five child boxes in a row. Put the small grey text under each child.

- **Simple linear**: one predictor. The worked example above is this type.
- **Multiple linear**: $\hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2$. An **interaction effect** means the effect of $x_1$ depends on the value of $x_2$; the notes give the example of one predictor making another more effective.
- **Non-linear** (polynomial, spline): used when the points follow a curve. Check the fit before using a straight line (diagnostics).
- **Model selection**: compare models with different predictor sets, using best subsets or stepwise selection, and keep the one with the lowest prediction error.
- **Penalised regression**: ridge and lasso add a penalty for large coefficients, which keeps the model simple when there are many predictors.
- **Component-based**: principal component regression and partial least squares first summarise correlated predictors into a few new variables, then fit the line on those.
- **Logistic regression**: the score $z = \beta_0 + \beta_1 x$ is passed through the sigmoid $\sigma(z) = \frac{1}{1+e^{-z}}$, which gives a value between 0 and 1. Read the value as a probability and assign a class with a cut-off, usually 0.5.

#### Linear and logistic regression

| Point | Linear regression | Logistic regression |
|---|---|---|
| Output | Continuous number (any real value) | Probability of a class (between 0 and 1), then a class label |
| Function | Straight line: $\beta_0 + \beta_1 x$ | Sigmoid of a straight-line score: $\sigma(\beta_0 + \beta_1 x)$ |
| Task type | Regression | Classification (despite the name) |
| Example | Predict marks from hours studied | Predict pass or fail from hours studied |
| Fitting method | Ordinary least squares | Maximum likelihood (in the usual texts) |
| Error measure | RMSE, adjusted RÂ² | Accuracy, confusion matrix, log loss |

| Point | Regression | Classification |
|---|---|---|
| Output | Numerical | Categorical |
| Question | How much? How many? | Which class? |
| Examples | House price, marks, rainfall | Spam or not, pass or fail, fraud or not |
| Models | Linear, polynomial, ridge, lasso | Decision tree, naive Bayes, logistic, k-NN |

> **Mnemonic Line for a number, S-curve for a class**: linear regression fits a straight line; logistic regression squeezes the line through a sigmoid.

> **Common mistake:** treating logistic regression as a regression method because of its name. Its output is a class, so it belongs to classification.

> **Common mistake:** judging the fitted line by RÂ² on the training data alone. Compute RMSE and adjusted RÂ² on new test data, or use k-fold cross-validation (see 4.2).

> **Quick recall** $\hat{y} = \beta_0 + \beta_1 x$, $\beta_0 = \bar{y} - \beta_1\bar{x}$, $RMSE = \sqrt{SSE/n}$; logistic = sigmoid of a linear score.

### 4.4 Clustering

Clustering groups records that are similar to each other, with no labels given in advance. The algorithm decides the groups. (bina label ke similar records ko ek group mein rakhna)

> **Definition: Clustering** (cluster analysis) is an unsupervised learning task that divides an unlabelled data set into groups, called **clusters**, so that points in the same cluster are similar and points in different clusters are not. Each cluster gets a cluster ID.

**Fig 4.7 Â· Clustering methods named in the class notes**

Diagram labels: Clustering methods | Partitioning | non-overlapping groups, centroid based | k-means | mean-shift | Hierarchical | tree of merges | Agglomerative (bottom-up) | Density-based | dense regions, any shape | DBSCAN | Distribution model-based | Gaussian distributions | EM with GMM | Fuzzy | soft: membership in several clusters | Fuzzy c-means

Draw it: root "Clustering methods" with five child boxes. Under partitioning write k-means and mean-shift, under hierarchical write agglomerative, under the others one algorithm each.

- **Hard clustering**: each point belongs to exactly one cluster.
- **Soft clustering**: a point can belong to more than one cluster, with a membership degree for each.
- Typical uses named in the notes: market segmentation, social network analysis, image segmentation, anomaly detection, document grouping by topic, identifying cancer cells, grouping species from images, and land use in GIS data. The notes also say that Amazon and Netflix use clustering for recommendations.

#### k-means

k-means chooses k centres, assigns each point to its nearest centre, moves each centre to the mean of its points, and repeats. (k centre, paas ka centre, mean par shift, repeat)

> **Definition: k-means** is a partitioning method. It divides the data into exactly k clusters, where k is given in advance, so that the total squared distance from each point to its cluster centroid is as small as possible.

**Fig 4.8 Â· k-means flowchart**

Diagram labels: Start | Input: data, k, initial centres | Assign each point to the nearest centre | Move each centre to the mean of its points | Did any point change cluster? | Yes: go back to the assign step. No: stop | Stop: clusters and centres

Draw it: oval Start, parallelogram Input, boxes for assign and move, diamond for the test, then the loop arrow back to assign, and an oval Stop.

- Distance (Euclidean): $d = \sqrt{\sum (x_i - y_i)^2}$.
- Centre of cluster $j$: $\mu_j = \frac{1}{|C_j|}\sum_{x_i \in C_j} x_i$, the mean of its points.
- Objective (within-cluster sum of squares, WCSS): $J = \sum_{j=1}^{k} \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2$. Each iteration lowers or keeps J.
- Complexity: each iteration computes n times k distances. The notes quote the cost as linear in n.
- Advantages: simple, fast, works on large data.
- Limitations: k must be given; the result depends on the initial centres; outliers pull the centres; it finds round, similar-sized groups only.

> **Worked example (2 iterations, the Q6(b) data of the May 2025 paper)**

> Seven records: R1 (1, 1), R2 (1.5, 2), R3 (3, 4), R4 (5, 7), R5 (3.5, 5), R6 (4.5, 5), R7 (3.5, 4.5). k = 2. Initial centres C1 = (1, 1) and C2 = (5, 7).

> **Iteration 1: distances** (Euclidean, to C1 and to C2)

| Record | to C1 | to C2 | Cluster |
|---|---|---|---|
| R1 (1, 1) | 0 | 7.211 | C1 |
| R2 (1.5, 2) | 1.118 | 6.103 | C1 |
| R3 (3, 4) | 3.606 | 3.606 | C1 (tie, see note) |
| R4 (5, 7) | 7.211 | 0 | C2 |
| R5 (3.5, 5) | 4.717 | 2.500 | C2 |
| R6 (4.5, 5) | 5.315 | 2.062 | C2 |
| R7 (3.5, 4.5) | 4.301 | 2.915 | C2 |

> New centres: C1 = mean of R1, R2, R3 = (11/6, 7/3) = (1.83, 2.33). C2 = mean of R4 to R7 = (4.125, 5.375).

> **Iteration 2: distances to the new centres**

| Record | to C1 (1.83, 2.33) | to C2 (4.125, 5.375) | Cluster |
|---|---|---|---|
| R1 | 1.572 | 5.376 | C1 |
| R2 | 0.471 | 4.276 | C1 |
| R3 | 2.034 | 1.777 | C2 (moved) |
| R4 | 5.640 | 1.846 | C2 |
| R5 | 3.145 | 0.729 | C2 |
| R6 | 3.771 | 0.530 | C2 |
| R7 | 2.734 | 1.075 | C2 |

> New centres: C1 = mean of R1, R2 = (1.25, 1.5). C2 = mean of R3 to R7 = (3.9, 5.1).

> After two iterations: C1 = {R1, R2}, C2 = {R3, R4, R5, R6, R7}, centres (1.25, 1.5) and (3.9, 5.1). A third pass gives the same assignment, so the algorithm stops. WCSS = 0.625 + 7.900 = 8.525.

> Two iterations give clusters {R1, R2} and {R3... R7}. Final centres (1.25, 1.5) and (3.9, 5.1).

**Fig 4.9 Â· The seven records after two iterations: clusters and final centres**

Diagram labels: R1 | R2 | R3 | R4 | R5 | R6 | R7 | C1 | C2 | filled dot = cluster 1 Â· plain dot = cluster 2 | cross = final centre | 2 | 4 | 6 | 8 | 1 | 3 | 5 | Records R1 to R7 after two iterations

Draw it: two axes, seven dots at the coordinates in the table, two dots filled for cluster 1, two crosses for the centres (1.25, 1.5) and (3.9, 5.1).

> **Common mistake:** R3 is exactly the same distance (âˆš13 = 3.606) from both starting centres. Any rule works for a tie; this answer puts R3 in C1 because it is the first centre. Write the rule you used in the exam.

> **Common mistake:** stopping after one iteration. The question asks for two; the centres change again in the second pass.

**k-means finds k groups that you choose**. It does not discover the true number of groups. The choice of k is a separate question (elbow method, domain knowledge).

#### Hierarchical clustering

Hierarchical clustering starts with every point as its own cluster and merges the two closest clusters again and again, which builds a tree of merges. (har point alag cluster, phir paas wale merge)

> **Definition: Agglomerative hierarchical clustering** is a bottom-up method. Each data point starts as a single cluster, the two closest clusters are merged at each step, and the result is a tree (dendrogram) of merges. The number of clusters is chosen by cutting the tree at a level.

**Fig 4.10 Â· Agglomerative clustering: merge steps, then cut the tree**

Diagram labels: Each point is one cluster | Merge the two closest clusters | Update the distances to the new cluster | One cluster left or k reached? | Cut the tree at the level wanted

Draw it: five boxes in a row with arrows; the diamond box has the question inside; the last box is shaded.

- No need to fix k before the run. The tree shows the groups at every level.
- Cost: the distance matrix grows with the square of the number of points, so it suits small and medium data.
- Divisive clustering is the top-down opposite: start with one cluster and split it.

#### Other methods (one line each, from the notes)

- **Mean-shift**: moves candidate centres towards the dense areas of the data; no k is needed, but the window size (bandwidth) must be chosen.
- **DBSCAN**: dense regions form clusters, sparse points are noise; clusters can have any shape. Struggles with varying densities and high dimensions.
- **EM with GMM**: each cluster is a Gaussian distribution; each point gets a probability for each cluster. Can work where k-means fails.
- **Fuzzy c-means**: soft clustering; each point has a membership coefficient for each cluster.
- **Affinity propagation**: no k needed; points send messages to each other until convergence. Its time complexity is O(NÂ²T), the main drawback in the notes.

#### Clustering and classification

| Point | Clustering | Classification |
|---|---|---|
| Learning type | Unsupervised (no labels) | Supervised (labelled data) |
| Output | Cluster IDs that the algorithm creates | Class labels that are known in advance |
| Number of groups | Chosen by the user (k-means) or by the method | Fixed by the labels in the training data |
| Quality check | Within-cluster distance (WCSS), meaning of the groups | Accuracy on test data, confusion matrix |
| Example | Customer segments | Spam or not spam |

> **Mnemonic Pick, Assign, Average, Repeat** = k-means: choose k centres, assign points to the nearest, average each cluster to a new centre, repeat until nothing changes.

> **Common mistake:** thinking k-means finds the natural number of groups. It always returns the k you give it.

> **Quick recall** k-means: assign to nearest centre, move centre to the mean, repeat until no change; objective WCSS. Hierarchical: merge the two closest clusters, cut the tree. Clustering has no labels; classification has labels.

### 4.5 Association analysis

Association analysis finds the items that customers buy together, and writes them as rules of the form "if this, then that". (jo cheezein saath kharidi jaati hain)

> **Definition: Association rule mining** finds frequent patterns in a transaction database and expresses them as rules $A \Rightarrow B$, read "if a customer buys $A$ then the customer also buys $B$ ". $A$ is the **antecedent** (if part), $B$ the **consequent** (then part), and $A$ and $B$ are disjoint sets of items.

**Market basket**: each transaction is the set of items in one bill. The notes use this 5-transaction table, which is also used in the examples below.

| ID | Items |
|---|---|
| 1 | {Bread, Milk} |
| 2 | {Bread, Diapers, Beer, Eggs} |
| 3 | {Milk, Diapers, Beer, Cola} |
| 4 | {Bread, Milk, Diapers, Beer} |
| 5 | {Bread, Milk, Diapers, Cola} |

#### Measures

- **Itemset**: a set of one or more items. A k-itemset has k items.
- **Support count**: the number of transactions that contain the itemset.
- **Support**: $support(X) = \frac{\text{transactions containing } X}{N}$, where N is the number of transactions.
- **Confidence**: $confidence(X \Rightarrow Y) = \frac{support(X \cup Y)}{support(X)}$, the share of transactions with X that also contain Y.
- **Lift**: $lift(X \Rightarrow Y) = \frac{confidence(X \Rightarrow Y)}{support(Y)} = \frac{support(X \cup Y)}{support(X) \times support(Y)}$. Lift above 1 means X and Y occur together more often than by chance; 1 means independent; below 1 means X lowers the chance of Y.
- **Frequent itemset**: support at or above the minimum support (min_sup).
- **Strong rule**: a rule whose support and confidence are both at or above the thresholds.

> **Worked example on the 5 transactions (N = 5)**

> Counts: Bread 4, Milk 4, Diapers 4, Beer 3. Bread and Milk together: transactions 1, 4, 5, so count 3.

> Rule Bread gives Milk: support $= \frac{3}{5} = 0.60$. Confidence $= \frac{3/5}{4/5} = \frac{3}{4} = 0.75$. Lift $= \frac{0.60}{0.80 \times 0.80} = 0.9375$.

> Rule Diapers gives Beer: support $= \frac{3}{5} = 0.60$. Confidence $= \frac{3}{4} = 0.75$. Lift $= \frac{0.60}{0.80 \times 0.60} = 1.25$.

> Rule Milk gives Diapers (the notes' exercise): support $0.60$, confidence $0.75$, lift $0.9375$.

> Diapers gives Beer has lift 1.25, so buying diapers raises the chance of buying beer. Bread gives Milk has lift below 1 (0.94), so it gives no positive association.

> **Common mistake:** the notes print the lift of Bread gives Milk as 0.6/(0.8 x 0.8) = 0.9. The product is 0.64, so the lift is 0.6/0.64 = 0.9375, about 0.94. Write 0.9375 in the exam.

> **Common mistake:** reversing the antecedent in words. For the notes' rule Computer gives Anti-virus Software, [support 20%, confidence 60%], the second explanation in the notes talks about customers who buy anti-virus software. Confidence is read from the antecedent: 60% of customers who buy a computer also buy anti-virus software.

#### Apriori algorithm

Apriori counts small itemsets first and throws away any itemset with a small subset, so the large candidate sets are never counted. (chhote set pehle, kamzor set ko aage nahi le jaana)

> **Apriori property:** every subset of a frequent itemset is also frequent. Equivalently, if an itemset is infrequent, every superset of it is infrequent and can be dropped without counting.

**Fig 4.11 Â· Apriori: frequent itemsets first, then rules**

Diagram labels: Start: transactions, min_sup, min_conf | Count 1-itemsets; keep those with count at least min_sup | Make candidate k-itemsets from frequent (k-1)-itemsets | Drop candidates with an infrequent subset; count the rest | Any frequent itemset of size k? | Keep rules with confidence at least min_conf

Draw it: oval Start, then boxes for count, candidates, drop-and-count, a diamond for the test with a loop arrow back, then the rule step and a shaded last box.

The notes call frequent itemset generation the most costly step, because it needs a full scan of the data. Real retail data can run to gigabytes, so the pruning matters.

> **Worked example: exam question (May 2025, Q4(a)), min support 50%, min confidence 50%**

| Transaction | Items |
|---|---|
| T100 | A, C, D |
| T200 | B, C, E |
| T300 | A, B, C, E |
| T400 | B, E |

> N = 4. min_sup 50% means a count of at least 2. min_conf 50%.

> Step 1, 1-itemsets: A 2, B 3, C 3, D 1 (dropped), E 3.

> Step 2, 2-itemsets from A, B, C, E: AB 1 (drop), AC 2, AE 1 (drop), BC 2, BE 3, CE 2.

> Step 3, 3-itemsets of A, B, C, E: ABC, ABE, ACE, BCE. Prune before counting any candidate that has an infrequent 2-itemset inside it: ABC (AB infrequent), ABE (AB and AE infrequent), ACE (AE infrequent). Only BCE is left. Its 2-itemsets BC, BE and CE are all frequent, so count it: 2, keep. Four items: none.

> Frequent itemsets: A, B, C, E, AC, BC, BE, CE, BCE.

> Step 4, rules from each frequent itemset. Confidence = support of the whole set divided by support of the antecedent.

| Rule | Support | Confidence | Strong at 50%? |
|---|---|---|---|
| A gives C | 50% | 2/2 = 100% | Yes |
| C gives A | 50% | 2/3 = 66.7% | Yes |
| B gives C | 50% | 2/3 = 66.7% | Yes |
| C gives B | 50% | 2/3 = 66.7% | Yes |
| B gives E | 75% | 3/3 = 100% | Yes |
| E gives B | 75% | 3/3 = 100% | Yes |
| C gives E | 50% | 2/3 = 66.7% | Yes |
| E gives C | 50% | 2/3 = 66.7% | Yes |
| B and C give E | 50% | 2/2 = 100% | Yes |
| B and E give C | 50% | 2/3 = 66.7% | Yes |
| C and E give B | 50% | 2/2 = 100% | Yes |
| B gives C and E | 50% | 2/3 = 66.7% | Yes |
| C gives B and E | 50% | 2/3 = 66.7% | Yes |
| E gives B and C | 50% | 2/3 = 66.7% | Yes |

> Frequent itemsets: A, B, C, E, AC, BC, BE, CE, BCE. Fourteen rules, all strong at min_conf 50%. At min_conf 80%, only A gives C, B gives E, E gives B, B and C give E, and C and E give B remain.

> **Common mistake:** counting D as frequent. D appears in one transaction only (count 1 is below 2) and is dropped at step 1.

#### Collaborative filtering

Collaborative filtering predicts what a person will like from what similar people or similar items were liked. (jinke pasand milte hain, unki pasand)

> **Definition: Collaborative filtering** is a recommendation technique that predicts a user's preference for an item from the preferences of other users (user-based) or from the preferences for similar items (item-based).

**Fig 4.12 Â· The two kinds of collaborative filtering named in the notes**

Diagram labels: User-based | Item-based

Draw it: two boxes side by side, one for user-based and one for item-based, each with its one-line rule inside.

- The idea (notes): person A likes oranges, and person B likes oranges. A also likes apples, so B is more likely to like apples than a random person.
- User-based filtering compares the consumption history of users. Item-based filtering compares the history of items.
- Association rules and collaborative filtering both use co-occurrence. Association rules give rules with support and confidence; collaborative filtering gives a predicted preference.

#### Uses of association rules (notes)

- Changing the store layout according to trends.
- Customer behaviour analysis and catalogue design.
- Cross marketing on online stores, and customised emails with add-on sales.

> **Mnemonic S, C, L**: Support says how common, Confidence says how reliable, Lift says whether the link is real (above 1).

> **Quick recall** support(X) = count(X)/N; confidence(X gives Y) = support(X and Y)/support(X); lift = confidence/support(Y); Apriori prunes any itemset with an infrequent subset.

### 4.6 Graph analysis

Graph analysis studies data as nodes and the links between them, such as people and their friendships, or web pages and their links. (log aur unke rishte, network ka structure)

> **Definition:** A **graph** G = (V, E) is a set of **nodes** (vertices) V joined by **edges** (links) E. **Graph analysis** uses the structure of these links, such as how many edges a node has, how far apart two nodes are, and which nodes form tight groups, to answer questions about the network.

**Graph terms**:

- **Directed** edges have a direction (A to B). **Undirected** edges do not.
- **Degree** of a node: the number of edges at the node. In a directed graph: in-degree (edges coming in) and out-degree (edges going out).
- **Path**: a sequence of edges from one node to another. **Shortest path**: the path with the fewest edges (or the least total weight in a weighted graph).

Graph analysis answers questions such as: which nodes are most linked, how far apart two nodes are, and which nodes form tight groups. The tasks covered here are degree centrality, shortest path, PageRank and community detection.

#### Example graph

**Fig 4.13 Â· Directed graph with 3 nodes and 4 edges (A to B, A to C, B to C, C to A), used for the degree and PageRank examples**

Diagram labels: A | B | C

Draw it: three circles, A at the top, B bottom left, C bottom right. Four arrows: A to B, A to C, B to C, and a curved arrow from C back up to A.

| Node | Out-edges to | Out-degree C(node) | In-edges from | In-degree |
|---|---|---|---|---|
| A | B, C | 2 | C | 1 |
| B | C | 1 | A | 1 |
| C | A | 1 | A, B | 2 |

#### Degree centrality and shortest path

- **Degree centrality**: a node with many links is well connected. For a simple undirected graph, $C_D(v) = \frac{\deg(v)}{n-1}$, where n is the number of nodes. In the example, C has the highest in-degree (2), so it is the most linked-to node.
- **Shortest path**: the fewest edges between two nodes. From A to C the shortest path is the single edge A to C (1 edge). The path A to B to C also works but has 2 edges.
- Applications: finding the closest route in a network, the social distance between two people, and the spread of a message in a social network.

#### PageRank

PageRank gives a node a higher score when higher-scored nodes link to it, and splits each node's score among its outgoing links. (achhe log jo link karein, unka vote zyada)

> **Definition: PageRank** is the score of a node computed from the scores of the nodes that link to it. The simple form used here is $PR(A) = (1-d) + d \sum_{T_i} \frac{PR(T_i)}{C(T_i)}$, where the sum runs over the nodes $T_i$ that link to A, $C(T_i)$ is the out-degree of $T_i$, and the damping factor $d$ is usually 0.85.

> **Worked example: the graph of Fig 4.13, d = 0.85, start with PR = 1 for every node**

> Links into each node: A is linked from C (out-degree 1). B is linked from A (out-degree 2). C is linked from A (out-degree 2) and B (out-degree 1).

> **Iteration 1** (every node uses the starting values):

> $PR(A) = 0.15 + 0.85 \times \frac{1}{1} = 1.000$

> $PR(B) = 0.15 + 0.85 \times \frac{1}{2} = 0.575$

> $PR(C) = 0.15 + 0.85 \times \left(\frac{1}{2} + \frac{1}{1}\right) = 1.425$

> **Iteration 2** (every node uses the iteration 1 values):

> $PR(A) = 0.15 + 0.85 \times \frac{1.425}{1} = 1.361$

> $PR(B) = 0.15 + 0.85 \times \frac{1.000}{2} = 0.575$

> $PR(C) = 0.15 + 0.85 \times \left(\frac{1.000}{2} + \frac{0.575}{1}\right) = 1.064$

> After 2 iterations: PR(A) = 1.361, PR(B) = 0.575, PR(C) = 1.064. A has the highest score because C, which has a high score, links only to A.

> **Common mistake:** using a new value inside the same iteration. Iteration 2 must use the values from iteration 1 for all nodes, as above.

> **Common mistake:** mixing forms of PageRank. The simple form above starts with PR = 1 and the scores sum to N (here 3). The textbook form with a 1/N term starts from 1/N and the scores sum to 1. Use the form your course uses and state it.

#### Community detection

**Fig 4.14 Â· Three questions that graph analysis answers**

Diagram labels: Degree centrality | Which nodes have the most links? Those are the hubs. | Shortest path | What is the fewest-hop route between two nodes? | Community detection

Draw it: three boxes side by side, each with its name in bold and its question below.

- A community is a set of nodes with many edges inside it and few edges to the rest. Community detection finds such sets (for example groups of friends in a social network).
- No single community detection algorithm is named here. In the exam, state the idea (dense groups with few links outside them) and do not invent a method name.

#### Tools

- Google Pregel (2010): a large-scale graph processing system.
- Apache Giraph, Spark GraphX, and Neo4j: graph processing and graph database tools.

> **Mnemonic Degree, Distance, Dense groups, Ranking** = degree centrality, shortest path, community detection, PageRank.

> **Common mistake:** reading "degree" as the number of nodes. Degree is the number of edges at one node.

> **Quick recall** Node = vertex, edge = link. Degree = edges at a node. Shortest path = fewest edges. PR(A) = (1 - d) + d times the sum of PR(Ti)/C(Ti), d = 0.85, all nodes updated from the previous iteration.

### 4.7 MapReduce for data analysis

An analysis question becomes a MapReduce job once you decide two things: what the key is and what the value is. (key kya hai, value kya hai, yahi design hai)

> **Definition:** To run a data analysis in MapReduce, the programmer writes a **mapper** that emits (key, value) pairs for each record, an optional **combiner** that pre-aggregates those pairs on the mapper's node, a **partitioner** that decides which reducer gets each key, and a **reducer** that aggregates all values of one key. The framework does the shuffle and sort between them.

**Fig 4.15 Â· Word count with a combiner: the same three lines as Fig 1.18, with real keys and values at every stage (9 pairs from the mappers, 8 after the combiner)**

Diagram labels: Split | Map | Combiner | Shuffle and sort | Reduce | deer bear river | car car river | deer car bear | (deer,1) | (bear,1) | (river,1) | (car,1) | (car,2) | bear â†’ [1,1] | car â†’ [2,1] | deer â†’ [1,1] | river â†’ [1,1] | partition: hash(key) mod r | (bear, 2) | (car, 3) | (deer, 2) | (river, 2)

Draw it: five columns left to right (Split, Map, Combiner, Shuffle and sort, Reduce). Three small boxes in the first three columns, one tall box for shuffle and sort, four small boxes for reduce. Arrows between columns; label the tall box "partition: hash(key) mod r".

- **Mapper**: runs once per input record. It emits zero, one or many (key, value) pairs. In word count it emits (word, 1) for every word, so the three lines give 9 pairs.
- **Mapper rule**: avoid calling an external database for each record. Many mappers run in parallel, so they all hit that database at once and it becomes the bottleneck.
- **Combiner**: a "mini-reducer" that runs on one mapper's output before the shuffle. In Fig 4.15 it cuts 9 pairs to 8 (the mapper for "car car river" sends (car,2) and (river,1) instead of three pairs). (network par kam data jaata hai)
- **Combiner rule**: the framework may run it zero, one or many times. The job must give the same answer with or without it.
- **Reducer as combiner**: a reducer can be reused as the combiner only when the operation is associative and commutative, such as sum or maximum. A mean is not (see the worked example).
- **Partitioner**: decides the reducer for each key. The default is hash(key) mod r, where r is the number of reduce tasks. It looks at the key only and ignores the value.
- **Uneven load**: some keys have far more values than others (word frequencies are very skewed), so reducers get unequal work even when the key hash is fair.
- **Shuffle and sort**: all values of one key are brought to one reducer, and keys arrive sorted. The order of the values for one key is not guaranteed.
- **Reducer**: called once per key with the key and an iterator over its values. It emits zero or more pairs, and the output key may differ from the input key in Hadoop.
- **Output**: each reducer writes one file to HDFS, so r reducers give r output files.

#### How common analysis tasks map to MapReduce

| Analysis task | Mapper emits | Reducer does | Reducers needed? |
|---|---|---|---|
| Counting or summing (word count, sales per store) | (item, 1) or (item, amount) | Sum the values of each key | Yes |
| Searching or filtering (find the log lines with an error code) | Only the matching records | Nothing; output goes straight to HDFS | No (map-only job) |
| Sorting records by a field | (field value, whole record) | Identity: write each value out | Yes (the shuffle does the sort) |
| Join of two tables on a column | (join column, record tagged with its table) | Pair records of the two tables that share a key | Yes (reduce-side join) |

- **Secondary sort**: Hadoop sorts by key only. To get the values of one key in order (for example, sensor readings by time), move part of the value into a composite key (sensor id, time). Sort by both parts, partition by the sensor id only, and group by the sensor id only. (value ko key mein daalo)
- **Compression**: it trades CPU time for less disk and network traffic. In an inverted index, the document ids in a posting list are stored as d-gaps (differences between neighbouring ids), and Golomb or gamma codes store those small numbers in few bits.

> **Example** Average of values per key, with and without a combiner. Key "A" has values 2 and 4 in one mapper, and key "A" has value 6 in another mapper.

> Wrong: combiner averages each mapper. Mapper 1 gives mean (2 + 4) / 2 = 3. Mapper 2 gives mean 6 / 1 = 6.

> Reducer averages the two means: (3 + 6) / 2 = 4.5.

> True mean of all three values: (2 + 4 + 6) / 3 = 4.

> Right: the combiner emits (sum, count) pairs. Mapper 1 gives (6, 2), mapper 2 gives (6, 1). Reducer computes (6 + 6) / (2 + 1) = 4.

> Mean with a combiner = 4.0 only when the combiner passes on (sum, count), not the mean.

> **Mnemonic M C P S R** = "**M**y **C**ute **P**et **S**leeps **R**ight": Map, Combine, Partition, Shuffle and sort, Reduce.

> **Common mistake:** A combiner that outputs averages gives a wrong answer (4.5 instead of 4 above). Pass (sum, count) and divide once in the reducer.

> **Quick recall** Mapper emits pairs; combiner is an optional local reducer; partitioner = hash(key) mod r; shuffle and sort groups by key; reducer gets (key, values); counting needs a reducer, filtering does not.

### 4.8 MapReduce workflows

One MapReduce job makes one pass over the data. Many analysis tasks need several passes, so the output of one job becomes the input of the next. (ek job kaafi nahi, jobs ki line lagao)

> **Definition:** A **MapReduce workflow** is a set of MapReduce jobs in which the output directory of one job is the input directory of another. The jobs form a **chain** (one after another) or a **directed acyclic graph (DAG)** (some jobs depend on several earlier jobs), and each job starts only after the jobs it depends on have finished.

**Fig 4.16 Â· A linear workflow: three jobs in a chain, each reading the HDFS output of the one before**

Diagram labels: Job 1 | word count (Fig 1.18) | HDFS dir | Job 2 | invert, sort by count | Job 3 | map-only filter, more than 2 | Final output

Draw it: four boxes in a row joined by arrows; label each arrow "HDFS dir"; shade the last box.

- **Why chain jobs**: each job reads its whole input from HDFS and writes its whole output back to HDFS. A pipeline of several steps, or an iterative algorithm, needs one job per step.
- **Linear chain**: job 2 starts when job 1 finishes. Fig 4.16 is a chain.
- **DAG**: jobs that do not depend on each other run in parallel. A job waits for all of its parents. Fig 4.17 has two parallel jobs and one job that waits for both.
- **Driver program**: an ordinary Java program (not a MapReduce job) that submits the jobs, reads a result, decides whether to run again, and repeats. Iterative graph algorithms such as parallel breadth-first search use this pattern.
- **Counters**: a Hadoop counter counts events during a job, for example the number of nodes whose distance is still unknown. The driver reads the final value and stops the loop when it is zero.
- **JobControl**: a Hadoop library class that holds a group of jobs with their dependencies and submits each job once its dependencies have succeeded.
- **ChainMapper and ChainReducer**: let one map task run several mapper functions one after another (ChainMapper), or one reducer followed by mapper functions (ChainReducer). The intermediate data stays inside the task, so no extra HDFS write is needed between the steps.
- **Apache Oozie**: a workflow scheduler for Hadoop jobs. A **workflow** is a DAG of **action nodes** (a MapReduce job, a Hive or Pig job, a shell step) and **control nodes** (start, end, fork, join, decision, kill). A **coordinator** starts a workflow on a time schedule or when its input data arrives.

**Fig 4.17 Â· A DAG workflow: jobs A and B have no dependency and can run in parallel; job C starts only after both finish**

Diagram labels: Job A: visits per page | Job B: read page names | Job C: join the two

Draw it: two boxes on top side by side, one box centred below, arrows from both top boxes down into the bottom box.

**Fig 4.18 Â· Oozie layers: the coordinator decides when, the workflow decides what runs in which order**

Diagram labels: Coordinator | when to run: daily time or data arrival | starts | Workflow | DAG of action and control nodes | runs | Action | MapReduce, Hive, Pig or shell

Draw it: three boxes in a row, labelled arrows between them; the middle box is the workflow.

> **Example** Three-job workflow on the three lines of Fig 1.18 ("deer bear river", "car car river", "deer car bear").

> Job 1 (word count): output bear 2, car 3, deer 2, river 2.

> Job 2 (invert): the mapper emits (count, word), for example (2, bear). Shuffle and sort uses the count as key, in ascending order. Key 2 gets the values [bear, deer, river] (order not guaranteed), key 3 gets [car]. Output: (2, bear), (2, deer), (2, river), (3, car).

> Job 3 (map-only filter): the mapper keeps only lines whose count is more than 2. There is no reducer, so each mapper writes its output directly.

> Final output: 3 car. Job 2 sorts ascending by default; a descending sort needs a custom sort comparator.

> **Common mistake:** A MapReduce workflow is a DAG, never a loop. An iterative algorithm runs the same jobs again from the driver program; the jobs themselves do not form a cycle.

> **Mnemonic W** = **What** runs and in which order (workflow). **C** = **When** it runs (coordinator).

> **Quick recall** Chain = one job after another; DAG = parallel jobs joined by dependencies; JobControl submits dependent jobs; ChainMapper keeps several map steps in one task; Oozie: workflow (DAG of actions and control nodes) plus coordinator (schedule or data trigger).

### 4.9 Anatomy of a MapReduce job run

One call, `waitForCompletion()` or `submit()`, starts a long chain of steps on the cluster. Five parties do the work. (client, ResourceManager, NodeManagers, application master, HDFS)

> **Definition:** The **anatomy of a MapReduce job run** is the sequence of steps, on YARN (MapReduce 2), from job submission to job completion. The steps are carried out by the **client**, the YARN **ResourceManager**, the **NodeManagers**, the **MapReduce application master** and the distributed file system (HDFS).

**Fig 4.19 Â· The five independent entities in a MapReduce job run on YARN**

Diagram labels: Client | submits the job | ResourceManager | allocates containers | NodeManagers | launch and watch containers | MRAppMaster | runs one job | HDFS | shared job files

Draw it: five boxes (three in the top row, two below), each with a one-line role; the ResourceManager box shaded.

- **Client**: calls submit(), which creates the JobSubmitter and runs the submission steps.
- **ResourceManager**: the YARN master. Its scheduler allocates containers across the cluster.
- **NodeManagers**: one per worker node. They launch the containers they are given and watch them.
- **MRAppMaster**: the MapReduce application master. It runs inside a container and coordinates the tasks of one job.
- **HDFS**: holds the job JAR, the configuration, the input splits and the final output.

**Fig 4.20 Â· Anatomy of a job run on YARN with the numbered steps. Steps 5b, 6 and 7 happen inside NodeManager 1 and the application master; step 8 is shown on the ResourceManager box.**

Diagram labels: Client | 1 call submit() | ResourceManager | 8 allocates containers | HDFS | shared files | MRAppMaster | in NodeManager 1 | YarnChild (task JVM) | 9b launch, 11 run task | 2 get new application ID | 4 submit application | 3 copy job resources | 5a start container | 9a start container | 10 retrieve job resources

Draw it: five boxes (Client top left, ResourceManager top right, MRAppMaster in the middle, YarnChild bottom right, HDFS bottom left). Number the arrows in order: 2, 4 and 3 from the client, 5a from the ResourceManager, 9a to YarnChild, 10 back to HDFS.

#### The numbered steps

1. **Job submission** (client side). `submit()` creates a JobSubmitter. It asks the ResourceManager for a new application ID (used as the job ID), checks the output specification (the output directory must not exist, or the job is refused), computes the input splits (a missing input path refuses the job), copies the job JAR, the configuration and the splits to a directory in HDFS named after the job ID, and then calls submitApplication().
2. **Job initialisation**. The scheduler allocates a container for the application master. The NodeManager launches the MRAppMaster there. The application master creates bookkeeping objects to track progress, reads the input splits from HDFS, creates one map task per split, and creates the number of reduce tasks set by `mapreduce.job.reduces`. A small job may run as an **uber task**, inside the application master's own JVM, with no containers for its tasks.
3. **Task assignment**. For a job that is not an uber task, the application master asks the ResourceManager for containers. Map requests come first and have higher priority, because every map must finish before the reduce sort can complete. Reduce requests are made only after 5 percent of the map tasks have finished. With 200 map tasks, the reduce requests start after 10 maps finish.
4. **Task execution**. The application master starts a container through the NodeManager. The task runs in a Java program whose main class is YarnChild, in its own JVM. Before it runs the task, YarnChild localises the job configuration, the JAR and any distributed-cache files, and then runs the map or the reduce task.
5. **Progress and status**. The task sends its progress to the application master. `waitForCompletion()` polls the job once per second and prints the progress if it has changed.
6. **Completion**. When the last task reports success, the application master marks the job successful and cleans up its working state. The client prints the job counters.

#### Shuffle and sort inside the job run

**Fig 4.21 Â· Shuffle and sort in a job run: map side (spill, merge) and reduce side (copy, merge)**

Diagram labels: Map function emits pairs | Spill to local disk | Merge on the map node | spill files into one sorted, partitioned output | Copy to reducers | each reducer fetches its partition from every map | Merge on the reduce node | sorted segments merged in key order | Reduce function runs once per key

Draw it: six boxes top to bottom with arrows; ovals for the first and last; the copy box shaded.

- **Map side**: the map output goes into a memory buffer. When the buffer fills, it is written to disk as a spill. Each spill is partitioned by reducer and sorted by key. The spills are then merged into one sorted output file on the map node's local disk.
- **Reduce side**: each reducer copies its own partition from the output of every map task. Copying starts as each map finishes. The copied pieces are merged so that keys are in sorted order, and the reduce function is called once for each key.

#### Failures in a job run

**Fig 4.22 Â· What happens when a task fails: retry up to 4 attempts, then the job fails**

Diagram labels: A task attempt fails | Framework starts a new attempt | on another node, same input split | Has the attempt count reached 4? | Yes: the job is marked failed | no: the next attempt runs | Client sees the error

Draw it: an oval, a box, a diamond, a shaded box, an oval, with arrows; write "no" beside the arrow that goes back to the box.

- **Task failure**: the task is retried. The default maximum is 4 attempts for one task; if the last attempt fails, the job fails.
- **NodeManager failure**: the ResourceManager stops getting heartbeats from it, and its containers are treated as lost. Map output lives on the failed node's local disk, so completed maps whose output is still needed must run again.
- **Application master or ResourceManager failure**: the framework recovers from both.

> **Example** Reduce start rule for a job with 200 map tasks.

> Threshold: 5 percent of 200 = 0.05 x 200 = 10.

> The reduce requests are made after 10 map tasks have completed.

> Reduce requests start after 10 of the 200 maps finish.

> **Common mistake:** A common wrong fix for a failed task is "checkpointing". A MapReduce task is not checkpointed. A failed task is rerun from its input split, and HDFS replication protects the input data.

> **Mnemonic CRNAH** = "**C**ricket **R**ing **N**eeds **A**djusted **H**elmets": Client, ResourceManager, NodeManagers, Application master, HDFS.

> **Quick recall** Submit: application ID, checks, splits, copy to HDFS, submitApplication. Initialise: AM creates tasks. Assign: maps first, reduces after 5 percent of maps. Execute: YarnChild in its own JVM. Failure: 4 attempts, then the job fails.

### 4.10 Classic MapReduce (MapReduce 1)

In Hadoop 1 one daemon, the JobTracker, managed the cluster's resources and every job on it. YARN later split that work. (pehle ek boss sab sambhalta tha)

> **Definition: Classic MapReduce** (MapReduce 1) is the Hadoop 1 architecture in which one **JobTracker** schedules and monitors all MapReduce jobs, and **TaskTrackers** on the worker nodes run the map and reduce tasks in fixed **slots**, reporting to the JobTracker through periodic **heartbeats**.

**Fig 4.23 Â· Classic MapReduce architecture: one JobTracker, worker TaskTrackers, and a child JVM for each running task**

Diagram labels: JobTracker (one per cluster) | TaskTracker 1 (map and reduce slots) | child JVM: map task | child JVM: reduce task | TaskTracker 2 (map and reduce slots)

Draw it: one root box at the top, two worker boxes below it, each worker with two child boxes (one map, one reduce).

- **JobTracker**: the single master. It accepts jobs, splits each job into tasks, chooses which task goes to which free slot, and tracks progress.
- **TaskTracker**: a worker daemon on each node. It has a fixed number of map slots and reduce slots set by configuration. It runs each task in a separate child JVM.
- **Heartbeat**: each TaskTracker sends the JobTracker a message at regular intervals. The message reports the TaskTracker is alive and its free slots, and the reply can carry new tasks. The JobTracker learns about free slots only through heartbeats.
- **Slot limit**: a node with 2 map slots runs at most 2 map tasks at once, even if its CPU is idle. This is the main weakness of the slot model.
- **Client**: the job client submits the job, copies the job JAR and configuration to HDFS, and polls the JobTracker for progress.

**Fig 4.24 Â· Classic job run: submission, initialisation, task assignment by heartbeat, task execution, progress and completion**

Diagram labels: Client submits the job to the JobTracker | JobTracker creates the job | splits it into map and reduce tasks; queues it | TaskTracker sends a heartbeat | says it has free map or reduce slots | JobTracker replies with a task | a map task near its input block is preferred | TaskTracker starts the task | copies job JAR and config, starts a child JVM | Progress goes up the chain | child to TaskTracker to JobTracker, by heartbeat | JobTracker marks the job complete

Draw it: seven boxes top to bottom with arrows; ovals for the first and last; the reply box shaded.

> **Example** A hypothetical cluster of 10 nodes, each with 2 map slots. A job has 100 input splits.

> Concurrent map slots = 10 x 2 = 20.

> Number of waves = 100 / 20 = 5. Each wave runs 20 map tasks, and the job needs 5 waves.

> With 20 map slots, 100 splits need 5 waves of map tasks.

**Fig 4.25 Â· The three kinds of failure in classic MapReduce, and what happens in each**

Diagram labels: Task failure | TaskTracker failure | JobTracker failure | single point of failure; all running jobs fail

Draw it: three boxes in a row, each with a bold title and one line of effect; shade the JobTracker box.

| Point | Classic MapReduce (MapReduce 1) | YARN (MapReduce 2) |
|---|---|---|
| Master daemons | JobTracker does both resource and job management | ResourceManager manages resources; one application master per job manages that job |
| Unit of resource | Fixed map and reduce slots per TaskTracker | Containers sized to the request |
| Failure of the master | JobTracker failure: all running jobs fail | Application master failure affects only its own job; the framework recovers |
| Other frameworks | MapReduce only | Other frameworks can share the same cluster |
| Scale limit | One JobTracker does all the scheduling and monitoring, so it becomes the bottleneck | The work is split between the ResourceManager and the per-job application masters |

> **Mnemonic** "**Boss plans, workers do, workers say I am alive**": the JobTracker plans, the TaskTrackers run tasks, and heartbeats prove they are alive.

> **Common mistake:** The MapReduce programming model (map, shuffle and sort, reduce) is the same in MapReduce 1 and in YARN. Only the cluster management changed.

> **Quick recall** JobTracker = one master for all jobs; TaskTracker = worker with fixed slots; heartbeat carries free slots and new tasks; slots are the weakness; JobTracker failure fails all running jobs; YARN moves resource work to the ResourceManager.

### 4.11 Short answers (1.5 marks)

- **1. Define data analysis.**: Inspecting, cleaning, transforming and modelling data to answer a question and support a decision. Steps: acquire, prepare, analyse, report, act.

- **2. Name the four types of analytics.**: Descriptive (what happened), diagnostic (why it happened), predictive (what will happen), prescriptive (what should be done).

- **3. Differentiate supervised and unsupervised learning.**: Supervised learning uses labelled data to predict a label or number (classification, regression). Unsupervised learning uses unlabelled data to find structure (clustering, association rules). Reinforcement learning learns from feedback in an environment.

- **4. Define classification. How does it differ from regression?**: Classification is supervised learning whose output is a category, built from labelled records. Regression is supervised learning whose output is a number, for example marks or price.

- **5. List the three steps of building a decision tree (notes).**: 1. Choose a variable for the node (highest information gain). 2. Assign the data to the child nodes and repeat. 3. Prune the tree to remove branches that do not help on new data.

- **6. Write the formulas for entropy and information gain.**: $H(S) = -\sum p_i \log_2 p_i$ and $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$. Entropy is 0 for a pure node; information gain is the drop in entropy after a split.

- **7. What is a confusion matrix? Give the accuracy formula.**: A table of actual against predicted classes, with counts TP, FN, FP and TN. $Accuracy = \frac{TP+TN}{TP+TN+FP+FN}$. Measure it on test records, not training records.

- **8. Write the least squares formulas for simple linear regression.**: $\hat{y} = \beta_0 + \beta_1 x$, $\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}$, $\beta_0 = \bar{y} - \beta_1 \bar{x}$. The line minimises the sum of squared residuals.

- **9. Differentiate linear and logistic regression.**: Linear regression outputs any real number from a straight line. Logistic regression passes a linear score through the sigmoid, giving a probability between 0 and 1, and is used for classification.

- **10. Describe the k-means algorithm in steps.**: Choose k and initial centres; assign each point to the nearest centre; move each centre to the mean of its points; repeat until no point changes cluster. It minimises the within-cluster sum of squares.

- **11. Differentiate clustering and classification.**: Clustering is unsupervised: it creates groups from unlabelled data. Classification is supervised: it assigns records to known classes learned from labelled data.

- **12. Define support, confidence and lift of a rule X gives Y.**: Support is the share of transactions containing X and Y. Confidence is support(X and Y) divided by support(X). Lift is confidence divided by support(Y): above 1 means a positive association, 1 means independence, below 1 a negative one.

- **13. What is the Apriori property?**: Every subset of a frequent itemset is frequent. An itemset with an infrequent subset is dropped without counting, which cuts the search.

- **14. Write the simple PageRank formula used in this unit.**: $PR(A) = (1-d) + d\sum_{T_i} \frac{PR(T_i)}{C(T_i)}$, where $T_i$ link to A, $C(T_i)$ is the out-degree of $T_i$, and $d$ is usually 0.85.

- **15. What is the role of the combiner in MapReduce?**: An optional local reducer that runs on one mapper's output before the shuffle. It cuts the number of pairs sent over the network. It may run zero, one or many times, so the result must not depend on it.

- **16. What is the default partitioner, and what does it use?**: The hash partitioner: partition = hash(key) mod r, where r is the number of reduce tasks. It uses the key only; the value is ignored.

- **17. What does shuffle and sort do?**: It moves each mapper's output to the reducers, groups all values of one key together, and sorts the keys. The values of one key are not sorted by default.

- **18. What arguments does the reducer receive, and what does it emit?**: A key and an iterator over all values for that key. It emits zero or more (key, value) pairs, written to HDFS, one file per reducer.

- **19. When is a reducer also usable as a combiner?**: When the operation is associative and commutative, such as sum or maximum. A mean is not: the combiner must pass on (sum, count) instead.

- **20. What is a map-only job, and when is it used?**: A job with zero reducers. The mapper output is written directly to HDFS, one file per mapper (there is no shuffle, sort or reduce). Used for filtering or searching, where no aggregation is needed.

- **21. What is secondary sorting, and how is it done in Hadoop?**: Sorting the values of one key. Hadoop has no built-in value sort, so the value is moved into a composite key (for example sensor id and time). Sort by both parts, partition and group by the first part only.

- **22. What is a MapReduce workflow?**: A set of MapReduce jobs where one job's output directory is the next job's input. Arranged as a chain (one after another) or a DAG (jobs with dependencies, some in parallel).

- **23. What do ChainMapper and ChainReducer do?**: ChainMapper runs several mapper functions one after another in one map task. ChainReducer runs one reducer followed by mapper functions. The data between the steps stays inside the task.

- **24. What are the workflow and the coordinator in Apache Oozie?**: The workflow is a DAG of action nodes (MapReduce, Hive, Pig, shell) and control nodes (start, end, fork, join, decision, kill). The coordinator starts a workflow on a time schedule or when input data arrives.

- **25. Name the five entities in a MapReduce job run on YARN.**: Client, YARN ResourceManager, YARN NodeManagers, the MapReduce application master (MRAppMaster), and HDFS.

- **26. When are reduce tasks requested during task assignment?**: Map requests come first, with higher priority. Reduce requests are made only after 5 percent of the map tasks have completed.

- **27. How many times is a failed task attempted by default, and what happens then?**: Up to 4 attempts. If the last attempt fails, the job fails.

- **28. What is the role of the JobTracker in classic MapReduce?**: The single master. It accepts jobs, splits them into tasks, assigns tasks to free slots on TaskTrackers, and tracks progress. A JobTracker failure makes all running jobs fail.

### 4.12 Long-answer frames (15 marks)

#### Q1. Explain the four types of analytics and differentiate supervised from unsupervised learning, with examples. (15 marks, topic 4.1)

1. Definition: data analysis inspects, cleans, models data and supports a decision.
2. Five steps: acquire, prepare, analyse, report, act.
3. Draw Fig 4.1 (technique map: supervised with classification and regression; unsupervised with clustering and association; recommendation; graph analysis).
4. Descriptive: what happened; example, sales summary by city.
5. Diagnostic: why it happened; example, sales fell where stock ran out.
6. Predictive: what will happen; example, forecast of next month's demand.
7. Prescriptive: what should be done; example, a restock plan for each city.
8. Draw Fig 4.2 (four boxes in a row: descriptive, diagnostic, predictive, prescriptive, the last shaded).
9. Supervised learning: labelled data; output is a category (classification) or a number (regression).
10. Unsupervised learning: no labels; finds groups (clustering) or co-occurrence rules (association).
11. Comparison table: input data, goal, examples, evaluation. Write it as a table with four rows.
12. Conclusion: the question decides the analytics type; the data labels decide the learning type.
13. If asked as 7.5 + 7.5: (a) = points 1-8 (definition, the four analytics types, Fig 4.1 and 4.2); (b) = points 9-12 (learning types, comparison table, conclusion).

#### Q2. Briefly outline the major steps of decision tree classification. (5 marks, May 2025 Q5(a))

1. Decision tree classification learns a tree of tests from labelled records and classifies a new record by following the tests down to a leaf.
2. Step 1, choose a variable for the root or an internal node: the variable with the highest information gain (or a lower Gini index).
3. Give the formulas: entropy $H(S) = -\sum p_i \log_2 p_i$; gain $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$.
4. Step 2, assign the data to the child nodes by the outcomes of the test; repeat on each child until its records are pure or no variable is left.
5. Step 3, prune the tree: remove branches that do not improve accuracy on new data.
6. Step 4, classify a new record: start at the root, follow the outcome of each test, read the class at the leaf.
7. Example: the 9-day table (shampoo, raining, go to market); the root is shampoo (gain 0.379 against 0.252 for raining).
8. Draw Fig 4.4 (the tree: root "Out of shampoo?", then "Is it raining?", leaves Do not go and Go).
9. If asked as 5 marks: points 2-6 with the figure. Points 7-8 are for a longer answer.

#### Q3. How will you solve a classification problem using Naive Bayesian classification? (5 marks, May 2025 Q3(a))

1. Naive Bayes assumes the attributes are independent given the class.
2. Step 1, from the training data, compute the prior $P(c) = \frac{\text{count of class } c}{N}$.
3. Step 2, for each attribute value of the new record, compute $P(x_i \mid c)$ from the counts inside class c.
4. Step 3, score each class: $P(c) \prod_i P(x_i \mid c)$.
5. Step 4, choose the class with the largest score; divide by the sum of scores for probabilities.
6. Example on the 9-day table, new day: shampoo Yes, raining No. Class Yes scores $\frac{3}{9} \cdot \frac{3}{3} \cdot \frac{3}{3} = 0.3333$; class No scores $\frac{6}{9} \cdot \frac{2}{6} \cdot \frac{3}{6} = 0.1111$.
7. Normalised: $P(\text{Yes} \mid x) = 0.75$, $P(\text{No} \mid x) = 0.25$. Predicted class: Yes (go to the market).
8. Zero counts: add 1 to each count (Laplace smoothing) or use the m-estimate.

#### Q4. Explain decision tree classification with the information gain measure, and describe the confusion matrix for checking the classifier. (15 marks, topic 4.2)

1. Definition: classification is supervised learning whose output is a category.
2. Train and test: split 80% train and 20% test; train on the first, measure on the second.
3. Draw Fig 4.3 (train and test flow of six boxes).
4. Decision tree: nodes test variables, branches are outcomes, leaves give classes. Parts: root, internal nodes, branches, leaves.
5. Entropy and information gain as the formulas; pure node has entropy 0.
6. Worked example: 9 days, $H(S) = 0.9183$; $IG(\text{Shampoo}) = 0.3789$, $IG(\text{Raining}) = 0.2516$; shampoo is the root.
7. Draw Fig 4.4 (the resulting tree).
8. Pruning and its purpose.
9. Confusion matrix: TP, FN, FP, TN; accuracy, precision, recall, F1.
10. Illustrative example: TP 40, FN 10, FP 5, TN 45 gives accuracy 85%, precision 88.9%, recall 80%.
11. Measure on test data, not training data.
12. If asked as 7.5 + 7.5: (a) = points 4-8 (tree and gain); (b) = points 1-3 and 9-11 (evaluation).

#### Q5. What do you mean by regression? Explain its types. Also differentiate between linear and logistic regression. (10 marks, May 2025 Q3(b))

1. Definition: regression is supervised learning with a numerical output; it fits a function that predicts y from x.
2. Simple linear regression: $\hat{y} = \beta_0 + \beta_1 x$, least squares coefficients as in 4.3.
3. Multiple linear regression: several predictors; an interaction effect means one predictor changes the effect of another.
4. Non-linear regression: polynomial or spline when the points follow a curve.
5. Penalised regression: ridge and lasso add a penalty on large coefficients.
6. Component-based: principal component regression and partial least squares.
7. Logistic regression: score $z = \beta_0 + \beta_1 x$ passed through the sigmoid $\sigma(z) = \frac{1}{1+e^{-z}}$.
8. Draw Fig 4.6 (types of regression tree).
9. Differences table: output (number against probability and class), function (line against sigmoid), task (regression against classification), example (marks against pass or fail), error measure (RMSE and adjusted R-squared against accuracy and confusion matrix).
10. Note that logistic regression has "regression" in its name but is a classifier.
11. If asked as 5 + 5: (a) = points 1-6; (b) = points 7-10.

#### Q6. Consider the data set D: T100 {A, C, D}, T200 {B, C, E}, T300 {A, B, C, E}, T400 {B, E}. Given minimum support 50% and minimum confidence 50%, apply the Apriori algorithm, find the frequent itemsets and generate the association rules. (10 marks, May 2025 Q4(a))

1. Support count needed: 50% of 4 transactions = 2.
2. Step 1, 1-itemsets: A 2, B 3, C 3, D 1 (drop), E 3.
3. Step 2, 2-itemsets from A, B, C, E: AC 2, BC 2, BE 3, CE 2 frequent; AB 1, AE 1 dropped.
4. Step 3, 3-itemsets: prune ABC (AB infrequent), ABE (AB and AE infrequent) and ACE (AE infrequent) before counting; count BCE, whose pairs BC, BE, CE are all frequent: count 2, keep.
5. Frequent itemsets: A, B, C, E, AC, BC, BE, CE, BCE.
6. Rules: confidence = support(whole) divided by support(antecedent). For {A, C}: A gives C 2/2 = 100%, C gives A 2/3 = 66.7%.
7. For {B, E}: B gives E 3/3 = 100%, E gives B 100%.
8. For {B, C, E} (support 2): BC gives E 100%; CE gives B 100%; BE gives C, B gives CE, C gives BE, E gives BC each 66.7%.
9. Remaining rules from {B, C} and {C, E}: B gives C, C gives B, C gives E, E gives C, each 66.7%.
10. All 14 rules have confidence at least 50%, so all are strong.
11. At min_conf 80%: only A gives C, B gives E, E gives B, BC gives E, CE gives B remain.
12. Show the 14-row table with rule, support, confidence, and the Apriori steps as a short flow (Fig 4.11).
13. If asked as 5 + 5: (a) = points 1-5; (b) = points 6-12.

#### Q7. For the given data, compute two clusters using K-means clustering where the initial cluster centres are (1.0, 1.0) and (5.0, 7.0). Execute for two iterations. Data: R1 (1, 1), R2 (1.5, 2), R3 (3, 4), R4 (5, 7), R5 (3.5, 5), R6 (4.5, 5), R7 (3.5, 4.5). (7 marks, May 2025 Q6(b))

1. k = 2 clusters; Euclidean distance to each centre.
2. Iteration 1 distances: R1 to C1 0 and to C2 7.211; R2 1.118 and 6.103; R3 3.606 and 3.606 (tie, placed in C1); R4 7.211 and 0; R5 4.717 and 2.500; R6 5.315 and 2.062; R7 4.301 and 2.915.
3. Iteration 1 clusters: C1 = {R1, R2, R3}, C2 = {R4, R5, R6, R7}.
4. New centres after iteration 1: C1 = (1.83, 2.33), C2 = (4.125, 5.375).
5. Iteration 2 distances: R1 1.572 and 5.376; R2 0.471 and 4.276; R3 2.034 and 1.777; R4 5.640 and 1.846; R5 3.145 and 0.729; R6 3.771 and 0.530; R7 2.734 and 1.075.
6. Iteration 2 clusters: C1 = {R1, R2}, C2 = {R3, R4, R5, R6, R7}.
7. New centres after iteration 2: C1 = (1.25, 1.5), C2 = (3.9, 5.1).
8. Draw Fig 4.9 (the seven points with the two final centres).
9. Note the tie rule used for R3.
10. Algorithm steps in one line: assign, move centres to means, repeat.
11. If asked as 7 marks: points 1-9 with the two distance tables.

#### Q8. Explain clustering. Describe the hierarchical clustering method and differentiate clustering from classification. (15 marks, topic 4.4)

1. Definition: clustering is unsupervised; it divides unlabelled records into groups that are similar inside.
2. Hard and soft clustering.
3. Draw Fig 4.7 (clustering methods tree: partitioning, hierarchical, density-based, distribution, fuzzy).
4. k-means: definition, the objective WCSS, steps.
5. Draw Fig 4.8 (k-means flowchart).
6. Limitations of k-means: k must be given, initial centres matter, outliers, round groups only.
7. Hierarchical clustering: each point starts as its own cluster, the two closest are merged, the result is a tree; cut the tree for the number of clusters.
8. Draw Fig 4.10 (merge steps, then cut).
9. Other methods: DBSCAN (density, any shape), EM with GMM, fuzzy c-means, affinity propagation.
10. Applications: segmentation, cancer cell identification, search results, land use.
11. Clustering against classification: labels, output, quality check, examples (table).
12. If asked as 7.5 + 7.5: (a) = points 1-6; (b) = points 7-11 with the table.

#### Q9. Explain association rule mining with the measures support, confidence and lift, and explain collaborative filtering. (15 marks, topic 4.5)

1. Definition: association rule mining finds frequent patterns in transactions and writes rules "if A then B".
2. Market basket example: the 5-transaction table of the notes.
3. Support of X: count of transactions with X divided by N.
4. Confidence of X gives Y: support of X and Y divided by support of X.
5. Lift of X gives Y: confidence divided by support of Y; the three cases 1, above 1, below 1.
6. Computed values: Bread gives Milk: support 0.60, confidence 0.75, lift 0.9375; Diapers gives Beer: lift 1.25.
7. Apriori: count 1-itemsets, prune by support, build candidates, drop those with an infrequent subset, repeat, then rules.
8. Draw Fig 4.11 (Apriori flow).
9. Collaborative filtering: user-based and item-based, with the orange and apple idea.
10. Draw Fig 4.12 (the two kinds side by side).
11. Uses in marketing: store layout, catalogue design, cross marketing, add-on emails.
12. If asked as 7.5 + 7.5: (a) = points 1-8; (b) = points 9-11.

#### Q10. Explain graph analysis: degree centrality, shortest path and PageRank. Compute PageRank for two iterations on a 3-node graph with edges A to B, A to C, B to C and C to A (d = 0.85, start PR = 1). (15 marks, topic 4.6)

1. Definition: a graph has nodes and edges; graph analysis uses the link structure.
2. Terms: directed and undirected edges, degree, in-degree, out-degree, path.
3. Draw Fig 4.13 (the 3-node directed graph).
4. Degree centrality: edges at a node; C has in-degree 2.
5. Shortest path: fewest edges; from A to C it is one edge.
6. PageRank formula: $PR(A) = (1-d) + d\sum \frac{PR(T_i)}{C(T_i)}$, d = 0.85.
7. Iteration 1: PR(A) = 1.000, PR(B) = 0.575, PR(C) = 1.425.
8. Iteration 2 from the iteration 1 values: PR(A) = 1.361, PR(B) = 0.575, PR(C) = 1.064.
9. Interpretation: A ranks highest after two iterations because C, a high-scored node, links only to A.
10. Community detection: groups of nodes densely linked inside; draw Fig 4.14 with the three questions.
11. Tools: Pregel, Giraph, GraphX, Neo4j.
12. If asked as 7.5 + 7.5: (a) = points 1-5; (b) = points 6-11.

#### Q11. Explain the working of the following phases of MapReduce with an example: (i) Map phase (ii) Shuffle and sort phase (iii) Reducer phase.

1. Intro: MapReduce runs a job in phases that pass (key, value) pairs; the input is split and each split goes to one map task.
2. Map phase: the user's map function runs once per record and emits zero, one or many (key, value) pairs. Example: "deer bear river" gives (deer,1), (bear,1), (river,1).
3. Map phase, map output: the pairs are written to the map node's local disk, not to HDFS.
4. Shuffle and sort phase: the framework sends each key's pairs to one reducer (hash of key mod number of reducers), groups all values of a key, and sorts the keys.
5. Draw Fig 4.15 (word count with combiner and partitioner): the map column and the shuffle column with real pairs; the values for bear are [1,1], for car [1,1,1] (without a combiner).
6. Reducer phase: the reduce function gets (key, list of values) once per key and sums them. Example: bear = 1 + 1 = 2, car = 1 + 1 + 1 = 3, deer = 2, river = 2.
7. Output: the reducer writes (key, value) pairs to HDFS, one file per reducer. Final result for the three lines: (bear, 2), (car, 3), (deer, 2), (river, 2).
8. Optional combiner: a local reducer on the map node; for car it turns (car,1), (car,1) into (car,2) before the shuffle, so 9 mapper pairs become 8. It must not change the final answer.
9. Conclusion: the map phase spreads the work, the shuffle and sort phase groups the data by key, and the reducer phase aggregates each group.
10. If asked as 4 + 4: (a) = map phase, then shuffle and sort (points 1-5); (b) = reducer phase with the example and output (points 6-7).

#### Q12. Explain how data analysis tasks such as counting, searching, sorting and joins are written as MapReduce jobs. Name the role of the mapper, the combiner and the reducer in each.

1. Intro: an analysis task becomes a MapReduce job once the key and the value are chosen for each record.
2. Counting or summing: the mapper emits (item, 1) or (item, amount); the reducer sums each key; the combiner can be the same sum to cut network traffic.
3. Searching or filtering: a map-only job. The mapper writes only matching records; there is no reducer and no combiner.
4. Sorting: the mapper emits the field value as the key; an identity reducer writes the records out; the shuffle does the sort.
5. Joins: reduce-side join. The mapper tags each record with its source table and emits the join column as the key; the reducer pairs records of different tables that share the key.
6. Combiner rule: it helps only when the operation is associative and commutative. A mean fails: a combiner that outputs averages gives 4.5 instead of 4 for values 2, 4, 6 split as (2, 4) and (6).
7. Correct mean: the combiner emits (sum, count); the reducer computes total sum divided by total count.
8. Secondary sort: if values must arrive in order, use a composite key (for example sensor id and time), partition and group by the first part only.
9. Compression: the posting list stores d-gaps, and Golomb or gamma codes shrink them; compression trades CPU time for disk and network.
10. If asked as 7.5 + 7.5: (a) = counting, searching and sorting (points 1-4); (b) = joins, combiner rule and mean (points 5-7).

#### Q13. What is a MapReduce workflow? Explain chain and DAG workflows, JobControl, ChainMapper and ChainReducer, and Apache Oozie.

1. Definition: a set of MapReduce jobs where one job's output directory is the next job's input.
2. Why: one job makes one pass over the data; multi-step pipelines and iterative algorithms need several jobs.
3. Chain: jobs run one after another. Draw Fig 4.16 (three jobs in a chain with HDFS directories between them).
4. DAG: some jobs have no dependency and run in parallel; a job waits for all its parents. Draw Fig 4.17 (two parallel jobs feeding one job).
5. Driver program and counters: an ordinary program submits jobs in a loop, reads a counter (for example, nodes still at infinite distance) and stops when it is zero.
6. JobControl: a Hadoop class that holds jobs with their dependencies and submits each one after its parents succeed.
7. ChainMapper and ChainReducer: several mapper functions in one map task, or a reducer followed by mappers; no HDFS write between the steps.
8. Apache Oozie: a workflow is a DAG of action nodes (MapReduce, Hive, Pig, shell) and control nodes (start, end, fork, join, decision, kill). Draw Fig 4.18 (coordinator, workflow, action).
9. Coordinator: starts a workflow on a time schedule or when input data arrives.
10. Example: word count, then invert and sort by count, then a map-only filter for counts above 2; output 3 car.
11. If asked as 4 + 4: (a) = chain, DAG and driver (points 1-5); (b) = JobControl, ChainMapper and Oozie (points 6-9).

#### Q14. Explain the anatomy of a MapReduce job run on YARN, with a neat diagram.

1. Intro: five entities take part: client, YARN ResourceManager, YARN NodeManagers, the MapReduce application master, and HDFS.
2. Draw Fig 4.19 (five boxes with one role each) and Fig 4.20 (numbered arrows for the main steps).
3. Job submission: the client asks for a new application ID, checks the output directory, computes the input splits, copies the JAR, configuration and splits to HDFS, and calls submitApplication().
4. Job initialisation: the scheduler allocates a container; the NodeManager launches the MRAppMaster; it creates the task objects, one map task per split, and the reduce tasks set by mapreduce.job.reduces.
5. Uber task: a small job may run completely inside the application master's JVM.
6. Task assignment: map requests come first; reduce requests are made after 5 percent of maps finish (10 maps of 200).
7. Task execution: the container is started through the NodeManager; YarnChild runs in its own JVM, localises the resources, and runs the map or reduce task.
8. Progress and completion: the client polls once per second; the application master marks the job complete and cleans up.
9. Shuffle and sort inside the run: spill, sort and merge on the map side; copy and merge on the reduce side (Fig 4.21).
10. Failures: a task is retried up to 4 times; a lost NodeManager's map output must be rerun; the application master and the ResourceManager failures are recovered.
11. If asked as 7.5 + 7.5: (a) = submission, initialisation and task assignment (points 1-6); (b) = task execution, progress, completion and failures (points 7-10).

#### Q15. Describe classic MapReduce (MapReduce 1): its architecture, job run and failures. Compare it with YARN.

1. Definition: one JobTracker schedules and monitors all jobs; TaskTrackers run tasks in fixed map and reduce slots.
2. Draw Fig 4.23 (JobTracker at the root, two TaskTrackers, a child JVM under each).
3. JobTracker: accepts jobs, splits them into tasks, assigns tasks to free slots, tracks progress.
4. TaskTracker: a worker with fixed slots; each task runs in its own child JVM.
5. Job run: submission, job creation and queueing, heartbeat from a TaskTracker, task reply, task start, progress up the chain, completion. Draw Fig 4.24 (seven steps, top to bottom).
6. Example: 10 nodes with 2 map slots each give 20 concurrent maps; 100 splits need 5 waves.
7. Failures: task failure is retried up to 4 times; TaskTracker failure makes the JobTracker rerun its tasks elsewhere; JobTracker failure makes all running jobs fail (Fig 4.25).
8. Limits: the JobTracker does all scheduling and monitoring, so it is a bottleneck; fixed slots leave capacity unused.
9. YARN: the ResourceManager handles resources, one application master per job handles the job, and containers replace fixed slots.
10. If asked as 7.5 + 7.5: (a) = architecture, job run and example (points 1-6); (b) = failures, limits and comparison with YARN (points 7-9).

â†‘ top
