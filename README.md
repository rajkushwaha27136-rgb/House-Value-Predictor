# HomeWorth: House Value Estimator

Estimates California district house values with a likely range and a what-if chart.

## Features
- Gradient boosting on log prices
- Range from quantile models
- What-if chart for income
- Test error shown in the app

## Run locally
```bash
python -m venv .venv
.venv\Scripts\activate      # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy (Streamlit Community Cloud)
Push this folder to a GitHub repository, open share.streamlit.io, create an app, pick the repository and set the main file to `app.py`.

## Files
- `app.py`: user interface
- `logic.py`: core processing

## Limitations
Values reflect 1990 California districts, not current prices or single homes.
