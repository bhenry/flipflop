import os
import sys
APP_DIR = os.path.abspath(__file__).split("flipflop")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

sample = """
"""
# lines = sample.strip().split("\n")

part1 = 0
too_cold = 0
for line in lines:
    n = int(line)
    if n < 60:
        too_cold += 60 - n
print(too_cold)

part2 = 0
s = 0
for line in lines:
    n = int(line)
    if n < 60:
        s += 60 - n
    elif n > 60:
        s += 5*(n - 60)
print(s)


part3 = 0
c = len(lines)
i = 0
for line in lines[:c//2]:
    t = int(line)
    d = int(lines[c // 2 + i])
    if t > d:
        part3 += 5*(t-d)
    elif t < d:
        part3 += (d-t)
    i += 1
print(part3)
