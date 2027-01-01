# QC52 Custom Hand & End-Effector Mounting Interface (Open Specification)

> **Purpose**: Enables robotics labs building custom grippers, tactile fingers, or multi-fingered hands to design a drop-in adapter for Proto-7S Nano (and future Proto-7S Pro) without reverse-engineering the wrist flange. *(Internal quick-change locking mechanism CAD remains proprietary.)*

## 1. Mechanical Bolt Pattern
- **Flange Outer Diameter**: `Ø52.0 mm`
- **Mounting Pattern**: `4 × M4` tapped holes on **`Ø38.0 mm` PCD** (`45°, 135°, 225°, 315°`)
- **Center Alignment Boss**: `Ø20.0 mm` (`H7/g6` slip fit, depth `3.0 mm`)
- **Anti-Rotation Dowel Pin**: `1 × Ø4.0 mm` at `0°` on `Ø38.0 mm` PCD
- **URDF Reference Frame**: `qc52_flange` → `tcp_link` (`+55.0 mm` along `+Z`)

## 2. Electrical Pass-Through (8-Pin Spring Pogo Interface · Pre-EVT Design Target)
| Pin | Signal | Nominal Spec | Notes |
| :-: | :--- | :--- | :--- |
| 1–2 | `V_BUS_24V` | `24.0 V DC` (max `3.0 A` fused) | For custom motorized hands / vacuum pump |
| 3–4 | `V_SERVO_7V4` | `7.4 V DC` (max `2.5 A`) | Direct bus for Feetech STS3215 / Dynamixel-class servos |
| 5–6 | `GND` | Common return | Star-grounded to MainBoard v2.2 |
| 7 | `UART_DATA` | Half-duplex `1 Mbps` TTL | Shared wrist servo bus (ID `0x08–0x0F` reserved for custom hands) |
| 8 | `TOOL_ID` | Analog resistor ID (`3.3 V` pull-up) | Auto-detects attached hand/tool on dock |

*Note: Physical docking repeatability and contact resistance will be measured and published on EVT Unit #1.*
