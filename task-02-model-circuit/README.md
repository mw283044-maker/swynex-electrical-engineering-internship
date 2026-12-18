# SWYNEX Task 02 - Model Circuit

Electrical Engineering Internship - Waheed - Intern ID SWX-2026-008305

## Model
Ideal low-voltage resistor network: DC source Vs (voltage_v) in series with R (resistance_ohm) feeding load RL (load_ohm) to ground. See simulation-schematic.png and circuit.net.

Equations: I=Vs/(R+RL), Vload=Vs*RL/(R+RL), VR=Vs*R/(R+RL), P=V*I. Units: V, ohm, A, W.

## Workflow
Original supplied practice-data.csv (24 synthetic cases) -> circuit_model.py simulator -> simulation-results.csv. Run: python3 circuit_model.py

## Assumptions and limitations
Ideal source/wires, constant resistance, tolerance_pct recorded but not applied in nominal model (Task 3), no temperature/parasitics. Educational simulated work only, not physical design/safety guidance. Voltage limited to 0-24V in code.

## Validation
validation.csv: 5 cases, normal, missing input, constraint violation, KVL check. All PASS with evidence in simulation-results.csv.
