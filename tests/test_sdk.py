from __future__ import annotations
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import onnxruntime as ort

ROOT = Path(__file__).resolve().parent.parent
URDF_PATH = ROOT / "urdf" / "proto7s_nano_rev3.urdf"
SRDF_PATH = ROOT / "urdf" / "proto7s_nano.srdf"
MODELS_DIR = ROOT / "models"

EXPECTED_MODELS = [
    "proto7s_act_v9_qc52_dock.onnx",
    "proto7s_act_v9_wipe_surface.onnx",
    "proto7s_act_v9_drawer.onnx",
    "proto7s_act_v9_peginhole.onnx",
    "proto7s_act_v9_sim2real_v2.onnx",
    "proto7s_act_v9_stack_blocks.onnx",
]


def test_urdf_kinematics_and_sts3215_limits():
    assert URDF_PATH.exists(), "URDF file missing"
    tree = ET.parse(URDF_PATH)
    root = tree.getroot()
    joints = {j.attrib["name"]: j for j in root.findall("joint")}
    for i in range(1, 8):
        jname = f"joint{i}"
        assert jname in joints, f"Missing {jname}"
        assert joints[jname].attrib["type"] == "revolute"

    # Verify wrist STS3215 @ 7.4V stall effort = 1.91 Nm
    for jname in ("joint5", "joint6", "joint7"):
        lim = joints[jname].find("limit")
        assert lim is not None
        assert abs(float(lim.attrib["effort"]) - 1.91) < 1e-3


def test_srdf_valid_xml():
    assert SRDF_PATH.exists(), "SRDF file missing"
    root = ET.parse(SRDF_PATH).getroot()
    assert root.tag == "robot"
    assert len(root.findall("group")) >= 1


def test_all_six_onnx_models_inference_and_latency():
    for fname in EXPECTED_MODELS:
        mpath = MODELS_DIR / fname
        assert mpath.exists(), f"Missing model: {fname}"
        sess = ort.InferenceSession(str(mpath), providers=["CPUExecutionProvider"])
        inp = sess.get_inputs()[0]
        in_dim = inp.shape[1]
        x = np.zeros((1, in_dim), dtype=np.float32)

        # Warmup + timed runs
        y = sess.run(None, {inp.name: x})[0]
        assert y.shape == (1, 16, 8), f"{fname} unexpected shape {y.shape}"
        assert np.all(np.isfinite(y)), f"{fname} produced non-finite values"

        t0 = time.perf_counter()
        for _ in range(50):
            sess.run(None, {inp.name: x})
        mean_ms = (time.perf_counter() - t0) * 1000.0 / 50.0
        assert mean_ms < 5.0, f"{fname} too slow on CPU: {mean_ms:.3f} ms"


def test_no_proprietary_hardware_files_leaked():
    forbidden_exts = {".step", ".stp", ".kicad_pcb", ".kicad_sch", ".gbr", ".ino"}
    for p in ROOT.rglob("*"):
        if p.is_file():
            assert p.suffix.lower() not in forbidden_exts, f"Proprietary file leaked: {p}"


def test_urdf_camera_mount_frames():
    root = ET.parse(URDF_PATH).getroot()
    links = {l.attrib["name"] for l in root.findall("link")}
    assert "wrist_cam_link" in links, "Missing wrist_cam_link in URDF"
    assert "overhead_cam_link" in links, "Missing overhead_cam_link in URDF"


def test_qc52_custom_hand_interface_doc_and_dual_arm_benchmark():
    doc = ROOT / "docs" / "QC52_CUSTOM_HAND_INTERFACE.md"
    assert doc.exists(), "Missing QC52 custom hand mounting spec"
    assert "Ø38.0 mm" in doc.read_text(encoding="utf-8")

    import sys
    sys.path.insert(0, str(ROOT / "examples"))
    from dual_arm_benchmark import run_dual_arm_benchmark
    res = run_dual_arm_benchmark(iters=50)
    assert res["mean_ms"] < 5.0 and res["p99_ms"] < 10.0
