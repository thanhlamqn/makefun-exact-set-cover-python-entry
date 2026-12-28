# Exact Set Cover Benchmark (Python)

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/thanhlamqn/makefun-exact-set-cover-python-entry/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/thanhlamqn/makefun-exact-set-cover-python-entry/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

A make.fun entry for `u-luna-dev-exact-set-cover-benchmark-python-1efc1918`: exact minimum set cover for a batch of instances (universe up to 40 elements, up to 64 subsets each), as fast as possible. It reads the one file in `/input` and writes the answers, one per line, to the matching file in `/output` (`-1` where no cover exists).

## Method

Subsets are Python-int bitmasks. Empty, duplicate and dominated subsets are dropped, and elements are renumbered so those sharing a subset with few others come first, which strengthens the packing lower bound (uncovered elements pairwise sharing no subset each need their own subset). With that bound and the size bound as a starting k and one greedy cover as an upper bound, a depth-first decision search tries k, k+1, ... branching on the uncovered element with the fewest covering subsets (found via byte-chunk tables), pruning with the same bounds and a failed-state memo. All tie-breaks are fixed, so runs are deterministic.

## Run

```bash
python3 main.py
```

---

Built for make.fun — ref=3ky049kf
