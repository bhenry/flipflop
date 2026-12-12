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

part1 = 0
for instruction in instructions:
    inst = instruction.strip()

hall = list(range(100))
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

print(max(temps) * (1 + temps.index(max(temps))))

part2 = 0


part3 = 0
