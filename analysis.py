from pathlib import Path

import pandas as pd

def 정제(df):
    df_clean = df.copy()

    # 점수가 비어 있는 행을 삭제한다.
    df_clean = df_clean.dropna(subset=["점수"])
    print(f"점수 결측 행 삭제 후: {len(df_clean)}행")

  
    # 반과 과목의 앞뒤 공백을 제거한다.
    df_clean["반"] = df_clean["반"].str.strip()
    df_clean["과목"] = df_clean["과목"].str.strip()
    print(f"공백 제거 후: {len(df_clean)}행")

    # 점수가 0 이상 100 이하인 행만 남긴다.
    df_clean = df_clean[df_clean["점수"].between(0, 100)]
    print(f"점수 범위 정리 후: {len(df_clean)}행")

    # 완전히 같은 행을 제거한다.
    df_clean = df_clean.drop_duplicates()
    print(f"중복 행 제거 후: {len(df_clean)}행")

    return df_clean


def 반별평균(df):
    반별_통계 = (
        df.groupby("반")["점수"]
        .agg(["count", "mean", "median", "max"])
        .round(2)
        .rename(
            columns={
                "count": "개수",
                "mean": "평균",
                "median": "중앙값",
                "max": "최댓값",
            }
        )
    )
    print(반별_통계)
    return 반별_통계["평균"]


if __name__ == "__main__":
    df = pd.read_csv(Path(__file__).parent / "scores_2026.csv")
    cleaned_df = 정제(df)

    print(f"\n정제")
    print(sorted(cleaned_df["반"].unique()))
    print(sorted(cleaned_df["과목"].unique()))

    print(f"\n필터링")
    df_math = cleaned_df[cleaned_df["과목"] == "수학"]
    print(len(df_math))
    df_응용 = cleaned_df[(cleaned_df["반"] == "2반") & (cleaned_df["점수"] >= 80)]
    print(len(df_응용))

    print(f"\n그룹화")
    평균_반별 = cleaned_df.groupby("반")["점수"].mean()
    print(평균_반별)

    평균_과목반별 = cleaned_df.groupby(["과목", "반"])["점수"].mean()
    print(평균_과목반별)

    print(f"\n통계")
    반별_평균값 = 반별평균(cleaned_df)
    print(반별_평균값)

    print(cleaned_df.groupby("반")["점수"].sum().sum())
    print(cleaned_df["점수"].sum())
    print(cleaned_df.groupby("반")["점수"].count().sum())
    print(len(cleaned_df))