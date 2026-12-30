"""Exact-arithmetic audit of the ProVIDBench abstract (arXiv:2612.44258).

Only numbers printed in the abstract are used. Toy models are labelled.
"""
from fractions import Fraction as F

VIDEOS = 180
MODELS = 3
DOMAINS = 4
ISSUES_LOWER = 600          # "over 600"
TRAIN_VIDEOS_LOWER = 3000   # "over 3k"
HUMAN_RATIO = F(785, 1000)  # 78.5% of human performance
F1_GAIN = F(2595, 10000)    # 25.95%
MSCORE_GAIN = F(68, 1000)   # 6.8%
CRITIC_PARAMS_B = 9


def cells():
    return MODELS * DOMAINS


def balanced_cell_size():
    """Videos per model x domain cell IF perfectly balanced (not stated)."""
    return F(VIDEOS, cells())


def issues_per_video_lower():
    return F(ISSUES_LOWER, VIDEOS)  # strict lower bound, exclusive


def issues_per_cell_lower():
    return F(ISSUES_LOWER, cells())


def train_to_bench_lower():
    return F(TRAIN_VIDEOS_LOWER, VIDEOS)


def human_gap():
    return 1 - HUMAN_RATIO


def gain_ratio():
    return F1_GAIN / MSCORE_GAIN


def baseline_cap_relative(gain):
    """Max baseline (as fraction of 1) if gain is relative and score <= 1."""
    return 1 / (1 + gain)


def baseline_cap_points(gain):
    """Max baseline if gain is in percentage points and score <= 100%."""
    return 1 - gain


def rounding_interval(printed, decimals):
    """True value interval [lo, hi) for a rounded printed percentage."""
    half = F(1, 2 * 10 ** decimals) / 100
    return printed - half, printed + half
