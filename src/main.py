from data_cleaning import clean_data
from analysis import analyze_data
from visualization import create_visualizations


def main():
    cleaned_df = clean_data(
        input_path="data/Teen_Mental_Health_Dataset.csv",
        output_path="data/cleaned_data.csv",
    )
    insights = analyze_data(cleaned_df, output_dir="output")
    create_visualizations(cleaned_df, output_dir="output")

    print("Pipeline complete.")
    print("Saved cleaned data to data/cleaned_data.csv")
    print("Saved key statistics to output/key_statistics.txt")
    print("Saved visualizations to output/charts/")
    print("Insights:")
    for key, value in insights.items():
        print(f"- {key}: {value}")


if __name__ == "__main__":
    main()

