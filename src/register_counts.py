"""Computes the coverage measures reported in the manuscript from maps/variable_register.csv.

Definitions (Section 4.3). V is every predictor the cascade specifies, including variables whose usable step
falls after the prediction point p; those stay in V and count against coverage, so coverage reaches 100% only
when every specified variable is in the dataset and usable by p. The unavailable set is the set of candidate-
dataset fields whose usable step falls after p (status unavailable_at_prediction or post_outcome); post-outcome
fields, recorded after the outcome itself, are the narrower subset. Unavailable fields are excluded from V.
Record step is the step at which a value is created, taken from its source; usable step equals record step
throughout because the public datasets carry no refresh or integration timing. Master data and historical
aggregates are available from Step 1. Prediction points: Case A before carrier tender (after Step 3);
Case B at order release (after Step 2).

Usage: python src/register_counts.py
"""
import pandas as pd
from pathlib import Path

PREDICTION_POINT = {"A": 3, "B": 2}
reg = pd.read_csv(Path(__file__).parent.parent / "maps" / "variable_register.csv")
rows = []
for case, g in reg.groupby("case"):
    p = PREDICTION_POINT[case]
    unavailable = g.status.isin(["post_outcome", "unavailable_at_prediction"])
    pred = g[~unavailable]
    avail = pred[pred.status == "in_dataset"]
    valid = avail[pd.to_numeric(avail.usable_step) <= p]
    t = pred[pred["class"] == "timing"]
    rows.append({"case": case, "prediction_point_after_step": p, "specified_predictors": len(pred),
                 "in_dataset": len(avail), "in_dataset_and_valid_at_prediction_point": len(valid),
                 "specification_coverage": round(len(valid) / len(pred), 3),
                 "timing_variables": len(t), "timing_in_dataset_and_valid": int(((t.status == "in_dataset") & (pd.to_numeric(t.usable_step, errors="coerce") <= p)).sum()),
                 "timing_coverage": round(((t.status == "in_dataset") & (pd.to_numeric(t.usable_step, errors="coerce") <= p)).sum() / len(t), 3),
                 "unavailable_at_prediction_fields": int(unavailable.sum()),
                 "post_outcome_fields": int((g.status == "post_outcome").sum()),
                 "specified_after_prediction_point": int((pd.to_numeric(pred.usable_step, errors="coerce") > p).sum()),
                 "captured_elsewhere": int((pred.status == "captured_elsewhere").sum()), "not_captured": int((pred.status == "not_captured").sum())})
out = pd.DataFrame(rows)
out.to_csv(Path(__file__).parent.parent / "results" / "register_counts.csv", index=False)
print(out.T.to_string())
