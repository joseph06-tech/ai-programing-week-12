from pathlib import Path

import pandas as pd

from analysis import 정제


DATA_DIR = Path(__file__).parent
scores_df = pd.read_csv(DATA_DIR / "scores_2026.csv")
mini_df = pd.read_csv(DATA_DIR / "mini.csv")


def test_scores_2026_has_100_clean_rows():
    df_clean = 정제(scores_df)

    assert len(df_clean) == 100


def test_clean_classes_are_1ban_and_2ban():
    df_clean = 정제(scores_df)

    assert set(df_clean["반"].unique()) == {"1반", "2반"}


def test_class_score_sums_equal_total_score_sum():
    df_clean = 정제(scores_df)
    class_score_sum = df_clean.groupby("반")["점수"].sum().sum()

    assert class_score_sum == df_clean["점수"].sum()


def test_mini_first_class_average_is_80():
    df_clean = 정제(mini_df)
    first_class_average = df_clean.groupby("반")["점수"].mean()["1반"]

    assert first_class_average == 80.0
