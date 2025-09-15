# CORD-19 Data Analysis

This project analyzes the CORD-19 dataset's `metadata.csv` file to explore COVID-19 research papers. It includes data cleaning, basic analysis, visualizations, and a Streamlit app.

## Setup
1. Install dependencies: `pip install pandas matplotlib seaborn streamlit wordcloud`
2. Download `metadata.csv` from [Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).
3. Run the analysis script: ` analysis.py`
4. Run the Streamlit app: `streamlit run app.py`

## Files
- `analysis.py`: python file with data loading, cleaning, and visualizations.
- `app.py`: Streamlit app for interactive exploration.
- `*.png`: Visualization files.

## Findings
- Most papers were published in 2020, reflecting the peak of COVID-19 research.
- Top journals include [list top journals].
- Common words in titles: "COVID-19", "coronavirus", "pandemic".
