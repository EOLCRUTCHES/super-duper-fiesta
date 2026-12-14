"""Compare monthly review policies on a simulated control evidence register."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def simulate(seed=42):
    rng = np.random.default_rng(seed)
    month = np.repeat(np.arange(1, 13), 500)
    age = rng.integers(1, 181, month.size)
    prior = rng.binomial(1, .15, month.size)
    changes = rng.poisson(2, month.size)
    # Assumed relationship, deliberately favorable to logistic regression.
    log_odds = -5 + .015 * age + 1.5 * prior + .3 * changes
    failed = rng.binomial(1, 1 / (1 + np.exp(-log_odds)))
    return month, np.column_stack([age, prior, changes]), failed


def select(scores, budget):
    if not 0 < budget <= len(scores):
        raise ValueError("Budget must fit the monthly population")
    return np.argsort(-np.asarray(scores), kind="stable")[:budget]


def evaluate(budget=25, seed=42):
    month, features, outcomes = simulate(seed)
    train = month <= 8
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(features[train], outcomes[train])
    for m in range(9, 13):
        x, y = features[month == m], outcomes[month == m]
        scores = model.predict_proba(x)[:, 1]
        yield (m, int(y.sum()), int(y[select(x[:, 0], budget)].sum()),
               int(y[select(scores, budget)].sum()))


if __name__ == "__main__":
    for k in (10, 25, 50):
        rows = list(evaluate(k))
        print(f"\n{k} reviews per month")
        print("Month | All exceptions | Oldest first | Model")
        for m, total, old, model in rows:
            print(f"{m:5} | {total:14} | {old:12} | {model:5}")
        total, old, model = np.sum(rows, axis=0)[1:]
        print(f"Total | {total:14} | {old:12} | {model:5}")
