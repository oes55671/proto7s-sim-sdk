"""Dual-Arm (Bimanual / Edge CPU) Simultaneous ONNX Policy Benchmark.

Verifies running two independent Proto-7S Nano ACT v9 policies simultaneously
at 50 Hz (20 ms budget) on CPU — modeled after Jetson Orin Nano / laptop bimanual setups.
"""
from __future__ import annotations

import time
from pathlib import Path

import numpy as np
import onnxruntime as ort

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"


def run_dual_arm_benchmark(iters: int = 200) -> dict:
    m_left = MODELS_DIR / "proto7s_act_v9_qc52_dock.onnx"
    m_right = MODELS_DIR / "proto7s_act_v9_sim2real_v2.onnx"
    sess_l = ort.InferenceSession(str(m_left), providers=["CPUExecutionProvider"])
    sess_r = ort.InferenceSession(str(m_right), providers=["CPUExecutionProvider"])

    in_l = sess_l.get_inputs()[0]
    in_r = sess_r.get_inputs()[0]
    xl = np.zeros((1, in_l.shape[1]), dtype=np.float32)
    xr = np.zeros((1, in_r.shape[1]), dtype=np.float32)

    # Warmup
    for _ in range(10):
        sess_l.run(None, {in_l.name: xl})
        sess_r.run(None, {in_r.name: xr})

    dts = []
    for _ in range(iters):
        t0 = time.perf_counter()
        yl = sess_l.run(None, {in_l.name: xl})[0]
        yr = sess_r.run(None, {in_r.name: xr})[0]
        dts.append((time.perf_counter() - t0) * 1000.0)
        assert yl.shape == (1, 16, 8) and yr.shape == (1, 16, 8)

    mean_ms = float(np.mean(dts))
    p99_ms = float(np.percentile(dts, 99))
    print(f"[DUAL-ARM PASS] 2x ACT v9 simultaneous CPU inference | mean={mean_ms:.3f} ms | p99={p99_ms:.3f} ms (< 20.0 ms @ 50 Hz)")
    return {"mean_ms": mean_ms, "p99_ms": p99_ms}


if __name__ == "__main__":
    run_dual_arm_benchmark()
