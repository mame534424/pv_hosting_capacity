# Method sheet (draft, not yet approved by supervisor)

## Question
How much more PV can the 15 kV, 34-bus BATA feeder host with smart-inverter Volt-VAr control?

## Hosting capacity definition
The largest total PV (AC kW) that can be added without creating a new limit
violation or making an existing one worse, compared with the no-PV case at the
same load level.

## Limits
| Check | Limit |
|---|---|
| Upper voltage | 1.05 pu (compare with 1.10 pu) |
| Lower voltage | 0.95 pu; violations that exist without PV are reported separately |
| Line current | Conductor rating (to be collected) |
| Reverse power at substation | Recorded, but not a limit |

## Model
- OpenDSS, run from Python
- Balanced three-phase, snapshot load flow (no time series)
- Constant-power loads
- Substation voltage 1.00 pu (assumption, to be confirmed)

## Cases
- Load: 30%, 50%, 70%, 100% of peak
- PV location: (A) all at bus 34, (B) spread across several buses (to be chosen)
- PV step: 50 kW until the first violation

## Inverter
- Baseline: unity power factor (Q = 0)
- Inverter rating: 1.1 x PV AC kW, in both cases
- Volt-VAr (based on IEEE 1547-2018 Category B defaults), Q as % of inverter rating:

| Voltage (pu) | 0.92 | 0.98 | 1.02 | 1.08 |
|---|---|---|---|---|
| Q | +44% (inject) | 0 | 0 | -44% (absorb) |

- Sensitivity: full absorption at 1.05 pu instead of 1.08 pu

## Outputs for each case
Hosting capacity, limiting constraint and bus, voltage profile, P and Q losses,
maximum line loading, inverter Q.

## Out of scope
PID control, harmonics, protection, batteries, Volt-Watt.