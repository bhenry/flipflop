import os
import sys
APP_DIR = os.path.abspath(__file__).split("flipflop")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

instructions = raw.split("\n")[0].strip()

sample = """
"""
# lines = sample.strip().split("\n")

pos = 0
temps = [0] * 100

for inst in instructions:
    inst = inst.strip()
    if inst == "<":
        pos -= 1
        if pos == -1: pos = 99
    elif inst == ">":
        pos += 1
        if pos == 100: pos = 0
    temps[pos] += 1

print("part1:", max(temps) * (1 + temps.index(max(temps))))

r = 0
w = 0
temp = 0

for dr, dw in zip(instructions, reversed(instructions)):
    dr = dr.strip()
    dw = dw.strip()
    if dr == "<":
        r -= 1
        if r == -1: r = 99
    elif dr == ">":
        r += 1
        if r == 100: r = 0
    if dw == "<":
        w -= 1
        if w == -1: w = 99
    elif dw == ">":
        w += 1
        if w == 100: w = 0
    if r == w: temp += 1

print("part2:", temp)

pos = 0
temps = [0] * 100

for r, w in zip(instructions, reversed(instructions)):
    r = r.strip()
    w = w.strip()
    if r == "<":
        pos -= 1
        if pos == -1: pos = 99
    elif r == ">":
        pos += 1
        if pos == 100: pos = 0
    if w == "<":
        pos += 1
        if pos == 100: pos = 0
    elif w == ">":
        pos -= 1
        if pos == -1: pos = 99
    temps[pos] += 1

print("part3:", max(temps) * (1 + temps.index(max(temps))))
