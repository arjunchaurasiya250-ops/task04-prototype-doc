# Task 04 — Virtual Sensor Monitor

## Overview
This project documents a virtual Arduino Uno sensor monitor using synthetic data. No physical hardware was tested.

## Folder Structure
- PROTOTYPE-DOC.md — Wiring, data flow and limitations
- simulator.py — Simulator from Task 03
- data/ — Practice data and data dictionary
- tests/ — Documentation verification
- output/validation.csv — Verification results
- evidence/ — Screenshots of the three checks

## Virtual Wiring
- Voltage sensor → A0
- Current sensor → A1
- Temperature sensor → A2
- Power → 5V and GND

## Validation
- T01 — Wiring verification
- T02 — Data flow verification
- T03 — Limitations verification

## Limitations
Hardware accuracy, calibration, power stability and real serial communication remain unverified.