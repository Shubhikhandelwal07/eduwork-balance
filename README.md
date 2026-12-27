# EduWork Balance

[![Live Demo](https://img.shields.io/badge/Live_Demo-934F49?style=for-the-badge&logo=streamlit&logoColor=white)](https://eduwork-balance.streamlit.app/)
![Python](https://img.shields.io/badge/Python-496B61?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-B8735A?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-847195?style=for-the-badge&logo=plotly&logoColor=white)

A weekly planner for students balancing freelance work, study time and a savings target. My original semester project asked how much paid work fits around classes. This version lets you compare two answers: spreading hours across a portfolio or prioritising the income goal.

![Dashboard with income mix and performance radar](dashboard.png)

## Run on Windows

Extract the entire archive to a new folder. Double-click **Start-EduWork.cmd**. It creates a local virtual environment, installs the dependencies and starts Streamlit on http://localhost:8502. The first launch requires internet access and Python on PATH. Keep the window open. Press Ctrl+C to stop.

Manual alternative in Command Prompt from the project folder (Python 3.12 or 3.13):

```bat
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m unittest -v
.venv\Scripts\python.exe -m streamlit run app.py --server.port 8502
```

## Try an exam week

Select Intermediate, Data cleaning, Graphic Design and UI/UX Design. Choose 18 free hours and reserve 16 for study. Set the four-week goal to ₹18,000 and select **Reach goal sooner**. With at least 2 hours available in Graphic Design, the estimated total is 2 × ₹359 × 4 = ₹2,872. Reduce study reservations to see what changes.

## Seven views

- **Dashboard** shows income mix, effective rate, study time, portfolio radar and platform scores.
- **Forecast** compares a configurable 24-period rate-growth scenario with the income target. The shaded region is a sensitivity range. Download the table as CSV.
- **Gig ranker** scores fifteen skills using hourly rate, demand and competition. The values for selected skills are highlighted.
- **Burnout & GPA** preserves the gauge, factor bars, example GPA paths and stress heatmap. These are unvalidated scenarios from the project, not health or academic predictions.
- **Savings** models a sample budget and 36 periods of contributions under hypothetical returns. A month here means four paid weeks. No returns are guaranteed.
- **Roadmap** includes milestones, a sample schedule and skills to practise. The schedule places study and paid hours in example time slots without knowing your actual class timetable.
- **Planner lab** compares allocations and provides the hourly rate ranges, source labels and a plan download.

## How the planner works

Each skill has a whole-hour cap. The planner protects reserved study time and limits paid work to 25 hours. Spread mode distributes hours by relative rates. Goal mode minimises the shortfall, then hours, then favours higher earnings. Hill climbing changes one hour per step. The genetic algorithm uses a seeded population of 32 plans for 25 generations. With fixed rates, the highest paying available hours maximise income for each possible number of hours. That exact solution powers goal mode and checks both searches.

## Sample and assumptions

The supplied coursework CSV contains 2,000 example records. The source has not been independently verified. Only grouped statistics are included. To rebuild rates.csv after installing dependencies, run python prepare.py followed by the local CSV path. Ten gig categories use sample rates, demand and competition across three experience levels. Expert rates use an illustrative 20% premium over advanced rates. The other five categories and platform scores use assumptions from the original app. No live job listings are fetched.

The earnings column in all 2,000 source rows equals optimal price × weekly hours × four. The app estimates earnings directly from rates and allocations instead of training a model to reproduce this formula.

Shubhi Khandelwal · NMIMS Indore. Adapted from the original semester dashboard with AI assistance for the planner, visual redesign and tests.
