"""A historical lottery draw analyzer - built from scratch -
computes descriptive statistics over past draws: how often each
number has appeared, how many draws it's been since each number
last appeared, and which pairs of numbers have appeared together
most often.

## This module is purely descriptive, not predictive

Each ball in a fair lottery draw is drawn independently of every
past draw - the numbers have no memory, so a number that hasn't
appeared in 50 draws is not "due" to appear any more than one that
appeared last week. Every function here answers a question about
the *past* ("how often has X occurred so far") honestly and
correctly, but none of them estimate or claim any ability to
predict a future draw's numbers. Treat the "overdue" terminology
below as what it is: a measure of how long a gap has been, not a
signal of anything about to happen.

## Why "overdue" counts the gap since last appearance, not total
frequency

A number can be rare overall yet have appeared recently, or common
overall yet currently mid-way through an unusually long gap -
these are different facts about the data. `overdue_gaps` looks at
each number's *most recent* appearance specifically and measures
how many draws have passed since then, which is a different (and
equally real, equally non-predictive) statistic from how many times
it's appeared across the whole history.

## Why pair counting looks at every unordered pair within a draw

Two numbers "appearing together" means both were present in the
same single draw, regardless of which position either was drawn
in - `most_common_pairs` builds every unordered 2-combination within
each individual draw and tallies how often each specific pair
co-occurs across the whole history, which is the direct, literal
reading of "how often have these two numbers come up together."
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations

__all__ = ["frequency", "overdue_gaps", "most_common_pairs"]


def frequency(draws):
    """Returns a `{number: count}` map of how many times each
    number has appeared across every draw in `draws` (a list of
    lists of numbers)."""
    counts = Counter()
    for draw in draws:
        counts.update(draw)
    return dict(counts)


def overdue_gaps(draws, number_range):
    """Returns a `{number: gap}` map of how many draws have passed
    since each number in `number_range` last appeared, counting the
    most recent draw as gap 0. A number that has never appeared
    gets a gap equal to the total number of draws."""
    total_draws = len(draws)
    last_seen = {}

    for index, draw in enumerate(draws):
        for number in draw:
            last_seen[number] = index

    gaps = {}
    for number in number_range:
        if number in last_seen:
            gaps[number] = total_draws - 1 - last_seen[number]
        else:
            gaps[number] = total_draws

    return gaps


def most_common_pairs(draws, top_n=10):
    """Returns the `top_n` most frequently co-occurring unordered
    number pairs across `draws`, as a list of `((a, b), count)`
    tuples sorted by count descending."""
    pair_counts = Counter()
    for draw in draws:
        for pair in combinations(sorted(set(draw)), 2):
            pair_counts[pair] += 1

    return sorted(pair_counts.items(), key=lambda item: item[1], reverse=True)[:top_n]
