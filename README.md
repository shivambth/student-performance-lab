# Student Performance Lab

A beginner-friendly Python data-analysis dashboard with a modern, glass-card visual style.

## What it does
- Loads the included practice dataset or an uploaded CSV.
- Filters students by score and participation level.
- Shows summary metrics and interactive charts.
- Lets you download the filtered records.

## Run on your computer
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the dashboard:
   ```bash
   streamlit run app.py
   ```

## Run online (no local setup)
1. Create a public GitHub repository and upload all files in this folder.
2. Open https://share.streamlit.io/
3. Sign in with GitHub and choose your repository.
4. Set the main file path to `app.py`, then deploy.

## CSV format for your own data
Your CSV must contain these columns:
- `student_id`
- `study_hours_per_day`
- `attendance_percent`
- `sleep_hours`
- `participation` (Low, Medium, or High)
- `final_score` (0 to 100)

## Dataset note
`student_data.csv` contains 120 **synthetic practice records** generated for this project. They are not real students or official research data.

## What to learn before presenting this project
- `pandas.read_csv()` and basic data cleaning
- `groupby()` and average calculations
- Scatter plots, histograms and bar charts
- Why correlation does not automatically mean causation

## Honest project description
Built a Python dashboard to explore relationships between study habits, attendance, sleep and student scores using Pandas, Streamlit and Plotly. The included data is synthetic and used for learning and demonstration.
