# EduWork Balance

### AI-Based Work and Academic Planning for Students

[![Live Demo](https://img.shields.io/badge/Live_Demo-934F49?style=for-the-badge&logo=streamlit&logoColor=white)](https://eduwork-balance.streamlit.app/)
![Python](https://img.shields.io/badge/Python-496B61?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-B8735A?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-847195?style=for-the-badge&logo=plotly&logoColor=white)

How much freelance work can a student realistically fit around
an academic schedule?

I developed EduWork Balance as part of my Artificial Intelligence
coursework to explore how students can allocate their available
time across freelance work, academic commitments and savings goals.

The application compares optimisation algorithms and visualises
the trade-offs between working hours, estimated earnings and
study time.

[Live Application](https://eduwork-balance.streamlit.app/) ·
[Planner Algorithms](planner.py) ·
[Dataset](rates.csv) ·
[Tests](test_planner.py)

---

## Application Preview

| Financial Dashboard | Algorithm Comparison |
|:---:|:---:|
| [![Dashboard](./dashboard.png)](./dashboard.png) | [![Comparison](./comparison.png)](./comparison.png) |

## Features

| Module | Functionality |
|---|---|
| Dashboard | Income distribution, workload and hourly earnings |
| Forecast | Income projections and rate-growth scenarios |
| Gig Ranker | Comparison of 15 freelance skills |
| Burnout & GPA | Illustrative academic and workload scenarios |
| Savings | Budget planning and savings projections |
| Roadmap | Skill development and example schedules |
| Planner Lab | Algorithm comparison and schedule allocation |

## Optimisation Approach

The planner allocates working hours across selected skills while
preserving reserved study time, respecting skill availability
and limiting freelance work to 25 hours per week.

| Algorithm | Implementation |
|---|---|
| Hill Climbing | Improves schedules through incremental one-hour changes |
| Genetic Algorithm | Evolves 32 candidate schedules over 25 generations |
| Exact Optimisation | Determines the best achievable allocation under fixed hourly rates and constraints |

The exact solution serves as a benchmark for evaluating both
search algorithms.

Users can choose between distributing hours across multiple
skills or prioritising their income target.

### Earnings Calculation

```math
E = 4\sum_{i=1}^{n} r_i h_i
```

Where `r` represents the hourly rate and `h` represents weekly
working hours allocated to each skill. Monthly estimates assume
four paid weeks.

For example, a student with 18 available hours who reserves
16 hours for studying has two hours remaining for freelance
work. At ₹359 per hour, the estimated four-week income is
**₹2,872**.

## Dataset and Methodology

The project uses aggregated statistics from **2,000 sample
freelance gig records** across three experience levels,
supplemented by illustrative rates and platform scores.

Ten skill categories use sample-derived statistics, while five
use assumptions from the original semester project.

During development, I found that the earnings column followed
a fixed mathematical formula. I therefore calculated earnings
directly and focused on the optimisation problem of allocating
limited working hours.

[Data Preparation](prepare.py) · [Processed Rates](rates.csv)

## Run Locally

```bash
git clone https://github.com/Shubhikhandelwal07/eduwork-balance.git
cd eduwork-balance
python -m venv .venv
```

Activate the virtual environment, then run

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.port 8502
```

Windows users can alternatively run `Start-EduWork.cmd` directly.

## Testing

```bash
python -m unittest -v
```

The Genetic Algorithm uses a fixed random seed to support
reproducible comparisons.

## Limitations

The application uses sample data and illustrative assumptions.
It does not retrieve live freelance listings. Earnings, savings
and academic workload projections are exploratory estimates.

---

**Shubhi Khandelwal**  
B.Tech Artificial Intelligence & Data Science · NMIMS Indore

[LinkedIn](https://www.linkedin.com/in/shubhi-khandelwal-a6811636a/) ·
[GitHub](https://github.com/Shubhikhandelwal07)

*Adapted from my original semester project with AI-assisted
development, interface refinement and testing.*
