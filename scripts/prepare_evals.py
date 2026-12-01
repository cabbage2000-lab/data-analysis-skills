"""Resolve eval prompt paths against a caller-provided fixture directory."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


EVALS = Path(__file__).resolve().parents[1] / "skills/data-analysis-skills/evals/evals.json"
DATA_DIR_TOKEN = "{{data_dir}}/"


def prepare_evals(data_dir: Path, eval_id: int | None = None) -> dict:
    config = json.loads(EVALS.read_text(encoding="utf-8"))
    cases = [case for case in config["evals"] if eval_id is None or case["id"] == eval_id]
    if not cases:
        raise ValueError(f"unknown eval id: {eval_id}")

    data_dir = data_dir.resolve()
    missing = sorted({name for case in cases for name in case["files"] if not (data_dir / name).is_file()})
    if missing:
        raise ValueError(f"missing fixtures in {data_dir}: {', '.join(missing)}")

    resolved_cases = []
    for case in cases:
        prompt = case["prompt"]
        for name in case["files"]:
            path = json.dumps(str(data_dir / name), ensure_ascii=False)
            prompt = prompt.replace(DATA_DIR_TOKEN + name, path)
        if DATA_DIR_TOKEN in prompt:
            raise ValueError(f"unresolved fixture in eval {case['id']}")
        resolved_cases.append({**case, "prompt": prompt})
    return {**config, "test_data_dir": str(data_dir), "evals": resolved_cases}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", required=True, type=Path, help="directory containing eval fixtures")
    parser.add_argument("--id", type=int, help="render a single eval case")
    args = parser.parse_args()
    try:
        print(json.dumps(prepare_evals(args.data_dir, args.id), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not prepare evals: {error}\n")


if __name__ == "__main__":
    main()
