#!/usr/bin/env python3
"""Nominal vs real returns (Fisher equation) with a year-by-year table.

Usage:
    python real_returns.py --nominal 8 --inflation 3
    python real_returns.py --file returns.csv
"""
import argparse
import csv
import sys


def real_return(nominal_pct, inflation_pct):
    """Fisher equation: (1 + r) = (1 + n) / (1 + i)."""
    return ((1 + nominal_pct / 100) / (1 + inflation_pct / 100) - 1) * 100


def main():
    p = argparse.ArgumentParser(description="Nominal vs real (inflation-adjusted) returns.")
    p.add_argument("--nominal", type=float, help="Nominal return in percent, e.g. 8")
    p.add_argument("--inflation", type=float, help="Inflation rate in percent, e.g. 3")
    p.add_argument("--file", help="CSV with columns: year,nominal_pct,inflation_pct")
    args = p.parse_args()

    if args.file:
        rows = []
        with open(args.file, newline="") as f:
            for row in csv.DictReader(f):
                n = float(row["nominal_pct"])
                i = float(row["inflation_pct"])
                rows.append((row["year"], n, i, real_return(n, i)))
        print(f"{'Year':<6}{'Nominal %':>11}{'Inflation %':>13}{'Real %':>10}")
        for year, n, i, r in rows:
            print(f"{year:<6}{n:>11.2f}{i:>13.2f}{r:>10.2f}")
        avg = sum(r[3] for r in rows) / len(rows)
        print(f"\nAverage real return: {avg:.2f}%")
    elif args.nominal is not None and args.inflation is not None:
        r = real_return(args.nominal, args.inflation)
        print(f"Nominal: {args.nominal:.2f}%  Inflation: {args.inflation:.2f}%")
        print(f"Real return: {r:.2f}%")
    else:
        p.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
