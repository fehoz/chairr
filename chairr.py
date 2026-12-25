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
