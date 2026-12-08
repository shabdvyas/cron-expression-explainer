# Cron Expression Explainer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Explain cron schedules in plain English and show the next run times.

## Features

- Explains each of the 5 cron fields
- Supports ranges, steps, lists and month/weekday names (MON-FRI, JAN)
- Shows the next 3 run times

## How to Run

```bash
python3 cron_expression_explainer.py
```

Or with arguments:

```bash
python3 cron_expression_explainer.py "0 9 * * MON-FRI"
```

No extra packages needed - Python standard library only.

## Example Output

```
Cron: 0 9 * * MON-FRI
  minute         minute in [0]
  hour           hour in [9]
  day of week    day of week in [1, 2, 3, 4, 5]
Next runs:
  - Monday, 2026-12-07 09:00
```

## Author

**Shabd Vyas** - Junior AI Engineer
