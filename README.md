# Which 25 controls should we review?

**Chris Cooper · Applied data science for cybersecurity and audit**

Thirty years in technology, from Navy electronics to cybersecurity and audit, have shaped the questions I bring to data science. When a team can review only 25 of 500 evidence records each month, how much does the selection method matter?

## The decision

In a four-month simulation, a logistic regression ranking found **32 exceptions in 100 reviews**. Reviewing the oldest evidence first found **23**. The model still missed **128 of 160** exceptions. A higher yield can help direct investigations, but this sample cannot establish the overall exception rate.

| Monthly capacity | Total reviews | Oldest first | Model | Model precision | Model recall |
|---:|---:|---:|---:|---:|---:|
| 10 | 40 | 12 | 21 | 52.5% | 13.1% |
| 25 | 100 | 23 | 32 | 32.0% | 20.0% |
| 50 | 200 | 38 | 55 | 27.5% | 34.4% |

Precision measures the share of reviews that found an exception. Recall measures the share of all exceptions found. Doubling capacity from 25 to 50 produced 23 additional findings for 100 additional reviews.

## How the comparison works

1. Generate 6,000 independent records with evidence age in days, a prior exception flag and a count of recent changes. Each record has a simulated binary review outcome.
2. Fit the scaler and classifier on months 1–8. Freeze both before scoring months 9–12.
3. Rank the same monthly records by age and by predicted probability. Break ties by original row order. Give both policies the same review budget.
4. Reveal the simulated outcomes and count findings. [Monthly results](results.txt) include a tie in month 12 at 25 reviews.

## What would change the recommendation?

The simulation generates outcomes using the same mathematical form as the model. The baseline also sees fewer variables. This single run tests the evaluation method. It cannot show that machine learning beats a well-designed audit rule in practice.

A real team usually lacks outcomes for unreviewed records. Before relying on this ranking, compare it with a transparent rule using all three inputs and reserve some reviews for a random sample. Track severe misses separately. The current metric values every finding equally.

## Reproduce locally

Tested with Python 3.12. Run in PowerShell from the extracted project folder.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe triage.py
```

[Experiment](triage.py) · [Tests](test_triage.py) · [Next experiment](decision.md)

Initial code and analysis drafted with ChatGPT. All records are synthetic. No employer data or course submissions are included.
