[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ChristaNavisa/u-mfnakmal-best-one-line-of-python-04eb5875-r2/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ChristaNavisa/u-mfnakmal-best-one-line-of-python-04eb5875-r2/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python — r2

One line of Python that prints a Sierpinski triangle:

```python
print('\n'.join(''.join('#' if x&y==0 else ' ' for x in range(32)) for y in range(32)))
```

87 characters. A cell is `#` exactly when its coordinates share no
1-bit (`x & y == 0`) — that is Pascal's triangle mod 2, so a single
bitwise test draws the whole fractal. No libraries, no input, no
network: the line runs as written with plain Python 3 and prints the
32x32 triangle.

`main.py` writes this line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set), after checking it compiles
with Python's own `compile()` — so the emitted line is guaranteed to
run as written.
