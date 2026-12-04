"""Report printer paper-tray levels from a CSV.

Usage: python3 main.py sample-trays.csv
The CSV holds: printer, tray, paper_size, paper_remaining_percent.
A tray is EMPTY at 0%, LOW below 20%, otherwise OK. Trays are listed
lowest first so the ones needing paper come first. Rows with a
non-numeric percentage are reported and skipped.
"""
import argparse
import csv
import sys

LOW_PERCENT = 20


def load_trays(path):
    trays = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                percent = int(row["paper_remaining_percent"])
            except (KeyError, TypeError, ValueError):
                skipped += 1
                continue
            trays.append({
                "printer": row["printer"], "tray": row["tray"],
                "paper_size": row["paper_size"], "percent": percent,
            })
    return trays, skipped


def status(percent):
    if percent <= 0:
        return "EMPTY"
    if percent < LOW_PERCENT:
        return "LOW"
    return "OK"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="tray CSV file")
    args = parser.parse_args(argv)
    trays, skipped = load_trays(args.path)
    printers = len({t["printer"] for t in trays})
    print(f"Paper tray status: {len(trays)} trays across {printers} printers")
    for tray in sorted(trays, key=lambda t: (t["percent"], t["printer"], t["tray"])):
        print(f"{tray['printer']} {tray['tray']} ({tray['paper_size']}): "
              f"{tray['percent']}% - {status(tray['percent'])}")
    need_refill = sum(1 for t in trays if status(t["percent"]) != "OK")
    print(f"{need_refill} tray(s) need refilling (EMPTY or LOW).")
    if skipped:
        print(f"Skipped {skipped} row(s) with an unreadable percentage.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
