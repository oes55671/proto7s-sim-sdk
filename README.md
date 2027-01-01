# Proto-7S Nano — Public Simulation & AI SDK (`proto7s-sim-sdk`)

[![SDK CI](https://github.com/oes55671/proto7s-sim-sdk/actions/workflows/main.yml/badge.svg)](https://github.com/oes55671/proto7s-sim-sdk/actions/workflows/main.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![ROS 2](https://img.shields.io/badge/ROS_2-Humble%20%7C%20Jazzy-22314E.svg)](urdf/proto7s_nano_rev3.urdf)
[![LeRobot](https://img.shields.io/badge/LeRobot-v2.1%20Parquet-F59E0B.svg)](https://proto-7s-nano.web.app/en.html)

> **Pre-Prototype Open-Source SDK** for [Proto-7S Nano REV 3.2](https://proto-7s-nano.web.app/en.html) — a 7-DoF hybrid desktop manipulator (lower `J1–J4` RobStride QDD + coaxial J2 counterbalance spring, upper `J5–J7` geared servos, ROS 2 & LeRobot v2.1).
>
> **Note**: Physical EVT Unit #1 has not been built yet. This public SDK contains only open simulation assets, ROS 2 URDF/SRDF, and 6 self-normalized CPU ONNX `ACT v9` policies so researchers can inspect and benchmark the platform in 30 seconds. Proprietary mechanical STEP/PCB/firmware files remain private.

<p align="center">
  <img src="assets/preview_qc52_dock.jpg" alt="Proto-7S Nano QC52 Auto-Docking Studio Render" width="48%" />
  <img src="assets/preview_poweroff_drop.jpg" alt="Proto-7S Nano Power-Off Drop Mitigation Split-Screen" width="48%" />
</p>

## 30-Second Quickstart

```bash
pip install onnxruntime numpy
python examples/quickstart_benchmark.py
```

## Included Assets
- `urdf/proto7s_nano_rev3.urdf` & `urdf/proto7s_nano.srdf` — ROS 2 / MoveIt 2 kinematic model (`R600.0 mm`, `7-DoF`, `STS3215 @ 7.4V = ~0.49 Nm rated / 1.91 Nm stall`) + **built-in `wrist_cam_link` & `overhead_cam_link` frames** (Isaac Lab / MuJoCo RGB-D ready)
- `docs/QC52_CUSTOM_HAND_INTERFACE.md` — Open `4×M4` (`Ø38.0 mm` PCD) mechanical & 8-pin pogo electrical spec for custom research hands
- `models/*.onnx` (with external `.onnx.data` weights) — 6 self-normalized `ACT v9` CPU ONNX policies (`qc52_dock`, `wipe_surface`, `drawer`, `peginhole`, `sim2real_v2`, `stack_blocks`)
- `examples/quickstart_benchmark.py` & `examples/dual_arm_benchmark.py` — Single-arm & **bimanual 2-arm simultaneous CPU ONNX** verifiers (`pytest 6/6 PASS`)
- `assets/*.jpg` — 1080p60 MuJoCo studio frames (QC52 auto-docking & power-off drop mitigation split-screen)

## Benchmark Summary (MuJoCo 1 ms Simulation · 20-Seed Closed-Loop)
| Task | ONNX Model | 20-Seed Success | Mean CPU Latency (ORT) |
| :--- | :--- | :---: | :---: |
| QC52 Auto-Docking | `proto7s_act_v9_qc52_dock.onnx` | **20/20 (100%)** | ~0.06 ms |
| Compliant Surface Wiping | `proto7s_act_v9_wipe_surface.onnx` | **20/20 (100%)** | ~0.06 ms |
| Articulated Drawer Opening | `proto7s_act_v9_drawer.onnx` | **19/20 (95%)** | ~0.06 ms |
| Precision Peg-in-Hole | `proto7s_act_v9_peginhole.onnx` | **18/20 (90%)** | ~0.06 ms |
| Sim2Real Full-DR Transfer (v2) | `proto7s_act_v9_sim2real_v2.onnx` | **17/20 (85%)** | ~0.06 ms |
| 2-Block Stacking | `proto7s_act_v9_stack_blocks.onnx` | **16/20 (80%)** | ~0.06 ms |

*All 6 policies run zero-shot on CPU via `onnxruntime` (`~0.058–0.069 ms` per forward pass) with 0 joint torque violations in MuJoCo 1 ms RK4 closed-loop evaluation.*

## Links & Contact
- Overview & 1080p60 Simulation Demos: https://proto-7s-nano.web.app/en.html
- Feedback / Research Inquiries: `oheunsung432@gmail.com`
- License: MIT
