"""30-second public SDK benchmark for Proto-7S Nano REV 3.2 CPU ONNX ACT v9 policies."""
from __future__ import annotations
import time
from pathlib import Path
import numpy as np
import onnxruntime as ort

SDK_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = SDK_ROOT / "models"


def main() -> None:
    models = sorted(MODELS_DIR.glob("*.onnx"))
    assert models, f"No ONNX models found in {MODELS_DIR}"
    print(f"Proto-7S Nano REV 3.2 Public SDK — Benchmarking {len(models)} ONNX policies on CPU\n")
    for p in models:
        sess = ort.InferenceSession(str(p), providers=["CPUExecutionProvider"])
        inp = sess.get_inputs()[0]
        in_dim = inp.shape[1]
        x = np.zeros((1, in_dim), dtype=np.float32)
        for _ in range(20):
            sess.run(None, {inp.name: x})
        t0 = time.perf_counter()
        n = 500
        for _ in range(n):
            out = sess.run(None, {inp.name: x})[0]
        ms = (time.perf_counter() - t0) * 1000.0 / n
        assert out.shape == (1, 16, 8) and np.all(np.isfinite(out))
        print(f"  [PASS] {p.name:36s} | obs={in_dim:2d} -> chunk={out.shape} | {ms:.3f} ms ({1000.0/ms:7.0f} Hz)")
    print("\nALL PUBLIC SDK ONNX POLICIES VERIFIED!")


if __name__ == "__main__":
    main()
