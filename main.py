"""Merge overlapping study intervals and identify the longest uninterrupted break."""
import argparse
import json
from pathlib import Path
def analyze(window, sessions):
    start, end = window
    if start >= end:
        raise ValueError("Invalid window")
    merged = []
    for a, b in sorted(sessions):
        a, b = max(start, a), min(end, b)
        if a >= b:
            continue
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(b, merged[-1][1])
        else:
            merged.append([a, b])
    spans = [[start, start], *merged, [end, end]]
    gaps = [[a[1], b[0]] for a, b in zip(spans, spans[1:])]
    return dict(merged=merged, focused=sum(b-a for a, b in merged),
                longest_break=max(gaps, key=lambda g: g[1]-g[0]))


EXAMPLE = {'window': [480, 900], 'sessions': [[500, 560], [540, 600], [720, 850]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["focused"] == 230 and output["longest_break"] == [600,720]):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
