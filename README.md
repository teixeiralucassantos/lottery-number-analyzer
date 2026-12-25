# lottery-number-analyzer

A historical lottery draw analyzer - built entirely from scratch -
computes descriptive statistics over past draws: how often each
number has appeared, how many draws it's been since each number
last appeared, and which pairs of numbers have appeared together
most often.

## This tool is purely descriptive, not predictive

Each ball in a fair lottery draw is drawn independently of every
past draw - the numbers have no memory. A number that hasn't
appeared in 50 draws is not "due" to appear any more than one that
appeared last week. Every function here answers a question about
the *past* honestly and correctly, but none of them estimate or
claim any ability to predict a future draw. The demo below
deliberately shows frequencies staying close to the average across
500 simulated draws - that balanced result is the expected, correct
outcome for genuinely fair random draws, not a limitation of the
analysis.

## Decisions worth knowing

- **"Overdue" counts the gap since last appearance, not total
  frequency**: a number can be rare overall yet appeared recently,
  or common overall yet mid-way through a long gap - these are
  different, equally non-predictive facts about the data.
- **Pair counting looks at every unordered pair within a draw**:
  two numbers "appearing together" means both were present in the
  same single draw regardless of draw position, so every
  2-combination within each draw is tallied directly.

## Usage

```python
from lottery_number_analyzer import frequency, overdue_gaps, most_common_pairs

freq = frequency(historical_draws)
gaps = overdue_gaps(historical_draws, number_range=range(1, 50))
pairs = most_common_pairs(historical_draws, top_n=10)
```

## Tests

`pytest` (4 tests, each checked against a hand-computed expected
result) plus an end-to-end demo: 500 simulated fair draws showing
frequencies staying within a statistically reasonable range of the
average, exactly as fair randomness predicts.

- `test_matches_a_hand_tallied_pair_count` is the strongest
  available correctness check - every pair within every draw in a
  small crafted dataset is independently hand-tallied, and the one
  pair that genuinely co-occurs twice must be identified with the
  exact right count.

## Known limitations

- This is a statistics tool over historical data only; it has no
  predictive power over future draws, by the nature of independent
  random events, and makes no claim otherwise.
- `most_common_pairs` only considers unordered 2-combinations, not
  triples or larger groupings.
