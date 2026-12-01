"""Render report data into a single HTML file using the bundled template."""

import argparse
import json
import re
from pathlib import Path


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "report_template.html"
PLACEHOLDER = "__REPORT_DATA_JSON__"
DATA_ASSIGNMENT = re.compile(r"^window\.__REPORT_DATA__ = (.+);$", re.MULTILINE)


def read_report_data(html: str, *, legacy: bool = False) -> dict:
    match = DATA_ASSIGNMENT.search(html)
    if match is None:
        raise ValueError("embedded report data not found")

    def parse_constant(value: str):
        if legacy:
            # Older chart series wrote missing or undefined points as NaN or Infinity.
            return None
        raise ValueError(f"non-standard JSON value in report: {value}")

    return json.loads(match.group(1), parse_constant=parse_constant)


def render_report(data: dict) -> str:
    if not isinstance(data, dict) or not isinstance(data.get("meta"), dict):
        raise ValueError("report data must be an object with a meta object")
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(PLACEHOLDER) != 1:
        raise ValueError("expected exactly one report data placeholder")

    # Keep raw angle brackets and line separators out of the inline script.
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False)
    payload = (
        payload.replace("<", r"\u003c")
        .replace("\u2028", r"\u2028")
        .replace("\u2029", r"\u2029")
    )
    return template.replace(PLACEHOLDER, payload, 1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="report data JSON file")
    parser.add_argument("output", type=Path, help="destination HTML file")
    parser.add_argument("--from-report", action="store_true", help="reuse data from an existing report")
    args = parser.parse_args()
    try:
        source = args.input.read_text(encoding="utf-8")
        data = read_report_data(source, legacy=True) if args.from_report else json.loads(source)
        html = render_report(data)
        args.output.write_text(html, encoding="utf-8")
    except (OSError, ValueError, TypeError) as error:
        parser.exit(1, f"Could not render report: {error}\n")


if __name__ == "__main__":
    main()
