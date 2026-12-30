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


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def check_analysis(sections):
    require(isinstance(sections, list) and sections, "missing analysis sections")
    for index, section in enumerate(sections):
        key = f"sections[{index}]"
        require(isinstance(section, dict), f"{key} must be an object")
        charts = section.get("charts", [])
        require(isinstance(charts, list), f"{key}.charts must be a list")
        tables = section.get("tables", [])
        require(isinstance(tables, list), f"{key}.tables must be a list")
        require(has_text(section.get("narrative")) or charts or tables, f"empty {key}")
        for number, chart in enumerate(charts):
            field = f"{key}.charts[{number}]"
            require(isinstance(chart, dict), f"{field} must be an object")
            option = chart.get("option")
            require(isinstance(option, dict) and option, f"missing {field}.option")
            require(has_text(chart.get("insight")), f"{field} lacks an interpretation")


def check_content(data):
    # The template always contains section anchors, even when their content is missing.
    require(isinstance(data, dict), "expected a report object")
    require(isinstance(data.get("meta"), dict), "missing meta")
    findings = data.get("key_findings")
    require(isinstance(findings, list) and 3 <= len(findings) <= 5, "expected 3–5 findings")
    for finding in findings:
        require(isinstance(finding, dict) and has_text(finding.get("headline")), "missing finding headline")
    for key, items in (("background", "objectives"), ("data_overview", "stats"),
                       ("conclusions", "recommendations")):
        section = data.get(key)
        require(isinstance(section, dict), f"missing {key}")
        entries = section.get(items, [])
        require(isinstance(entries, list), f"{key}.{items} must be a list")
        text = has_text(section.get("narrative"))
        if key == "data_overview":
            text = text or has_text(section.get("quality_summary"))
        require(text or entries, f"empty {key}")
    check_analysis(data.get("sections"))
    appendix = data.get("appendix")
    require(isinstance(appendix, dict), "missing appendix")
    notes = appendix.get("processing_notes")
    require(isinstance(notes, list) and notes and all(map(has_text, notes)), "missing processing notes")


def check_report(path: Path) -> dict:
    html = path.read_text(encoding="utf-8")
    match = DATA_ASSIGNMENT.search(html)
    require(match is not None, "embedded report data is missing")
    require("<" not in match.group(1), "report JSON contains a raw angle bracket")
    data = read_report_data(html)
    static_sections = ("findings", "background", "overview", "conclusions", "appendix")
    require(all(f'id="sec-{section}"' in html for section in static_sections), "missing report section")
    require('id="analysis-sections"' in html, "missing analysis container")
    check_content(data)
    chart_sources = re.findall(r'<script data-library="echarts" src="([^"]+)"', html)
    require(len(chart_sources) == 2 and all(re.search(r"echarts[@/]\d+\.\d+\.\d+/", url) for url in chart_sources),
            "expected pinned primary and fallback ECharts scripts")
    return data


def check_sales() -> dict:
    with (ROOT / "examples/smoke/sales.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    monthly = {}
    for row in rows:
        month = row["month"]
        monthly[month] = monthly.get(month, 0) + int(row["revenue"])
    require(monthly == {"2026-01": 5000, "2026-02": 6000, "2026-03": 7000},
            f"unexpected monthly sales: {monthly}")
    require(len(rows) == 6 and sum(int(row["orders"]) for row in rows) == 180,
            "unexpected synthetic sales rows or order count")
    with (ROOT / "examples/smoke/stores.csv").open(encoding="utf-8", newline="") as stream:
        stores = {row["store_id"]: row["region"] for row in csv.DictReader(stream)}
    require(stores == {"S1": "North", "S2": "South"} and {row["store_id"] for row in rows} == stores.keys(),
            "unexpected synthetic store keys")
    return monthly


def sales_report(monthly: dict) -> dict:
    months = sorted(monthly)
    revenue = [monthly[month] for month in months]
    total = sum(revenue)
    return {
        "meta": {"title": "Sales <em>snapshot</em> & notes", "lang": "en"},
        "key_findings": [{"headline": text} for text in (
            f"Total revenue was {total:,}", "Six rows cover three months", "Two stores reported sales"
        )],
        "background": {"narrative": "Synthetic retail data."},
        "data_overview": {"narrative": "Monthly totals by store."},
        "sections": [{"id": "sales", "title": "Sales", "charts": [{
            "id": "sales-chart", "title": "Revenue by month", "question": "How did sales change?",
            "option": {"xAxis": {"type": "category", "data": months},
                       "yAxis": {"type": "value"}, "series": [{"type": "bar", "data": revenue}]},
            "insight": "Revenue rose each month.",
        }]}],
        "conclusions": {"narrative": "Compare next month's results."},
        "appendix": {"processing_notes": ["All six rows were retained."]},
    }


def check_round_trip(temp: Path, fixture: dict) -> None:
    source, output = temp / "report.json", temp / "report.html"
    source.write_text(json.dumps(fixture, ensure_ascii=False), encoding="utf-8")
    subprocess.run([sys.executable, "-B", str(SKILL / "scripts/render_report.py"), str(source), str(output)],
                   check=True)
    require(check_report(output) == fixture, "report data changed during serialization")


def check_eval_paths(temp: Path) -> int:
    # Stub filenames verify path expansion only. Host evals require their own datasets.
    evals = json.loads(EVALS.read_text(encoding="utf-8"))["evals"]
    for name in {name for case in evals for name in case["files"]}:
        (temp / name).touch()
    resolved = prepare_evals(temp)["evals"]
    require(sorted(case["id"] for case in resolved) == list(range(1, 21)), "expected evals T1–T20")
    for case in resolved:
        paths = [json.dumps(str(temp.resolve() / name), ensure_ascii=False) for name in case["files"]]
        require(paths and all(path in case["prompt"] for path in paths),
                f"unresolved input path in T{case['id']}")
    return len(resolved)


def smoke() -> int:
    example = ROOT / "examples/sample_report.html"
    example_data = check_report(example)
    require(render_report(example_data) == example.read_text(encoding="utf-8"),
            "example differs from current template")
    with TemporaryDirectory(prefix="data analysis smoke ") as directory:
        temp = Path(directory)
        check_round_trip(temp, sales_report(check_sales()))
        return check_eval_paths(temp)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, help="check an HTML report produced by a host")
    args = parser.parse_args()
    try:
        if args.report:
            check_report(args.report)
            print(f"PASS report structure and chart dependencies ({args.report})")
        else:
            count = smoke()
            print(f"PASS renderer round trip, shipped example, and {count} eval prompt paths")
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"FAIL {error}\n")


if __name__ == "__main__":
    main()
