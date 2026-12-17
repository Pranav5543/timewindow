# timewindow

Date and duration helpers: month arithmetic, business-day counting and parsing durations like `1h30m`.

> **Benchmark repository.** This small library is part of the evaluation set for [CodeVerify Agent](https://github.com/Pranav5543/CodeVerify-Agent). It intentionally contains bugs, each reported as a GitHub issue, so the agent can be measured on reproducing and fixing them. Do not use it in production.

## Install

```bash
pip install -e ".[test]"
pytest
```

## Usage

```python
from datetime import date
from timewindow import add_months, business_days_between, parse_duration

print(add_months(date(2024, 1, 15), 1))
print(business_days_between(date(2024, 1, 1), date(2024, 1, 6)))
print(parse_duration("2h"))
```
