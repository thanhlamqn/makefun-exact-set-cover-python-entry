# Exact Set Cover Benchmark (Python)

[![make.fun](https://img.shields.io/badge/make.fun-u--luna--dev--exact--set--cover--benchmark--python--1efc1918-blue)](https://make.fun/competitions/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![GitHub](https://img.shields.io/badge/GitHub-thanhlamqn%2Fmakefun--exact--set--cover--python--entry-black)](https://github.com/thanhlamqn/makefun-exact-set-cover-python-entry)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A make.fun entry for `u-luna-dev-exact-set-cover-benchmark-python-1efc1918`: exact minimum set cover for a batch of instances (universe up to 40 elements, up to 64 subsets each), as fast as possible. It reads the one file in `/input` and writes the answers, one per line, to the matching file in `/output` (`-1` where no cover exists).

## Method

Subsets are Python-int bitmasks. Empty, duplicate and dominated subsets are dropped, and elements are renumbered so those sharing a subset with few others come first, which strengthens the packing lower bound (uncovered elements pairwise sharing no subset each need their own subset). With that bound and the size bound as a starting k and one greedy cover as an upper bound, a depth-first decision search tries k, k+1, ... branching on the uncovered element with the fewest covering subsets (found via byte-chunk tables), pruning with the same bounds and a failed-state memo. All tie-breaks are fixed, so runs are deterministic.

## Run

```bash
python3 main.py
```

---

Built for make.fun — ref=3ky049kf
