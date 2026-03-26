"""
Doxygen Warning Log Parser

Usage:
    python3 doxygen_warning_parser.py <warnings_log_file>

Output:
    <input_basename>_parsed.csv

Columns:
    Line, File, Message
"""

import sys
import re
import csv
import os

PATTERN = re.compile(
    r'^(?P<file>[^:\n]+):(?P<line>\d+)?:?\s*warning:\s*(?P<message>.+)$'
)

def parse_warnings(path):
    records = []

    if not os.path.isfile(path):
        print(f"[ERROR] File not found: {path}")
        sys.exit(1)

    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            match = PATTERN.match(line)

            if match:
                records.append({
                    "Line": match.group("line") or "",
                    "File": match.group("file").strip(),
                    "Message": match.group("message").strip()
                })

    return records


def write_csv(records, output_file):
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Line", "File", "Message"])
        writer.writeheader()
        writer.writerows(records)

    print(f"[INFO] Parsed {len(records)} warning(s) → {output_file}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 doxygen_warning_parser.py <warnings_log_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    output_file = os.path.splitext(input_file)[0] + "_parsed.csv"

    records = parse_warnings(input_file)
    write_csv(records, output_file)


if __name__ == "__main__":
    main()