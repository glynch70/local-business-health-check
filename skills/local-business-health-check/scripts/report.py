"""Render a redacted local business audit as Markdown. No network access."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

AREAS = ("Website", "Google Business Profile", "Local search", "Reviews", "Social")
STATES = ("Fix", "Check", "Working", "Not checked")
PRIORITIES = ("Now", "Next", "Later")
SOURCE_ID = re.compile(r"[A-Z][A-Z0-9]{0,9}")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def field(obj, key):
    require(isinstance(obj, dict), "Expected an object")
    value = obj.get(key)
    require(isinstance(value, str) and value.strip(), f"Missing or empty {key}")
    value = value.strip()
    require(value.isprintable(), f"Use one printable line for {key}")
    return value


def plain(value):
    # Keep supplied text out of HTML, headings, table syntax and Markdown links.
    value = value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return re.sub(r"([\\`*_{}\[\]|#~])", r"\\\1", value)


def show(obj, key):
    return plain(field(obj, key))


def evidence(item, sources):
    ids = item.get("sources")
    require(isinstance(ids, list) and ids, "Each finding and action needs a source or access note")
    require(all(isinstance(i, str) and i in sources for i in ids), "Unknown source ID")
    return ", ".join(dict.fromkeys(ids))


def render(data):
    name = show(data, "business")
    day = date.fromisoformat(field(data, "date")).isoformat()
    sources = data.get("sources")
    require(isinstance(sources, dict) and sources, "Supply dated sources or access notes")
    for key in sources:
        require(SOURCE_ID.fullmatch(key), "Use short source IDs, e.g. S1")
    areas = data.get("areas")
    require(isinstance(areas, dict) and set(areas) == set(AREAS), "Provide the five named areas")
    actions = data.get("actions")
    require(isinstance(actions, list) and len(actions) <= 3, "Provide zero to three actions")
    table, issues = [], []
    for area in AREAS:
        item = areas[area]
        state = field(item, "status")
        require(state in STATES, "Unknown area status")
        if state in ("Fix", "Check"):
            issues.append(area)
        table.append(f"| {area} | {state} | {show(item, 'finding')} | {evidence(item, sources)} |")
    require(not issues or actions, "Provide an action for the leading issue")
    ordered = []
    for action in actions:
        priority = field(action, "when")
        require(priority in PRIORITIES, "Priority must be Now, Next or Later")
        ordered.append((PRIORITIES.index(priority), action))
    ordered.sort(key=lambda pair: pair[0])
    lines = [f"# {name}", "", f"{day} · {show(data, 'place')} · {show(data, 'goal')}", ""]
    if ordered:
        first = ordered[0][1]
        lines += [f"**Start here** — {show(first, 'task')} ({evidence(first, sources)})", ""]
    else:
        lines += ["No immediate changes identified from the available evidence.", ""]
    lines += ["## Customer journey", "", "| Area | Status | Evidence and limits | Source |",
              "| --- | --- | --- | --- |", *table, ""]
    if ordered:
        lines += ["## Action plan", ""]
    for rank, item in ordered:
        lines += [f"### {PRIORITIES[rank]} · {show(item, 'task')}", "",
                  f"{show(item, 'owner')} · {show(item, 'effort')} · {evidence(item, sources)}", "",
                  f"**Done when** — {show(item, 'verify')}", ""]
    lines += ["## Follow-up", "", show(data, "follow_up"), "", "## Sources and access notes", ""]
    lines += [f"- **{key}** — {show(sources, key)}" for key in sources]
    return "\n".join(lines) + "\n"


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate JSON key")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Redacted JSON audit")
    parser.add_argument("-o", "--output", type=Path, help="New Markdown file, otherwise stdout")
    args = parser.parse_args()
    try:
        report = render(json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique))
        if args.output:
            with args.output.open("x", encoding="utf-8") as stream:
                stream.write(report)
        else:
            sys.stdout.write(report)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
