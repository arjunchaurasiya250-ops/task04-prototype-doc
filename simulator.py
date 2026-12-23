import csv
import math
import sys
from datetime import datetime, timedelta
from pathlib import Path

BASE = Path(__file__).parent
DEFAULT_INPUT = BASE / "data" / "practice-data.csv"
FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage", "current", "temperature"}
RANGE_MIN, RANGE_MAX = 0, 100          # assumed valid range (see TEST-PLAN.md)
INTERVAL = timedelta(hours=1)          # expected time between samples
TS_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


def read_samples(path):
    """Simulated sensor read: return one record per CSV row."""
    if not path.is_file():
        raise ValueError(f"Input file not found: {path}")
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in FIELDS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"Empty file or missing columns: {missing}")
        samples = list(reader)
    if not samples:
        raise ValueError("No data rows in input")
    return samples


def parse_ts(s):
    try:
        return datetime.strptime(s["timestamp"], TS_FORMAT)
    except (ValueError, KeyError, TypeError):
        return None


def check_sample(s):
    """Return a list of problems. Bad values are reported, never replaced."""
    errors = [f"missing {c}" for c in FIELDS if not (s[c] or "").strip()]
    if (s["timestamp"] or "").strip() and parse_ts(s) is None:
        errors.append("bad timestamp format")
    if s["sensor"] and s["sensor"] not in SENSORS:
        errors.append(f"unknown sensor '{s['sensor']}'")
    for c in ("value", "threshold"):
        if (s[c] or "").strip():
            try:
                x = float(s[c])
                if not math.isfinite(x):
                    errors.append(f"{c} is not finite")
                elif not RANGE_MIN <= x <= RANGE_MAX:
                    errors.append(f"{c} out of range {RANGE_MIN}-{RANGE_MAX}")
            except ValueError:
                errors.append(f"{c} is not a number")
    return errors


def find_gaps(samples):
    """Report missing samples: time gap larger than the expected interval."""
    gaps = []
    prev = None
    for s in samples:
        t = parse_ts(s)
        if t is None:
            continue
        if prev is not None and t - prev[1] > INTERVAL:
            missing = math.ceil((t - prev[1]) / INTERVAL) - 1
            gaps.append((prev[0], s["sample_id"], missing))
        prev = (s["sample_id"], t)
    return gaps


def get_state(s, errors):
    """Threshold state logic."""
    if errors:
        return "INVALID"
    return "ALERT" if float(s["value"]) > float(s["threshold"]) else "NORMAL"


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INPUT
    try:
        samples = read_samples(path)
    except ValueError as e:
        print("ERROR:", e)
        sys.exit(1)

    counts = {"NORMAL": 0, "ALERT": 0, "INVALID": 0}
    for s in samples:
        errors = check_sample(s)
        s["state"] = get_state(s, errors)
        s["errors"] = "; ".join(errors)
        counts[s["state"]] += 1
        print(s["sample_id"], s["sensor"], s["value"], s["threshold"], s["state"], s["errors"])

    gaps = find_gaps(samples)
    for a, b, n in gaps:
        print(f"GAP: {n} sample(s) missing between {a} and {b}")

    out = BASE / "output" / f"{path.stem}-result.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS + ["state", "errors"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(samples)

    print("Total:", len(samples), counts, "Gaps:", len(gaps))
    print("Saved:", out)


if __name__ == "__main__":
    main()