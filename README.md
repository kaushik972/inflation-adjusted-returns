# Inflation-Adjusted Returns

Nominal returns lie — inflation eats them. This tiny CLI tool converts a
nominal return into a **real return** with the Fisher equation and prints a
year-by-year table from a CSV.

## Formula

```
real = (1 + nominal) / (1 + inflation) - 1
```

## Usage

Single year:

```bash
python real_returns.py --nominal 8 --inflation 3
# Real return: 4.85%
```

Whole table from `returns.csv` (columns: `year,nominal_pct,inflation_pct`):

```bash
python real_returns.py --file returns.csv
```

## Sample data

`returns.csv` holds five sample years of nominal returns and inflation.
Replace it with your own portfolio numbers — no libraries needed, Python
standard library only.
