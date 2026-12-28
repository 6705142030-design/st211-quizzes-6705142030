# Week 1 — Roman Numeral Conversion & NumFinder

- **`roman.py` / `test_roman.py`**: Converts standard Roman numerals (`I`–`MMMCMXCIX`) to integers, covering single digits, additive and subtractive notation, lowercase/whitespace input, boundary values, and invalid inputs (`VX`, `XXC`, `IIII`, empty, non-string).
- **`num_finder.py` / `test_num_finder.py`**: Finds the smallest and largest values in a list, fixing the Week 1 `elif` bug by using two separate `if` checks.

## Run Tests

```bash
python -m pytest RomanConversion -v
```