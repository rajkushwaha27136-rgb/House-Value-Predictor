import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split


def train(x, y):
    a, b, c, d = train_test_split(x, np.log(y), test_size=0.2, random_state=42)
    models = [GradientBoostingRegressor(loss="quantile", alpha=q, n_estimators=200, max_depth=4, random_state=1).fit(a, c)
              for q in (0.1, 0.5, 0.9)]
    rmse = float(np.sqrt(np.mean((np.exp(models[1].predict(b)) - np.exp(d)) ** 2)))
    return models, rmse


def estimate(models, rows):
    return np.sort(np.exp(np.array([m.predict(rows) for m in models])), axis=0)
