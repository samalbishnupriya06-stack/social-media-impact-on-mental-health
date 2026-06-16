import pandas as pd
import numpy as np
df = pd.read_csv("data/Teen_Mental_Health_Dataset.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.head())
print(df.shape)
print(df.info())
print(df.isnull().sum())
numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
for col in categorical_cols:
    df[col] = df[col].astype(str).str.strip().str.lower()
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())
for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])
print(df.describe())
for col in categorical_cols:
    print("\n", col)
    print(df[col].value_counts())
if "platform" in df.columns:
    df["platform"] = df["platform"].replace({
        "instagram": "Instagram",
        "tiktok": "TikTok",
        "both": "Both"
    })
if "platform" in df.columns:
    platform_dummies = pd.get_dummies(df["platform"], prefix="platform")
    df = pd.concat([df, platform_dummies], axis=1)
if "platform" in df.columns:
    print(df["platform"].value_counts())
if "platform" in df.columns:
    print(df.groupby("platform").mean(numeric_only=True))
if "platform" in df.columns:
    print(df.groupby("platform").size())
corr_matrix = df.corr(numeric_only=True)
print(corr_matrix)

print("Correlation between daily_social_media_hours and anxiety_level:")
print(corr_matrix.loc["daily_social_media_hours", "anxiety_level"])

corr_pairs = corr_matrix.unstack().dropna()
corr_pairs = corr_pairs[corr_pairs.index.get_level_values(0) != corr_pairs.index.get_level_values(1)]
corr_pairs = corr_pairs.sort_values(key=lambda s: s.abs(), ascending=False)
print("Top 5 strongest correlations:")
print(corr_pairs.head(5))

high_usage = df[df["daily_social_media_hours"] > 3]
print("High usage users:")
print(high_usage)

high_anxiety = df[df["anxiety_level"] > 7]
print("High anxiety users:")
print(high_anxiety)

age_group = df[df["age"].between(18, 25)]
print("Age 18 to 25:")
print(age_group)

print("Gender counts:")
print(df["gender"].value_counts())

print("Gender percentages:")
print(df["gender"].value_counts(normalize=True) * 100)

import os

os.makedirs("output", exist_ok=True)

insights = {
    "correlation_hours_anxiety": df["daily_social_media_hours"].corr(df["anxiety_level"]),
    "avg_hours_social_media": df["daily_social_media_hours"].mean(),
    "avg_anxiety_level": df["anxiety_level"].mean()
}

with open("output/key_statistics.txt", "w") as f:
    for key, value in insights.items():
        f.write(f"{key}: {value}\n")
        
df.to_csv("output/phase4_analysis_cleaned.csv", index=False)
