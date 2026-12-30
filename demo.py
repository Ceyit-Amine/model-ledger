import hashlib
import json
from pathlib import Path
from random import Random
import os
os.environ["MLFLOW_ENABLE_TELEMETRY"] = "false"
import mlflow


def train(folder):
    db = Path(folder).resolve() / "tracking.db"
    mlflow.set_tracking_uri("sqlite:///" + db.as_posix())
    mlflow.set_experiment("local-demand")
    rng = Random(42)
    rows = [(x, 3*x + 8 + rng.uniform(-1, 1)) for x in range(100)]
    rng.shuffle(rows)
    fit, valid = rows[:80], rows[80:]
    fingerprint = hashlib.sha256(json.dumps(valid).encode()).hexdigest()
    xbar, ybar = (sum(col)/len(fit) for col in zip(*fit))
    slope = sum((x-xbar)*(y-ybar) for x, y in fit) / sum((x-xbar)**2 for x, _ in fit)
    records = []
    for model, m in [("mean", 0), ("linear", slope)]:
        bias = ybar - m*xbar
        mae = sum(abs(y-(m*x+bias)) for x, y in valid)/len(valid)
        with mlflow.start_run(run_name=model) as run:
            mlflow.log_params(dict(model=model, seed=42, holdout=fingerprint,
                                   slope=m, intercept=bias))
            mlflow.log_param("source_sha256", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
            mlflow.log_metric("mae", mae)
            key = run.info.run_id
        recorded = mlflow.get_run(key).data
        records.append((key, recorded.params["holdout"], recorded.metrics["mae"]))
    return records


if __name__ == "__main__":
    for entry in train("."):
        print("run, validation fingerprint, MAE", entry)

