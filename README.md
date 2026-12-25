# Set Cover Blitz — packing-bound branch search

[![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/ansyahh/set-cover-blitz-dec26/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/ansyahh/set-cover-blitz-dec26/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Entry for the make.fun bounty "Set Cover Blitz: Minimum Subsets in Least
CPU": for each instance in a batch, print the exact minimum number of
subsets covering the universe, or -1 when some element is in no subset.

## Method

Subsets are bit masks; duplicates, empty subsets and dominated subsets
(one contained in another) are dropped. A greedy cover gives an upper
bound. Lower bounds come from a packing of elements no two of which
share a subset, from subset sizes, and from a dual-feasible weighting
(each element weighted by the inverse size of the largest subset
holding it). Between the bounds, a depth-first decision search for a
cover of k subsets (k from the lower bound up) branches on the
uncovered element with the fewest covering subsets, tries candidates
by decreasing gain with dominated gains skipped, prunes by the packing
bound, and memoizes failed states.

The program reads the batch from the single file in
`$MAKEFUN_INPUT_DIR` (default `/input`) and writes answers to the
matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## License

MIT
