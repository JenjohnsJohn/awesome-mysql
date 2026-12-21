# Awesome MySQL

Compare row counts with counts of present measurements.

## Decision

Given readings 0, NULL and 8, compare COUNT(*), COUNT(reading) and AVG(reading). Replacing NULL with zero before averaging changes the denominator. Group by sensor before interpreting the result and decide how to display a group with no measurements.

## Reading path

1. [Compare aggregate functions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html)
2. [Review null handling](https://dev.mysql.com/doc/refman/8.4/en/problems-with-null.html)
3. [Check grouping rules](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def stats(values):
    present = [v for v in values if v is not None]
    return len(values), len(present), sum(present)/len(present) if present else None

assert stats([0,None,8]) == (3,2,4)
assert stats([None]) == (1,0,None)
assert stats([]) == (0,0,None)
```

## Limitations

Small integer fixtures with Python division. MySQL decimal precision and SQL modes must be tested separately. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
