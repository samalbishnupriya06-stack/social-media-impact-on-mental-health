import pandas as pd
df = pd.read_csv("data/Teen_Mental_Health_Dataset.csv")
print(df.head(5))
print(df.info())
print(df.shape)
count_missing_values = df.isnull().sum()
missing_values = df.columns[df.isnull().any()].tolist()
print("missing_values:", missing_values)
check_duplicates = df.duplicated().sum()
print("check_duplicates:", check_duplicates)
print("dtypes:")
print(df.dtypes)
print(df.columns.tolist())
numeric_cols = ["age","daily_social_media_hours","sleep_hours","screen_time_before_sleep","academic_performance","physical_activity","stress_level","anxiety_level","addiction_level","depression_label"]
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")
df["gender"] = df["gender"].map({"male": 0, "female": 1})
df["platform_usage"] = df["platform_usage"].astype(str).str.strip().str.lower()

df["platform_usage"] = df["platform_usage"].replace({
    "instagram": "Instagram",
    "tiktok": "TikTok",
    "both": "Both"
})
df["social_interaction_level_code"] = df["social_interaction_level"].map({
    "low": 0,
    "medium": 1,
    "high": 2
})
df.to_csv('data/cleaned_data.csv', index=False)
print("Cleaned dataset saved successfully!")