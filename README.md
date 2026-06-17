# Social Media Impact on Mental Health

## Project Overview

This project analyzes the relationship between social media usage and mental health using a survey dataset. The goal is to explore how variables such as time spent on social media, platform type, and anxiety score are related through data cleaning, descriptive statistics, correlation analysis, and visualizations.

## Objective

The main objective of this project is to identify patterns and possible relationships between social media usage and mental health indicators. The analysis focuses on understanding user behavior, category distributions, and numeric trends in the dataset.

## Tools Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Dataset

The dataset contains survey responses related to social media usage and mental health. It includes both numerical and categorical variables such as hours spent on social media, anxiety score, age, gender, and platform type.

The dataset that i've used is from Kaggle's dataset. The link of the dataset is :- https://www.kaggle.com/datasets/sunil123kumar/social-media-impact-on-mental-health?select=Teen_Mental_Health_Dataset.csv
## Methodology

The project was completed in the following steps:

1. Data loading.
2. Data cleaning and preprocessing.
3. Exploratory data analysis.
4. Correlation analysis.
5. Filtering and grouping.
6. Visualization using charts.
7. Saving results and insights.

## Key Findings

- Social media usage varies widely across respondents.
- Correlation analysis helps examine the relationship between hours spent on social media and anxiety score.
- Category counts and percentage breakdowns show how respondents are distributed across groups such as gender and platform.
- Histograms and pair plots help visualize the spread and relationships among numeric variables.
- Group-based summaries make it easier to compare trends across platform categories and other demographic groups.

## Charts Created

- Histogram of `hours_social_media`
- Histogram of `anxiety_score`
- Pair plot of numeric features
- Correlation matrix heatmap
- Bar chart of `gender` counts
- Bar chart of `platform` counts
- Percentage distribution charts for categorical variables
- Grouped comparison charts by platform or other categories

## Output Files

The project generates cleaned data, charts, and analysis outputs in the `output/` folder.

## How to Run

1. Open the project folder in VS Code or your terminal.
2. Activate the virtual environment if needed.
3. Run the main script:

```bash
python src/main.py
```

## Folder Structure

```md
social-media-effect-on-mental-health/
├── data/
├── output/
├── src/
│ ├── main.py
│ ├── data_cleaning.py
│ ├── analysis.py
│ └── visualization.py
├── README.md
└── venv/
```

## Conclusion

This project provides a clear exploratory analysis of social media usage and mental health. It is a data analytics project focused on identifying trends, relationships, and meaningful patterns in survey data.

## Feedback & Contributions
This is a learning project and I'd love feedback! Feel free to open an [Issue](../../issues) for suggestions, bugs, or improvement ideas, or submit a Pull Request directly.
