"""Print audit tables for provid-lab."""
import sys
sys.path.insert(0, ".")
from provid_lab import *

print("== Census ==")
print(f"videos={VIDEOS} models={MODELS} domains={DOMAINS} cells={cells()}")
print(f"balanced cell (toy, unstated)={balanced_cell_size()} videos")
print(f"issues/video > {issues_per_video_lower()} ~ {float(issues_per_video_lower()):.3f}")
print(f"issues/cell  > {issues_per_cell_lower()}")
print(f"train/bench  > {train_to_bench_lower()} ~ {float(train_to_bench_lower()):.2f}x")

print("\n== Human ratio ==")
print(f"scope/human={HUMAN_RATIO}={float(HUMAN_RATIO):.3f} gap={human_gap()}={float(human_gap()):.3f}")

print("\n== Critic gains: relative vs points reading ==")
for name, g in [("F1", F1_GAIN), ("M-score", MSCORE_GAIN)]:
    print(f"{name}: gain={float(g)*100:.2f}%  baseline cap relative="
          f"{float(baseline_cap_relative(g))*100:.2f}%  points="
          f"{float(baseline_cap_points(g))*100:.2f}%")
print(f"gain ratio F1/M = {gain_ratio()} ~ {float(gain_ratio()):.3f}")
