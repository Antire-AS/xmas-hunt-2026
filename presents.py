# Fragment 14: word 9 = krumkake


def count_presents(sizes: list[int], min_size: int) -> int:
    """Count presents at least min_size big enough for the sleigh."""
    return sum(1 for s in sizes if s >= min_size)
