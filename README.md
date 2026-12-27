# Personal Budget Tracker

A simple web app to track income and expenses, with summaries and charts.

**Live demo:** https://budget-tracker-sowbarnika.streamlit.app

![Dashboard](screenshots/dashboard.png)

## Features
- Add income and expenses with category, date and note
- Delete transactions by ID
- Income, expense and balance summary
- Pie charts by category
- Monthly income vs expense bar chart

## Screenshots
| Expenses | Income |
|---|---|
| ![Expenses](screenshots/expense.png) | ![Income](screenshots/income.png) |

![Monthly summary](screenshots/monthly%20summary.png)

## Tech Stack
Python, Streamlit, SQLite, Pandas, Plotly

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Note
The live demo stores data in SQLite on a temporary disk, so it may reset. A production version would use PostgreSQL.
