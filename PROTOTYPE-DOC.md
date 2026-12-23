# Prototype Documentation: Virtual Sensor Monitor

**Status: design on paper only. Nothing was built or tested on real hardware.**
All data is synthetic (fictional practice case).

## 1. Purpose and scope
Document how the simulated sensor monitor would be wired if it were built,
and what cannot be verified without physical deployment.

## 2. Virtual components (assumed, not purchased or tested)
| Part | Role |
|------|------|
| Arduino Uno (virtual) | Microcontroller: reads sensors, sends data over USB serial |
| Voltage sensor | Voltage-divider module, analog output |
| Current sensor | ACS712-type module, analog output |
| Temperature sensor | LM35-type sensor, analog output |
| PC running `simulator.py` | Receives rows and assigns NORMAL / ALERT / INVALID |

## 3. Virtual wiring
| Sensor | Sensor pin | Arduino pin | Notes |
|--------|-----------|-------------|-------|
| voltage | VCC | 5V | power |
| voltage | GND | GND | common ground |
| voltage | OUT | A0 | analog signal |
| current | VCC | 5V | power |
| current | GND | GND | common ground |
| current | OUT | A1 | analog signal |
| temperature | +Vs | 5V | power |
| temperature | GND | GND | common ground |
| temperature | Vout | A2 | analog signal |
| Arduino USB | USB | PC USB port | power (5 V) and serial data (9600 baud) |

## 4. Signal conversion (assumed)
- ADC reading: 0 to 1023 (10-bit, 0 to 5 V).
- Scaled value: `value = reading / 1023 * 100`, giving the 0-100 range used in
  the data and in the simulator range check.
- Real sensors need calibration; no calibration was done here.
## 5. Wiring diagram (virtual, text form)

```
                 +---------------------+
 Voltage sensor  |                     |
  VCC ---------- | 5V                  |
  GND ---------- | GND                 |
  OUT ---------- | A0                  |
                 |                     |
 Current sensor  |    Arduino Uno      |
  VCC ---------- | 5V                  |        USB cable
  GND ---------- | GND                 | ================== PC
  OUT ---------- | A1                  |   (power + serial)   simulator.py
                 |                     |
 Temp sensor     |                     |
  +Vs ---------- | 5V                  |
  GND ---------- | GND                 |
  Vout --------- | A2                  |
                 +---------------------+
```
All GND pins share one common ground. All sensors run on 5 V.

## 6. Data flow (original to output)
1. Sensor outputs an analog voltage.
2. Arduino ADC converts it to a reading (0-1023).
3. Firmware scales it to 0-100 and sends one CSV row over serial.
4. PC adds the timestamp and saves rows as `practice-data.csv`.
5. `simulator.py` validates each row and assigns a state.
6. Results are saved to `output/<input-name>-result.csv`.

## 7. How the data fields map to the hardware (assumed)
| Field | Source |
|-------|--------|
| sample_id | counter in firmware or PC script |
| timestamp | PC clock (the Uno has no real-time clock) |
| sensor | which pin was read: A0 voltage, A1 current, A2 temperature |
| value | scaled ADC reading (0-100) |
| threshold | limit configured in software |
| status | record status set by the PC script |
## 8. Limitations

This prototype is a paper design using synthetic data. No physical hardware was connected or tested.

Without hardware, we cannot verify:

- Sensor accuracy or calibration.
- Actual voltage and current measurements.
- Electrical noise and unstable readings.
- Power supply stability.
- Wiring mistakes or loose connections.
- Real USB serial communication and timing.
- Sensor response time and reliability.

The simulator can validate CSV data and assign NORMAL, ALERT, or INVALID states. These results do not establish real-world hardware performance.
