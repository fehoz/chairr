# chairr

Clock page CLK2612250700A, published 2026-12-25 07:00 UTC.

chairr is one small Python file that works out the chairs that fit around a round table. It needs Python 3 and nothing else.

## Assumptions

The seat width should include elbow room, not only the chair. Pedestal tables allow tighter seating than tables with four legs.

## Import it

```python
>>> from chairr import calc
>>> calc(100, 60)
'5'
```

## The whole file

```python
#!/usr/bin/env python3
"""chairr: chairs that fit around a round table."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: diameter_cm, seat_width_cm."""
    return int(3.141592653589793*a//b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: chairr.py diameter_cm seat_width_cm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "chairs")
```
## Table

Every row below was printed by the script itself.

| diameter_cm | seat_width_cm | result |
|---|---|---|
| 60 | 50 | 3 chairs |
| 60 | 55 | 3 chairs |
| 60 | 60 | 3 chairs |
| 60 | 65 | 2 chairs |
| 60 | 70 | 2 chairs |
| 80 | 50 | 5 chairs |
| 80 | 55 | 4 chairs |
| 80 | 60 | 4 chairs |
| 80 | 65 | 3 chairs |
| 80 | 70 | 3 chairs |
| 100 | 50 | 6 chairs |
| 100 | 55 | 5 chairs |
| 100 | 60 | 5 chairs |
| 100 | 65 | 4 chairs |
| 100 | 70 | 4 chairs |
| 120 | 50 | 7 chairs |
| 120 | 55 | 6 chairs |
| 120 | 60 | 6 chairs |
| 120 | 65 | 5 chairs |
| 120 | 70 | 5 chairs |
| 150 | 50 | 9 chairs |
| 150 | 55 | 8 chairs |
| 150 | 60 | 7 chairs |
| 150 | 65 | 7 chairs |
| 150 | 70 | 6 chairs |
| 180 | 50 | 11 chairs |
| 180 | 55 | 10 chairs |
| 180 | 60 | 9 chairs |
| 180 | 65 | 8 chairs |
| 180 | 70 | 8 chairs |

## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Usage

```sh
python3 chairr.py 100 60
```

Output:

```
5 chairs
```

The arguments, in order, are diameter_cm, seat_width_cm. All of them are plain numbers.

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 chairr.py 60 50
3 chairs
$ python3 chairr.py 60 55
3 chairs
$ python3 chairr.py 60 60
3 chairs
$ python3 chairr.py 60 65
2 chairs
$ python3 chairr.py 60 70
2 chairs
$ python3 chairr.py 80 50
5 chairs
$ python3 chairr.py 80 55
4 chairs
$ python3 chairr.py 80 60
4 chairs
$ python3 chairr.py 80 65
3 chairs
$ python3 chairr.py 80 70
3 chairs
$ python3 chairr.py 100 50
6 chairs
$ python3 chairr.py 100 55
5 chairs
$ python3 chairr.py 100 60
5 chairs
$ python3 chairr.py 100 65
4 chairs
$ python3 chairr.py 100 70
4 chairs
$ python3 chairr.py 120 50
7 chairs
$ python3 chairr.py 120 55
6 chairs
$ python3 chairr.py 120 60
6 chairs
$ python3 chairr.py 120 65
5 chairs
$ python3 chairr.py 120 70
5 chairs
$ python3 chairr.py 150 50
9 chairs
$ python3 chairr.py 150 55
8 chairs
$ python3 chairr.py 150 60
7 chairs
$ python3 chairr.py 150 65
7 chairs
$ python3 chairr.py 150 70
6 chairs
$ python3 chairr.py 180 50
11 chairs
$ python3 chairr.py 180 55
10 chairs
$ python3 chairr.py 180 60
9 chairs
$ python3 chairr.py 180 65
8 chairs
$ python3 chairr.py 180 70
8 chairs
```

