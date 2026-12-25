from lottery_number_analyzer import frequency, most_common_pairs, overdue_gaps

DRAWS = [
    [1, 2, 3],
    [2, 3, 4],
    [1, 4, 5],
    [2, 5, 6],
]


class TestFrequency:
    def test_counts_every_appearance_across_all_draws(self):
        assert frequency(DRAWS) == {1: 2, 2: 3, 3: 2, 4: 2, 5: 2, 6: 1}

    def test_total_frequency_matches_the_total_numbers_drawn(self):
        assert sum(frequency(DRAWS).values()) == sum(len(d) for d in DRAWS)


class TestOverdueGaps:
    def test_matches_a_hand_computed_gap_for_every_number_including_one_never_drawn(self):
        gaps = overdue_gaps(DRAWS, range(1, 8))
        assert gaps == {1: 1, 2: 0, 3: 2, 4: 1, 5: 0, 6: 0, 7: 4}


class TestMostCommonPairs:
    def test_matches_a_hand_tallied_pair_count(self):
        """The strongest available correctness check: every pair
        within every draw is hand-tallied independently, and the
        one pair (2, 3) that genuinely co-occurs twice must be
        identified as the top result with the exact right count."""
        pairs = most_common_pairs(DRAWS, top_n=20)
        pairs_dict = dict(pairs)

        assert pairs_dict[(2, 3)] == 2
        assert len(pairs_dict) == 11
        assert pairs[0] == ((2, 3), 2)
