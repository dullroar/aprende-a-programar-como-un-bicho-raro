"""Check the evidence rows for one batch of entry READMEs."""

import argparse
import csv
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=list("abcd"))
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()

    paths = subprocess.check_output(
        ["git", "ls-files", "--", ":(top,glob)src/*/README.md"], text=True
    ).splitlines()
    if len(paths) != 40:
        parser.exit(1, f"Expected 40 entry READMEs, found {len(paths)}. Review the batch bounds.\n")
    start = "abcd".index(args.group) * 10
    expected = sorted(paths)[start:start + 10]
    if args.group == "a":
        expected.insert(0, "README.md")
    if args.list:
        print(*expected, sep="\n")
        return

    record = Path(__file__).parent / "records" / f"fences-{args.group}.tsv"
    if not record.is_file():
        parser.exit(1, f"Missing {record.name}\n")
    seen = []
    with record.open(encoding="utf-8", newline="") as stream:
        for number, row in enumerate(csv.reader(stream, delimiter="\t"), 1):
            if len(row) != 3 or row[1] not in {"changed", "already-Spanish", "retained"} or not row[2].strip():
                parser.exit(1, f"{record.name} line {number} needs a path, disposition and evidence.\n")
            seen.append(row[0])
    if sorted(seen) != sorted(expected):
        parser.exit(1, f"{record.name} must cover each assigned README exactly once. Use --list.\n")
    print(f"{record.name} covers all {len(expected)} assigned files.")


if __name__ == "__main__":
    main()
