#!/usr/bin/env python3
"""Extract the curriculum JS array from cyberandai.html into curriculum.json.

Usage:
    uv run python extract_curriculum.py

Output:
    curriculum.json — the canonical source of truth for the task queue.
"""

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
HTML_PATH = PROJECT_ROOT / "cyberandai.html"
OUTPUT_PATH = PROJECT_ROOT / "curriculum.json"


def extract_phases_array(html: str) -> str:
    """Extract the JSON-like JS array literal from the HTML.

    The HTML's JS array is already valid JSON except for:
      - trailing commas in arrays/objects
      - JavaScript comment lines
    """
    match = re.search(
        r"const\s+phases\s*=\s*(\[[\s\S]*?\]);",
        html,
    )
    if not match:
        raise ValueError("Could not find 'const phases = [...]' in the HTML file")
    return match.group(1)


def sanitize_js_array(text: str) -> str:
    """Remove JS-specific constructs to produce valid JSON.

    The embedded JS array is almost valid JSON. We only need to:
    1. Remove trailing commas before ] or }
    """
    text = re.sub(r",\s*([}\]])", r"\1", text)
    return text


def add_status_fields(parsed: list) -> list:
    """Add pipeline management fields to each phase and topic."""
    for phase in parsed:
        phase.setdefault("status", "todo")
        phase.setdefault("last_run_at", None)
        phase.setdefault("output_path", None)
        for topic in phase.get("topics", []):
            topic.setdefault("status", "todo")
            topic.setdefault("sources", [])
            topic.setdefault("last_run_at", None)
            topic.setdefault("output_path", None)
    return parsed


def main() -> None:
    if not HTML_PATH.exists():
        print(f"Error: {HTML_PATH} not found", file=sys.stderr)
        sys.exit(1)

    html = HTML_PATH.read_text(encoding="utf-8")
    js_array = extract_phases_array(html)
    json_text = sanitize_js_array(js_array)

    try:
        parsed = json.loads(json_text)
    except json.JSONDecodeError as e:
        print(f"Error parsing phases JSON: {e}", file=sys.stderr)
        debug_path = PROJECT_ROOT / "debug_phases.json"
        debug_path.write_text(json_text, encoding="utf-8")
        print(f"Dumped converted JSON to {debug_path} for inspection", file=sys.stderr)
        sys.exit(1)

    parsed = add_status_fields(parsed)

    total_topics = sum(len(phase.get("topics", [])) for phase in parsed)
    total_weeks = sum(phase.get("weeks", 0) for phase in parsed)

    output = {
        "meta": {
            "total_phases": len(parsed),
            "total_weeks": total_weeks,
            "total_topics": total_topics,
            "source": "cyberandai.html",
            "extracted_at": "2026-07-16T00:00:00Z",
        },
        "phases": parsed,
    }

    OUTPUT_PATH.write_text(
        json.dumps(output, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"✓ Extracted {total_topics} topics across {len(parsed)} phases")
    print(f"  Total weeks: {total_weeks}")
    print(f"  Output: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
