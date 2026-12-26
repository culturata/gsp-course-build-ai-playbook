"""Read-only arithmetic check for an 18-hole tab-separated scorecard."""
import argparse
import csv
import math
from pathlib import Path


def check(rows):
    labels = [str(i) for i in range(1, 10)] + ["OUT"]
    labels += [str(i) for i in range(10, 19)] + ["IN", "TOTAL"]
    rows = iter(rows)
    for row in rows:
        header = [cell.strip().upper() for cell in row]
        if header and header[0] in {"HOLE", "TEE"}:
            break
    else:
        raise ValueError("missing hole header")
    if [v for v in header[1:] if v] != labels:
        raise ValueError("expected holes 1–18, OUT, IN and TOTAL in order")
    columns = [header.index(label) for label in labels]
    errors = []
    count = 0
    for row in rows:
        if not any(cell.strip() for cell in row):
            continue
        name = row[0].strip()
        if name.upper() in {"PAR", "INDEX", "HANDICAP"}:
            continue
        if not name or len(row) <= columns[-1]:
            raise ValueError("missing row label or values")
        values = [float(row[i]) for i in columns]
        if any(not math.isfinite(x) or x < 0 for x in values):
            raise ValueError("invalid distance")
        if not any(values):
            continue  # Empty tee rows can be disabled. Verify against the layout.
        count += 1
        front, back = values[:9], values[10:19]
        if 0 in front + back:
            errors.append(f"{name} has a zero hole distance")
        for label, holes, actual in (("OUT", front, values[9]),
                                     ("IN", back, values[19]),
                                     ("TOTAL", front + back, values[20])):
            # Each printed hole and the printed sum can round by half a unit.
            if actual == 0 or abs(sum(holes) - actual) > (len(holes) + 1) / 2:
                errors.append(f"{name} {label} shows {actual:g}, holes sum to {sum(holes):g}")
    if not count:
        raise ValueError("no populated tee rows")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    try:
        with args.path.open(encoding="utf-8-sig", newline="") as stream:
            errors = check(csv.reader(stream, delimiter="\t"))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    for error in errors:
        print(error)
    if not errors:
        print("Populated tee rows agree within rounding tolerance.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
