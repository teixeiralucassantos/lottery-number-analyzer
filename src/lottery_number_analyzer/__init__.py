"""Statistical analysis of historical lottery draws (frequency, overdue numbers, pairs), built from scratch."""

from .analyzer import frequency, most_common_pairs, overdue_gaps

__version__ = "0.1.0"

__all__ = ["frequency", "overdue_gaps", "most_common_pairs"]
