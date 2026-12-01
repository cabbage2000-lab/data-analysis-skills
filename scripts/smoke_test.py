"""Check the report renderer, example, and fixtures without network access."""

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from prepare_evals import EVALS, prepare_evals


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/data-analysis-skills"
sys.path.insert(0, str(SKILL / "scripts"))
from render_report import DATA_ASSIGNMENT, read_report_data, render_report


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_report(path: Path) -> dict:
    html = path.read_text(encoding="utf-8")
    match = DATA_ASSIGNMENT.search(html)
    require(match is not None, "embedded report data is missing")
    require("<" not in match.group(1), "report JSON contains a raw angle bracket")
    data = read_report_data(html)
    static_sections = ("findings", "background", "overview", "conclusions", "appendix")
    require(all(f'id="sec-{section}"' in html for section in static_sections), "missing report section")
    require(3 <= len(data["key_findings"]) <= 5, "expected 3–5 findings")
    require(bool(data["sections"]), "missing analysis sections")
    require(bool(data["appendix"]["processing_notes"]), "missing processing notes")
    charts = [chart for section in data["sections"] for chart in section.get("charts", ())]
    require(all(chart.get("insight", "").strip() for chart in charts), "a chart lacks an interpretation")
    chart_sources = re.findall(r'<script data-library="echarts" src="([^"]+)"', html)
    require(len(chart_sources) == 2 and all(re.search(r"echarts[@/]\d+\.\d+\.\d+/", url) for url in chart_sources),
            "expected pinned primary and fallback ECharts scripts")
    return data


def smoke() -> None:
    example = ROOT / "examples/sample_report.html"
    example_data = check_report(example)
    require(render_report(example_data) == example.read_text(encoding="utf-8"),
            "example differs from current template")

    with (ROOT / "examples/smoke/sales.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    total = sum(int(row["revenue"]) for row in rows)
    require(total == 18000 and len(rows) == 6, "unexpected synthetic sales totals")
    with (ROOT / "examples/smoke/stores.csv").open(encoding="utf-8", newline="") as stream:
        stores = {row["store_id"]: row["region"] for row in csv.DictReader(stream)}
    require(stores == {"S1": "North", "S2": "South"} and {row["store_id"] for row in rows} == stores.keys(),
            "unexpected synthetic store keys")
    ordinary_text = "Sales <em>snapshot</em> & notes"
    fixture = {
        "meta": {"title": ordinary_text, "lang": "en"},
        "key_findings": [{"headline": text} for text in (
            f"Total revenue was {total:,}", "Six rows cover three months", "Two stores reported sales"
        )],
        "background": {"narrative": "Synthetic retail data."},
        "data_overview": {"narrative": "Monthly totals by store."},
        "sections": [{"id": "sales", "title": "Sales", "charts": [{
            "id": "sales-chart", "title": "Revenue by month", "question": "How did sales change?",
            "option": {"xAxis": {"type": "category", "data": ["Jan", "Feb", "Mar"]},
                       "yAxis": {"type": "value"}, "series": [{"type": "bar", "data": [5000, 6000, 7000]}]},
            "insight": "Revenue rose each month.",
        }]}],
        "conclusions": {"narrative": "Compare next month's results."},
        "appendix": {"processing_notes": ["All six rows were retained."]},
    }
    with TemporaryDirectory(prefix="data analysis smoke ") as directory:
        temp = Path(directory)
        source, output = temp / "report.json", temp / "report.html"
        source.write_text(json.dumps(fixture, ensure_ascii=False), encoding="utf-8")
        subprocess.run([sys.executable, "-B", str(SKILL / "scripts/render_report.py"), str(source), str(output)],
                       check=True)
        require(check_report(output) == fixture, "report data changed during serialization")

        # Stub filenames verify path expansion only. Host evals require their own datasets.
        evals = json.loads(EVALS.read_text(encoding="utf-8"))["evals"]
        for name in {name for case in evals for name in case["files"]}:
            (temp / name).touch()
        resolved = prepare_evals(temp)["evals"]
        require(len(resolved) == 14 and all(str(temp) in case["prompt"] for case in resolved),
                "expected all 14 eval prompts to resolve against the selected directory")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, help="check an HTML report produced by a host")
    args = parser.parse_args()
    try:
        if args.report:
            check_report(args.report)
            print(f"PASS report structure and chart dependencies ({args.report})")
        else:
            smoke()
            print("PASS renderer round trip, shipped example, and 14 eval prompt paths")
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"FAIL {error}\n")


if __name__ == "__main__":
    main()
