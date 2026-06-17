import os


def analyze_data(df, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)

    insights = {}
    if "daily_social_media_hours" in df.columns and "anxiety_level" in df.columns:
        insights["correlation_hours_anxiety"] = df["daily_social_media_hours"].corr(df["anxiety_level"])
    else:
        insights["correlation_hours_anxiety"] = None

    if "daily_social_media_hours" in df.columns:
        insights["avg_hours_social_media"] = df["daily_social_media_hours"].mean()
    else:
        insights["avg_hours_social_media"] = None

    if "anxiety_level" in df.columns:
        insights["avg_anxiety_level"] = df["anxiety_level"].mean()
    else:
        insights["avg_anxiety_level"] = None

    key_statistics_path = os.path.join(output_dir, "key_statistics.txt")
    with open(key_statistics_path, "w", encoding="utf-8") as f:
        for key, value in insights.items():
            f.write(f"{key}: {value}\n")

    output_csv_path = os.path.join(output_dir, "phase4_analysis_cleaned.csv")
    df.to_csv(output_csv_path, index=False)

    return insights


if __name__ == "__main__":
    import pandas as pd

    df = pd.read_csv("data/cleaned_data.csv")
    insights = analyze_data(df)
    print("Analysis complete.")
    print(insights)
