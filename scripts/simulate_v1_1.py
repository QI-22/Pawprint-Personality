"""Reproducible synthetic simulation for Pawprint Personality scoring v1.1.

Run:
    python scripts/simulate_v1_1.py

Requires:
    numpy

This is a synthetic stress-test only. It is not a model of real-world dog
behaviour prevalence and does not establish assessment validity.
"""
from __future__ import annotations

import numpy as np

SEED = 20261223
N_SAMPLES = 1000
ANSWER_CODES = np.array([0.0, 30.0, 70.0, 100.0])

NAMES = [
    "暖场小队长", "慢热侦察员", "派对领航员", "稳稳搭档",
    "奇思妙嗅家", "温柔界线家", "社交调频师", "自在独行客",
    "静观哨兵", "安静守候者", "灵感追踪手", "灵活合拍家",
]

# Dimension order: SOC, COL, ENE, ALS, PRO, ADA.
DIMENSION_VECTORS = np.array([
    [92, 68, 62, 28, 22, 88],
    [48, 58, 45, 78, 38, 58],
    [96, 68, 96, 35, 20, 78],
    [55, 90, 35, 25, 35, 94],
    [55, 68, 88, 48, 18, 82],
    [72, 58, 45, 52, 90, 72],
    [82, 65, 55, 32, 32, 82],
    [35, 48, 68, 35, 20, 90],
    [40, 50, 42, 92, 58, 60],  # Quiet Sentinel, Scheme C
    [45, 62, 20, 22, 48, 96],
    [60, 86, 90, 45, 18, 72],
    [78, 78, 65, 45, 45, 84],
], dtype=float)

# Cross-feature order: X01 ... X10.
CROSS_VECTORS = np.array([
    [5, 0, 0, 5, 55, 70, 65, 60, 5, 10],
    [55, -5, 15, -15, -35, -15, 0, -35, 5, -5],
    [0, 0, 0, -10, 40, 80, 75, 55, 5, 15],
    [15, 10, 5, 35, 65, 20, 20, 65, 35, 15],
    [25, -15, 15, -45, 35, 20, 45, 15, 10, 5],
    [35, 0, 0, 10, 5, -55, -10, 15, 0, 5],
    [10, 55, 0, 10, 45, 55, 15, 40, 5, 15],
    [20, -25, -15, -25, 55, 0, 25, 45, -10, 15],
    [35, -10, 0, 0, -35, -40, -20, -35, 0, -25],
    [55, 5, 10, 25, 65, -25, 0, 65, 35, 25],
    [15, -15, 15, -35, 15, 25, 45, 10, 20, 10],
    [5, 0, 5, 0, 25, 35, 35, 25, 10, 15],
], dtype=float)


def calculate_dimension_scores(raw: np.ndarray) -> np.ndarray:
    """Return six dimension scores for complete raw answer-code rows."""
    scored = raw.copy()
    # Q16-Q20 are reverse-scored for their primary dimensions.
    scored[:, 15:20] = 100.0 - raw[:, 15:20]

    result = np.zeros((raw.shape[0], 6), dtype=float)

    # Primary items: SOC Q01-Q03.
    result[:, 0] = scored[:, 0:3].mean(axis=1)

    # Primary COL: Q04-Q06 and reverse-scored Q19.
    result[:, 1] = (
        scored[:, 3] + scored[:, 4] + scored[:, 5] + scored[:, 18]
    ) / 4.0

    # ENE: Q07-Q09 plus Q06 as a 0.25 auxiliary contribution.
    result[:, 2] = (
        scored[:, 6] + scored[:, 7] + scored[:, 8] + 0.25 * scored[:, 5]
    ) / 3.25

    # ALS: Q10-Q12 plus Q13, Q16, Q20 as 0.25 auxiliary contributions.
    # Auxiliary directions for Q13/Q16/Q20 use raw forward codes.
    result[:, 3] = (
        scored[:, 9] + scored[:, 10] + scored[:, 11]
        + 0.25 * raw[:, 12] + 0.25 * raw[:, 15] + 0.25 * raw[:, 19]
    ) / 3.75

    # Primary PRO: Q13-Q15.
    result[:, 4] = scored[:, 12:15].mean(axis=1)

    # ADA: reverse-scored Q16-Q18 and Q20, plus Q12 reversed as auxiliary.
    result[:, 5] = (
        scored[:, 15] + scored[:, 16] + scored[:, 17] + scored[:, 19]
        + 0.25 * (100.0 - scored[:, 11])
    ) / 4.25

    return result


def calculate_cross_features(raw: np.ndarray) -> np.ndarray:
    """Calculate X01-X10 from raw A/B/C/D codes before reverse scoring."""
    return np.column_stack([
        raw[:, 0] - raw[:, 1],    # X01 = Q01 - Q02
        raw[:, 1] - raw[:, 2],    # X02 = Q02 - Q03
        raw[:, 3] - raw[:, 4],    # X03 = Q04 - Q05
        raw[:, 4] - raw[:, 5],    # X04 = Q05 - Q06
        raw[:, 17] - raw[:, 9],   # X05 = Q18 - Q10
        raw[:, 1] - raw[:, 12],   # X06 = Q02 - Q13
        raw[:, 2] - raw[:, 14],   # X07 = Q03 - Q15
        raw[:, 15] - raw[:, 10],  # X08 = Q16 - Q11
        raw[:, 18] - raw[:, 4],   # X09 = Q19 - Q05
        raw[:, 19] - raw[:, 17],  # X10 = Q20 - Q18
    ])


def calculate_matches(dimension_scores: np.ndarray, cross: np.ndarray) -> np.ndarray:
    """Return sample-by-persona match scores using the v1.1 70/30 rule."""
    centred_dog = dimension_scores[:, None, :] - 50.0
    centred_personas = DIMENSION_VECTORS[None, :, :] - 50.0

    dot = np.sum(centred_dog * centred_personas, axis=2)
    norm = (
        np.linalg.norm(centred_dog, axis=2)
        * np.linalg.norm(centred_personas, axis=2)
    )
    cosine = np.divide(dot, norm, out=np.zeros_like(dot), where=norm > 1e-12)
    dimension_similarity = 50.0 * (1.0 + cosine)

    # Complete random samples have all 10 cross-features available.
    cross_distance = np.mean(
        np.abs(cross[:, None, :] - CROSS_VECTORS[None, :, :]), axis=2
    )
    cross_similarity = 100.0 - cross_distance / 2.0

    return 0.70 * dimension_similarity + 0.30 * cross_similarity


def main() -> None:
    rng = np.random.RandomState(SEED)
    answer_indices = rng.randint(0, 4, size=(N_SAMPLES, 20))
    raw = ANSWER_CODES[answer_indices]

    dimensions = calculate_dimension_scores(raw)
    cross = calculate_cross_features(raw)
    matches = calculate_matches(dimensions, cross)

    winners = np.argmax(matches, axis=1)
    winner_counts = np.bincount(winners, minlength=len(NAMES))

    top_two = np.argsort(matches, axis=1)[:, -2:]
    top_two_counts = np.bincount(top_two.ravel(), minlength=len(NAMES))

    ordered = np.sort(matches, axis=1)
    gaps = ordered[:, -1] - ordered[:, -2]

    print(f"seed={SEED}; samples={N_SAMPLES}; answers=A/B/C/D equally likely")
    print("\nPersona allocation:")
    print("persona\twins\tshare_pct\ttop2_count")
    for i, name in enumerate(NAMES):
        print(
            f"{name}\t{winner_counts[i]}\t"
            f"{winner_counts[i] / N_SAMPLES * 100:.1f}\t{top_two_counts[i]}"
        )

    print("\nWinner margin:")
    for threshold in (1, 2, 5):
        print(f"gap < {threshold}: {np.sum(gaps < threshold)} ({np.mean(gaps < threshold) * 100:.1f}%)")
    print(f"gap > 10: {np.sum(gaps > 10)} ({np.mean(gaps > 10) * 100:.1f}%)")
    print(f"mean gap: {np.mean(gaps):.2f}")
    print(f"median gap: {np.median(gaps):.2f}")


if __name__ == "__main__":
    main()
