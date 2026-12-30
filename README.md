# 20 · Model ledger

Compare tracked regression experiments. **Passed.** [Demo and acceptance output](EVIDENCE.md)

[Implementation](demo.py) · [Acceptance source](test_demo.py) · [Portfolio](https://ceyit-amine.github.io/Portfolio/#portfolio)

## Architecture

~~~mermaid
flowchart LR
    N0["Seeded dataset"] --> N1["Split"] --> N2["Two fits"] --> N3["MLflow"]
~~~

## Installation and usage

Use Python 3.12 or 3.13 with venv and pip. Review requirements.txt and resolved wheels before installation. Use a separate virtual environment in this directory. Python 3.14 compatibility is unverified. Run commands from this folder. 

### Windows PowerShell

~~~powershell
# Prepare once
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt

# Demo
.\.venv\Scripts\python.exe demo.py

# Acceptance
.\.venv\Scripts\python.exe -m unittest -v
~~~

### Linux / WSL

~~~bash
# Prepare once
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt

# Demo
.venv/bin/python demo.py

# Acceptance
.venv/bin/python -m unittest -v
~~~


## Lab exercise

Compare the run IDs, holdout digests and mean absolute errors. Read the recorded slope and intercept in the tracking database.

**Acceptance goal** — verify common holdout and lower validation error. The execution record contains the commands, terminal output and exit codes.

## What I learned

A constant predictor is a useful baseline. Reusing the validation split isolates the effect of fitting a slope.

## Security and limitations

MLflow stores metadata locally. Use only synthetic features and no remote tracking settings. A small noisy line cannot demonstrate production generalization.

## Attribution

[DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp#readme) is the learning reference. This is an independent exercise with original source and fixtures. Upstream content remains under its own terms. See the [implementation reference](https://mlflow.org/docs/latest/ml/tracking/).

## Optional isolated alternative

If the native toolchain is unavailable, use a local Linux Docker engine after reviewing the build inputs. Each run uses fresh storage.

~~~sh
docker build -t ep25-20 .
docker run --rm --network none ep25-20
docker run --rm --network none ep25-20 python -m unittest -v
~~~

## Verified Docker commands

Run in this directory using Linux containers. Runtime networking is disabled. The image tag is specific to this test run. Build it before using the homepage command.

~~~sh
docker build -t ep25-check-20:local .
docker run --rm --network none --memory 1g --cpus 2 ep25-check-20:local
docker run --rm --network none --memory 1g --cpus 2 ep25-check-20:local python -m unittest -v
~~~
