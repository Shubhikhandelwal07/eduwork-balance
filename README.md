<div align="center">

# EduWork Balance

### An AI-Based Freelance Work and Academic Planning Assistant

*Finding the balance between earning, learning and managing time.*

![Python](https://img.shields.io/badge/Python-496B61?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-B8735A?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-847195?style=for-the-badge&logo=plotly&logoColor=white)
![Artificial Intelligence](https://img.shields.io/badge/Artificial_Intelligence-934F49?style=for-the-badge)

<br>

[![Live Application](https://img.shields.io/badge/Launch_EduWork_Balance-934F49?style=for-the-badge&logo=streamlit&logoColor=white)](https://eduwork-balance.streamlit.app/)

<br>

**2,000 Sample Gig Records · 15 Skills · 7 Interactive Views · 3 Optimisation Methods**

[Planner Algorithms](planner.py) &nbsp;·&nbsp;
[Rate Dataset](rates.csv) &nbsp;·&nbsp;
[Automated Tests](test_planner.py) &nbsp;·&nbsp;
[Application Code](app.py)

</div>

---

## Project Overview

How much freelance work can a student realistically take on
without compromising their academic commitments?

I developed EduWork Balance around this question as part of
my Artificial Intelligence coursework.

The application helps students explore freelance opportunities,
allocate their available working hours and evaluate whether
their income and savings goals are achievable alongside their
academic schedule.

It combines optimisation algorithms, financial planning and
interactive visualisations to explore the relationship between
time, workload and earning potential.

---

## Application Preview

| **Financial Dashboard** | **Optimisation Comparison** |
|:---:|:---:|
| [![Dashboard](./dashboard.png)](./dashboard.png) | [![Algorithm Comparison](./comparison.png)](./comparison.png) |
| Income distribution, workload and performance analysis | Comparison of scheduling algorithms and earning potential |

<p align="center">
  <em>Click either screenshot to view it in full resolution.</em>
</p>

<p align="center">
  <a href="https://eduwork-balance.streamlit.app/">
    <strong>Explore the Live Application ↗</strong>
  </a>
</p>

---

## Project at a Glance

| Attribute | Details |
|---|---|
| Project Type | AI-Based Decision Support System |
| Domain | Artificial Intelligence and Optimisation |
| Sample Records | 2,000 |
| Freelance Skills | 15 |
| Interactive Views | 7 |
| Weekly Work Limit | 25 Hours |
| Planning Strategies | Spread Hours and Reach Goal Sooner |
| Development Platform | Python and Streamlit |
| Deployment | Streamlit Community Cloud |

---

## Core Features

### 01. Workload and Income Dashboard

An interactive overview of the student's proposed weekly
schedule and estimated financial outcomes.

- Estimated monthly earnings
- Skill-wise income distribution
- Effective hourly earnings
- Academic and freelance workload
- Portfolio performance radar
- Freelance platform comparisons

### 02. Income Forecasting

Explore how changes in hourly rates could influence future
earning potential.

- Configurable 24-period forecasting
- Income target comparison
- Rate-growth sensitivity analysis
- Downloadable CSV reports

### 03. Freelance Skill Ranking

Compare fifteen freelance skills using a combination of
hourly rates, demand and competition.

The ranking system helps users explore which skills may offer
better earning opportunities under the selected assumptions.

### 04. Workload and Academic Scenarios

Explore how different allocations of study and freelance
hours could affect a student's weekly routine.

- Illustrative workload indicators
- Contributing factor analysis
- Academic performance scenarios
- Stress and workload heatmaps

These visualisations are exploratory scenarios and have not
been validated as medical or academic predictions.

### 05. Savings and Financial Planning

- Income and expenditure allocation
- Savings target tracking
- Savings projections across 36 periods
- Hypothetical investment growth scenarios

### 06. Personal Development Roadmap

- Suggested skill development milestones
- Example weekly schedules
- Academic and freelance time allocation
- Skills to practise

### 07. Planner Lab

An experimental workspace for comparing optimisation methods,
working-hour allocations and estimated earnings.

Users can inspect hourly rate assumptions, compare algorithm
outputs and download their proposed plan.

---

## Artificial Intelligence and Optimisation

The central problem in EduWork Balance is deciding how to
allocate limited working hours across multiple freelance skills
while respecting academic commitments.

Three optimisation approaches are implemented and compared.

| Algorithm | Approach |
|---|---|
| **Hill Climbing** | Improves an existing schedule through incremental one-hour changes. |
| **Genetic Algorithm** | Explores alternative schedules through population-based search. |
| **Exact Optimisation** | Calculates the best achievable allocation under the defined fixed-rate constraints. |

### Genetic Algorithm Configuration

| Parameter | Value |
|---|---|
| Population Size | 32 |
| Generations | 25 |
| Reproducibility | Seeded Population |
| Allocation Unit | One Hour |
| Maximum Paid Work | 25 Hours per Week |

The exact solution provides a benchmark for evaluating how
closely the two search algorithms approach the best available
schedule.

[Explore the Optimisation Algorithms](planner.py)

---

## Mathematical Formulation

The planner estimates earnings using hourly rates and
allocated working hours.

### Estimated Monthly Income

```math
E = 4\sum_{i=1}^{n} r_i h_i
```

Where

| Symbol | Description |
|---|---|
| E | Estimated income over four weeks |
| rᵢ | Hourly rate for skill i |
| hᵢ | Weekly hours allocated to skill i |
| n | Number of selected skills |

### Time Constraints

```math
\sum_{i=1}^{n} h_i \leq \min(25,H-S)
```

```math
0 \leq h_i \leq C_i
```

Where

- **H** represents total available weekly hours.
- **S** represents reserved study hours, within available time.
- **Cᵢ** represents the maximum available hours for an individual skill.

### Planning Strategies

| Strategy | Objective |
|---|---|
| Spread Hours | Distribute available time across selected skills according to their relative rates. |
| Reach Goal Sooner | Minimise the income shortfall, then minimise working hours and favour higher earnings. |

---

## Example Scenario

Consider a student preparing for examinations while attempting
to earn supplementary income through freelance work.

| Input | Value |
|---|---|
| Experience Level | Intermediate |
| Selected Skills | Data Cleaning, Graphic Design, UI/UX Design |
| Available Weekly Hours | 18 |
| Reserved Study Hours | 16 |
| Remaining Working Hours | 2 |
| Four-Week Income Goal | ₹18,000 |
| Selected Hourly Rate | ₹359 |

Assuming two hours of Graphic Design work are available
each week, the estimated income becomes

```math
2 \times 359 \times 4 = ₹2,872
```

| Estimated Outcome | Value |
|---|---:|
| Income Target | ₹18,000 |
| Estimated Earnings | ₹2,872 |
| Remaining Shortfall | ₹15,128 |

This scenario illustrates how academic commitments can limit
earning potential and why evaluating the feasibility of an
income target is an important part of financial planning.

---

## Dataset and Data Preparation

The original coursework dataset contains **2,000 sample
freelance gig records**.

The application uses grouped statistics derived from these
records alongside illustrative assumptions.

| Component | Description |
|---|---|
| Sample Dataset | 2,000 freelance gig records |
| Data-Derived Categories | 10 |
| Illustrative Categories | 5 |
| Observed Experience Levels | Beginner, Intermediate and Advanced |
| Additional Experience Level | Expert, using an illustrative 20% premium |
| Key Variables | Hourly rate, demand, competition and availability |

The original earnings column follows a direct mathematical
relationship between hourly price, weekly hours and four
working weeks.

For this reason, earnings are calculated directly from rates
and allocations. This avoids training a predictive model to
reproduce an existing formula.

The original dataset has not been independently verified.
Only aggregated statistics are included in the repository.

[Processed Rate Dataset](rates.csv) ·
[Data Preparation Script](prepare.py)

---

## Application Workflow

```mermaid
flowchart TD
    A[Student Inputs] --> B[Skills and Experience]
    A --> C[Available Hours and Study Commitments]
    A --> D[Income and Savings Goals]

    B --> E[Rate and Opportunity Analysis]
    C --> F[Time Constraint Evaluation]
    D --> G[Goal Assessment]

    E --> H[Optimisation Engine]
    F --> H
    G --> H

    H --> I[Hill Climbing]
    H --> J[Genetic Algorithm]
    H --> K[Exact Solution]

    I --> L[Schedule Comparison]
    J --> L
    K --> L

    L --> M[Interactive Dashboard]
    M --> N[Income Forecast]
    M --> O[Workload Analysis]
    M --> P[Savings Planning]

    style A fill:#F5E4DC,stroke:#B8735A,color:#432C27
    style H fill:#DCEBE3,stroke:#496B61,color:#263F36
    style L fill:#EBE1F0,stroke:#847195,color:#40374A
    style M fill:#F5E4DC,stroke:#B8735A,color:#432C27
```

---

## Technology Stack

| Category | Technologies and Techniques |
|---|---|
| Programming Language | Python |
| Application Framework | Streamlit |
| Artificial Intelligence | Hill Climbing, Genetic Algorithms |
| Optimisation | Constraint-Based Scheduling, Exact Optimisation |
| Data Processing | Pandas, NumPy |
| Data Visualisation | Plotly |
| Interface Design | HTML, CSS |
| Testing | Python unittest |
| Version Control | Git and GitHub |
| Deployment | Streamlit Community Cloud |

---

## Repository Structure

| File | Purpose |
|---|---|
| [`app.py`](app.py) | Main application and interactive dashboard |
| [`planner.py`](planner.py) | Optimisation algorithms and earnings calculations |
| [`prepare.py`](prepare.py) | Dataset preparation and aggregation |
| [`rates.csv`](rates.csv) | Processed freelance rate statistics |
| [`style.css`](style.css) | Application styling and visual design |
| [`test_planner.py`](test_planner.py) | Automated planner tests |
| [`dashboard.png`](dashboard.png) | Financial dashboard preview |
| [`comparison.png`](comparison.png) | Algorithm comparison preview |
| [`requirements.txt`](requirements.txt) | Python dependencies |
| [`Start-EduWork.cmd`](Start-EduWork.cmd) | Windows startup script |

---

## Installation and Setup

### Prerequisites

- Python 3.12 or 3.13
- Git
- VS Code or another Python development environment

### 1. Clone the repository

```bash
git clone https://github.com/Shubhikhandelwal07/eduwork-balance.git
cd eduwork-balance
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Install dependencies

**Windows**

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux**

```bash
.venv/bin/python -m pip install -r requirements.txt
```

### 4. Launch the application

**Windows**

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8502
```

**macOS / Linux**

```bash
.venv/bin/python -m streamlit run app.py --server.port 8502
```

Open [http://localhost:8502](http://localhost:8502) in your browser.

### Quick Start for Windows

Windows users can also launch the application using the
included startup script.

```powershell
.\Start-EduWork.cmd
```

The script creates a local virtual environment and installs
the required dependencies on the first launch.

---

## Testing and Reproducibility

Automated tests are included to evaluate the planner's
allocation logic and optimisation behaviour.

Run the following command with the virtual environment active.

```bash
python -m unittest -v
```

The Genetic Algorithm uses a seeded population to support
reproducible comparisons.

To regenerate the processed rate dataset using a compatible
local copy of the original coursework CSV, run

```bash
python prepare.py "path/to/dataset.csv"
```

[View Automated Tests](test_planner.py)

---

## Limitations

- Hourly rates are based on sample data and illustrative assumptions.
- The application does not retrieve live freelance job listings.
- Earnings depend on the availability of paid work at the assumed rates.
- Monthly estimates represent four paid working weeks.
- Academic performance and workload scenarios are illustrative.
- Investment projections use hypothetical returns.
- The suggested schedule does not account for an actual university timetable.

EduWork Balance is intended for educational exploration and
comparative planning.

---

## Future Development

- [ ] Integrate updated freelance market datasets.
- [ ] Incorporate actual academic timetable constraints.
- [ ] Evaluate additional optimisation algorithms.
- [ ] Introduce uncertainty in freelance rates and gig availability.
- [ ] Conduct usability testing with student freelancers.
- [ ] Compare estimated earnings with observed freelance outcomes.

---

## What I Learned

One of the most interesting parts of this project was discovering
that a schedule with higher earnings may still be unsuitable for
a student with limited time.

Working with Hill Climbing, Genetic Algorithms and an exact
solution helped me understand how different optimisation methods
approach the same problem.

I also learned the importance of choosing an appropriate modelling
technique. Since the original dataset calculated earnings through
a fixed formula, the more meaningful challenge was deciding how
to allocate working hours efficiently.

This project brought together artificial intelligence,
optimisation, data visualisation and application development
within a problem relevant to student life.

---

<div align="center">

## Author

### Shubhi Khandelwal

B.Tech in Artificial Intelligence & Data Science  
SVKM’s NMIMS, Indore · Class of 2028

[![LinkedIn](https://img.shields.io/badge/LinkedIn-496B61?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/shubhi-khandelwal-a6811636a/)
[![GitHub](https://img.shields.io/badge/GitHub-333333?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Shubhikhandelwal07)
[![Email](https://img.shields.io/badge/Email-934F49?style=for-the-badge&logo=gmail&logoColor=white)](mailto:shubhikhandelwalnmims7@gmail.com)

---

[Explore the Live Application](https://eduwork-balance.streamlit.app/)

</div>

*Adapted from my original semester project with AI-assisted
development, interface refinement and testing.*
