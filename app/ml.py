import os
import joblib
import numpy as np
from sklearn.ensemble import IsolationForest
from typing import Dict, Any

MODEL = None

FEATURE_KEYS = ["click_rate", "view_to_click", "ua_entropy", "publisher_ctr", "geo_distance"]

def featurize(features: Dict[str, Any]):
    return np.array([[float(features.get(k, 0.0)) for k in FEATURE_KEYS]])

def load_model(path: str):
    global MODEL
    if os.path.exists(path):
        MODEL = joblib.load(path)
    else:
        # Train a tiny model with synthetic data for demo
        rng = np.random.default_rng(42)
        X_good = rng.normal(loc=[0.2, 0.05, 0.7, 0.2, 1.0], scale=[0.05, 0.03, 0.1, 0.05, 0.5], size=(500, 5))
        X_bad  = rng.normal(loc=[0.98, 1.2, 0.05, 0.9, 0.05], scale=[0.05, 0.1, 0.02, 0.08, 0.05], size=(50, 5))
        X = np.vstack([X_good, X_bad])
        clf = IsolationForest(random_state=42, contamination=0.09)
        clf.fit(X)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump(clf, path)
        MODEL = clf
    return MODEL

def score_anomaly(features: Dict[str, Any]) -> float:
    if MODEL is None:
        raise RuntimeError("Model not loaded")
    vec = featurize(features)
    # IsolationForest: decision_function: higher -> less anomalous; we invert
    raw = MODEL.decision_function(vec)[0]  # approx [-0.5, +0.5]
    score = 1.0 - (raw + 0.5)  # map ~[0,1]
    score = max(0.0, min(1.0, float(score)))
    return score
