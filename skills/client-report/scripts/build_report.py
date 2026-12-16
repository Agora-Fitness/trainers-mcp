#!/usr/bin/env python3
"""Fill the client report template with a get_client_activity result.

    python3 build_report.py DATA.json NOTES.json OUT.html

DATA.json is the tool's structured result, unchanged. NOTES.json is the
coach's read written for this report (see SKILL.md); pass - for none.
"""
import json
import pathlib
import sys

TEMPLATE = pathlib.Path(__file__).resolve().parent.parent / "assets" / "report.html"


def embed(value):
    # The JSON sits inside a <script> element: "</" must not close it early.
    return json.dumps(value, ensure_ascii=False).replace("</", "<\\/")


def main(argv):
    if len(argv) != 4:
        sys.exit(__doc__)
    data = json.loads(pathlib.Path(argv[1]).read_text(encoding="utf-8"))
    if "client" not in data or "period" not in data:
        sys.exit("DATA.json is not a get_client_activity result (no client or period)")
    notes = None if argv[2] == "-" else json.loads(pathlib.Path(argv[2]).read_text(encoding="utf-8"))
    html = TEMPLATE.read_text(encoding="utf-8")
    for placeholder in ("__REPORT_DATA__", "__COACH_NOTES__"):
        if html.count(placeholder) != 1:
            sys.exit(f"template must hold {placeholder} exactly once")
    html = html.replace("__REPORT_DATA__", embed(data)).replace("__COACH_NOTES__", embed(notes))
    pathlib.Path(argv[3]).write_text(html, encoding="utf-8")
    print(f"wrote {argv[3]} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main(sys.argv)
