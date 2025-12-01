from presents import count_presents


def test_counts_presents_at_the_limit():
    assert count_presents([1, 2, 3, 4], min_size=2) == 3
