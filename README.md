# set-cover-blitz-python

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/yutostore-ind/set-cover-blitz-python/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/yutostore-ind/set-cover-blitz-python/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Exact minimum set cover for a batch of instances (universe up to 40
elements, up to 64 subsets each), in pure Python, built for speed.

`main.py` reads the batch from `/input/<id>.in` and writes one answer
per instance to `/output/<id>.out`: the fewest subsets whose union is
the whole universe, or `-1` when some element is in no subset.

## How it works

- Subsets are Python integer bitmasks; duplicates and subsets contained
  in another subset are dropped before searching.
- A greedy cover gives an upper bound. An iterative-deepening
  depth-first search then tests k = lower bound, lower bound + 1, ...
  until a cover of k subsets exists.
- Branching picks an uncovered element that lies in few subsets and
  tries only the maximal covers among the subsets containing it,
  largest first.
- Nodes are pruned by a packing bound (elements pairwise sharing no
  subset each need their own subset), by the largest cover any single
  subset can still make of the uncovered elements, and by a memo of
  uncovered sets already proven uncoverable with k subsets.
