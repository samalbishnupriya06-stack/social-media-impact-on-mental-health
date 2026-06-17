import os
import pandas as pd


def clean_data(input_path="data/Teen_Mental_Health_Dataset.csv", output_path="data/cleaned_data.csv"):
    df = pd.read_csv(input_path)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    numeric_cols = [
        "age",
        "daily_social_media_hours",
        "sleep_hours",
        "screen_time_before_sleep",
        "academic_performance",
        "physical_activity",
        "stress_level",
        "anxiety_level",
        "addiction_level",
        "depression_label",
    ]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "gender" in df.columns:
        df["gender"] = df["gender"].astype(str).str.strip().str.lower()

    if "platform_usage" in df.columns:
        df["platform_usage"] = df["platform_usage"].astype(str).str.strip().str.lower()
        df["platform_usage"] = df["platform_usage"].replace(
            {
                "instagram": "Instagram",
                "tiktok": "TikTok",
                "both": "Both",
            }
        )

    if "social_interaction_level" in df.columns:
        df["social_interaction_level_code"] = df["social_interaction_level"].map(
            {
                "low": 0,
                "medium": 1,
                "high": 2,
            }
        )

    for col in df.columns:
        if df[col].dtype.kind in "biufc":
            df[col] = df[col].fillna(df[col].median())
        else:
            mode = df[col].mode()
            df[col] = df[col].fillna(mode.iloc[0] if not mode.empty else "")

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    clean_data()
    print("Cleaned dataset saved successfully!")
