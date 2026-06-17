import json
import os

import matplotlib.pyplot as plt
import seaborn as sns


def create_visualizations(df, output_dir="output"):
    charts_dir = os.path.join(output_dir, "charts")
    os.makedirs(charts_dir, exist_ok=True)

    sns.set_style("darkgrid")

    if "daily_social_media_hours" in df.columns and "anxiety_level" in df.columns:
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.scatter(
            df["daily_social_media_hours"],
            df["anxiety_level"],
            color="skyblue",
            edgecolor="black",
            alpha=0.7,
        )
        ax.set_xlabel("Daily Social Media Hours", fontsize=12, fontweight="bold")
        ax.set_ylabel("Anxiety Level", fontsize=12, fontweight="bold")
        ax.set_title("Relationship between Social Media Usage and Anxiety", fontsize=14, fontweight="bold", pad=15)
        ax.grid(axis="y", linestyle="--", alpha=0.7)
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, "scatter_anxiety_vs_hours.png"), dpi=150)
        plt.close()

    if "addiction_level" in df.columns and "age" in df.columns:
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.scatter(
            df["addiction_level"],
            df["age"],
            color="coral",
            edgecolor="black",
            alpha=0.7,
        )
        ax.set_xlabel("Addiction Level", fontsize=12, fontweight="bold")
        ax.set_ylabel("Age", fontsize=12, fontweight="bold")
        ax.set_title("Relationship between Addiction Level and Age", fontsize=14, fontweight="bold", pad=15)
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, "scatter_addiction_vs_age.png"), dpi=150)
        plt.close()

    df = df.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if len(numeric_cols) == 0:
        print("No numeric columns found for visualization.")
        return

    sns.set_theme(style="whitegrid")

    pair_df = df[numeric_cols].dropna()
    if pair_df.shape[1] >= 2 and len(pair_df) > 1:
        sample_df = pair_df.sample(min(len(pair_df), 300), random_state=42)
        pairplot = sns.pairplot(sample_df, diag_kind="hist", corner=True)
        pairplot.fig.suptitle("Pair Plot of Numeric Features", y=1.02)
        pairplot.fig.savefig(os.path.join(charts_dir, "pair_plot.png"), dpi=200, bbox_inches="tight")
        plt.close("all")
        with open(os.path.join(charts_dir, "pair_plot.png.meta.json"), "w", encoding="utf-8") as f:
            json.dump(
                {
                    "caption": "Pair Plot of Numeric Features",
                    "description": "Seaborn pair plot showing relationships among numeric variables.",
                },
                f,
            )

    for col in numeric_cols:
        plt.figure(figsize=(8, 5))
        sns.histplot(df[col].dropna(), kde=True, bins=20, color="steelblue")
        plt.title(f"Distribution of {col}")
        plt.xlabel(col)
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig(os.path.join(charts_dir, f"distribution_{col}.png"), dpi=200, bbox_inches="tight")
        plt.close()
        with open(os.path.join(charts_dir, f"distribution_{col}.png.meta.json"), "w", encoding="utf-8") as f:
            json.dump(
                {
                    "caption": f"Distribution of {col}",
                    "description": f"Seaborn distribution plot for {col}.",
                },
                f,
            )

    corr = df[numeric_cols].corr()
    corr.to_csv(os.path.join(output_dir, "correlation_matrix.csv"))

    print("All charts saved in output/")


if __name__ == "__main__":
    import pandas as pd

    df = pd.read_csv("data/cleaned_data.csv")
    create_visualizations(df)
