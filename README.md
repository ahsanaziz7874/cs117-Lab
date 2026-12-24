# Campus Computer Lab Help Desk (CS-117 Open-Ended Lab)

All data is fictional.

| File | Purpose |
|---|---|
| `index.html`, `style.css` | Help desk web page |
| `devices_raw.csv`, `devices_clean.csv` | Data before and after cleaning |
| `devices.db`, `queries.sql` | SQLite database and queries |
| `backup_estimator.py` | Backup size and time estimator |
| `report.md` | Lab report |

## Run

    python -m http.server 8000      # then open http://localhost:8000
    python backup_estimator.py
