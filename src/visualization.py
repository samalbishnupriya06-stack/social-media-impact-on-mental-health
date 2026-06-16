import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
import os
import json

df = pd.read_csv("data/cleaned_data.csv")
sns.set_style("darkgrid")

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar('daily_social_media_hours', 'anxiety_level', color='skyblue', edgecolor='black', width=0.6)
ax.set_xlabel('Daily Social Media Hours', fontsize=12, fontweight='bold')
ax.set_ylabel('Anxiety Level', fontsize=12, fontweight='bold')
ax.set_title('Relationship between Social Media Usage and Anxiety', fontsize=14, fontweight='bold', pad=15, rotation=45)
ax.grid(axis='y', linestyle='--', alpha=0.7) 
ax.bar_label(bars, padding=3)
plt.savefig('output/charts/bar_chart_anxiety.png')

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(df['addiction_level'], df['age'], color='coral', edgecolor='black')
ax.set_xlabel('Addiction Level', fontsize=12, fontweight='bold')
ax.set_ylabel('Age', fontsize=12, fontweight='bold')
ax.set_title('Relationship between Social Media Usage and Age', fontsize=14, fontweight='bold', pad=15, rotation=45)
plt.savefig('output/charts/scatter_plot_age.png')

os.makedirs("output", exist_ok=True)

df = pd.read_csv("data/cleaned_data.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

numeric_cols = df.select_dtypes(include="number").columns.tolist()

if len(numeric_cols) == 0:
    print("No numeric columns found.")
else:
    sns.set_theme(style="whitegrid")

    pair_df = df[numeric_cols].dropna()
    if pair_df.shape[1] >= 2 and len(pair_df) > 1:
        sample_df = pair_df.sample(min(len(pair_df), 300), random_state=42)
        pairplot = sns.pairplot(sample_df, diag_kind="hist", corner=True)
        pairplot.fig.suptitle("Pair Plot of Numeric Features", y=1.02)
        pairplot.fig.savefig("output/charts/pair_plot.png", dpi=200, bbox_inches="tight")
        with open("output/charts/pair_plot.png.meta.json", "w") as f:
            json.dump(
                {
                    "caption": "Pair Plot of Numeric Features",
                    "description": "Seaborn pair plot showing relationships among numeric variables."
                },
                f
            )
        plt.close("all")

    for col in numeric_cols:
        plt.figure(figsize=(8, 5))
        sns.histplot(df[col].dropna(), kde=True, bins=20, color="steelblue")
        plt.title(f"Distribution of {col}")
        plt.xlabel(col)
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig(f"output/charts/distribution_{col}.png", dpi=200, bbox_inches="tight")
        with open(f"output/charts/distribution_{col}.png.meta.json", "w") as f:
            json.dump(
                {
                    "caption": f"Distribution of {col}",
                    "description": f"Seaborn distribution plot for {col}."
                },
                f
            )
        plt.close()

    corr = df[numeric_cols].corr()
    corr.to_csv("output/correlation_matrix.csv")

    print("All charts saved in output/")