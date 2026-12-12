"""Local synthetic-only demonstration; no persistent user workspace."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from financial_synthetic import persist, read
from financial_metrics import calculate

def demo():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        baseline = persist(root, authorized=True, variant="baseline")
        replay = persist(root, authorized=True, variant="baseline")
        revision = persist(root, authorized=True, variant="revision")
        a = read(root, baseline, authorized=True)
        b = read(root, revision, authorized=True)
        if baseline != replay or baseline == revision:
            raise RuntimeError("Snapshot identity invariant failed")
        return {"source_kind": "synthetic", "baseline": a, "revision": b,
                "replay_same_digest": baseline == replay,
                "metrics": calculate(root, baseline, 2025, "SYN-A", authorized=True, start_year=2023),
                "revision_metrics": calculate(root, revision, 2025, "SYN-A", authorized=True, start_year=2023)}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
