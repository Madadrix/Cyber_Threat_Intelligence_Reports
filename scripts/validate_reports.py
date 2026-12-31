#!/usr/bin/env python3
import argparse
from datetime import date
from pathlib import Path
import re
import sys

REQUIRED_METADATA = ("title", "report_id", "date", "tlp", "confidence", "status")
REQUIRED_SECTIONS = (
    "Résumé exécutif",
    "Identification",
    "Chronologie",
    "Ciblage de la France",
    "Techniques et procédures",
    "Indicateurs",
    "Recommandations",
    "Sources",
    "Limites et niveau de confiance",
    "Historique des révisions",
)
ALLOWED_VALUES = {
    "tlp": {"TLP:CLEAR", "TLP:GREEN", "TLP:AMBER", "TLP:AMBER+STRICT", "TLP:RED"},
    "confidence": {"low", "medium", "high"},
    "status": {"draft", "in_review", "published"},
}
REPORT_ID_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
METADATA_KEY_PATTERN = re.compile(r"[a-z][a-z0-9_]*")
SECTION_PATTERN = re.compile(r"^##[ \t]+(.+?)[ \t]*$", re.MULTILINE)
SOURCE_LINK_PATTERN = re.compile(r"\[[^\]]+\]\(https://[^)\s]+\)")
PLACEHOLDER_PATTERN = re.compile(
    r"\b(?:TODO|TBD)\b|À compléter|<[^>\n]+>|https?://example\.org", re.IGNORECASE
)


def parse_front_matter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, ["Missing opening front matter delimiter."]

    closing_index = None
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            closing_index = index
            break
    if closing_index is None:
        return {}, text, ["Missing closing front matter delimiter."]

    metadata = {}
    errors = []
    for line in lines[1:closing_index]:
        if not line.strip():
            continue
        if ":" not in line:
            errors.append(f"Invalid metadata line: {line}")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not METADATA_KEY_PATTERN.fullmatch(key):
            errors.append(f"Invalid metadata key: {key}")
            continue
        if key in metadata:
            errors.append(f"Duplicate metadata key: {key}")
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        metadata[key] = value

    body = "\n".join(lines[closing_index + 1 :])
    return metadata, body, errors


def validate_metadata(metadata):
    errors = []
    for field in REQUIRED_METADATA:
        if not metadata.get(field):
            errors.append(f"Missing or empty metadata: {field}")

    report_id = metadata.get("report_id", "")
    if report_id and not REPORT_ID_PATTERN.fullmatch(report_id):
        errors.append("report_id must be lowercase kebab-case.")

    date_value = metadata.get("date", "")
    if date_value:
        try:
            parsed_date = date.fromisoformat(date_value)
        except ValueError:
            errors.append("date must use ISO format YYYY-MM-DD.")
        else:
            if parsed_date.isoformat() != date_value:
                errors.append("date must use ISO format YYYY-MM-DD.")

    for field, allowed_values in ALLOWED_VALUES.items():
        value = metadata.get(field, "")
        if value and value not in allowed_values:
            allowed = ", ".join(sorted(allowed_values))
            errors.append(f"{field} must be one of: {allowed}")

    tlp = metadata.get("tlp", "")
    if tlp and tlp != "TLP:CLEAR":
        errors.append("Reports in this public repository must use TLP:CLEAR.")

    return errors


def extract_sections(body):
    matches = list(SECTION_PATTERN.finditer(body))
    sections = {}
    errors = []
    for index, match in enumerate(matches):
        name = match.group(1).strip()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(body)
        content = body[match.end() : end].strip()
        if name in sections:
            errors.append(f"Duplicate section: {name}")
        sections[name] = content
    return sections, errors


def validate_report(path, text):
    metadata, body, errors = parse_front_matter(text)
    errors.extend(validate_metadata(metadata))
    sections, section_errors = extract_sections(body)
    errors.extend(section_errors)

    for name in REQUIRED_SECTIONS:
        if name not in sections:
            errors.append(f"Missing section: {name}")
        elif not sections[name]:
            errors.append(f"Empty section: {name}")

    sources = sections.get("Sources")
    if sources and not SOURCE_LINK_PATTERN.search(sources):
        errors.append("Sources must contain at least one Markdown HTTPS link.")

    report_id = metadata.get("report_id")
    if report_id and path.stem != report_id:
        errors.append("Filename must match report_id.")

    if metadata.get("status") in {"in_review", "published"} and PLACEHOLDER_PATTERN.search(body):
        errors.append("Reports in review or published must not contain placeholders.")

    return [f"{path}: {error}" for error in errors]


def validate_report_set(reports):
    errors = []
    seen = {}
    for path, text in reports:
        errors.extend(validate_report(path, text))
        metadata, _, _ = parse_front_matter(text)
        report_id = metadata.get("report_id")
        if report_id:
            if report_id in seen:
                errors.append(f"{path}: Duplicate report_id also used by {seen[report_id]}")
            else:
                seen[report_id] = path
    return errors


def discover_reports(directory):
    return sorted(
        path for path in directory.glob("**/*.md") if path.is_file() and path.name != "README.md"
    )


def collect_files(paths, repository_root):
    if not paths:
        return discover_reports(repository_root / "reports")

    files = []
    for path in paths:
        if path.is_dir():
            files.extend(discover_reports(path))
        else:
            files.append(path)
    return sorted(set(files))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate CTI Markdown reports.")
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args(argv)

    repository_root = Path(__file__).resolve().parents[1]
    files = collect_files(args.paths, repository_root)
    reports = []
    errors = []
    for path in files:
        try:
            reports.append((path, path.read_text(encoding="utf-8")))
        except (OSError, UnicodeError) as error:
            errors.append(f"{path}: {error}")

    errors.extend(validate_report_set(reports))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    if reports:
        print(f"Validated {len(reports)} report(s).")
    else:
        print("No reports found; validation skipped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
