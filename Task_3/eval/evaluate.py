"""Run from the project root: python -m eval.evaluate (uses the real Gemini API)."""
import json, os, time
from pathlib import Path

from app.main import analyze_resume

golden = json.loads(Path(__file__).with_name("golden.json").read_text())
pause = float(os.getenv("EVAL_PAUSE_SECONDS", "5"))  # stay under rate limits

for version in ("v1", "v2"):
    tp = fp = fn = 0
    diffs = []
    for i, case in enumerate(golden, 1):
        runs = []
        for _ in range(2):
            runs.append(analyze_resume(case["resume"], case["job"], "eval", version))
            time.sleep(pause)
        want = {s.lower().strip() for s in case["expected"]}
        for run in runs:
            got = {s.lower().strip() for s in run["matched_skills"]}
            tp += len(got & want)
            fp += len(got - want)
            fn += len(want - got)
            if got != want:
                print(f"  {version} case {i}: extra={got - want} missed={want - got}")
        diffs.append(abs(runs[0]["score"] - runs[1]["score"]))
    print(f"{version}: precision={tp / max(tp + fp, 1):.2f} recall={tp / max(tp + fn, 1):.2f} "
          f"accuracy={tp / max(tp + fp + fn, 1):.2f} avg_score_diff={sum(diffs) / len(diffs):.1f}")
