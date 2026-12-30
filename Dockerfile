FROM python:3.12-slim
WORKDIR /lab
COPY requirements.txt .
RUN pip install --only-binary=:all: --no-cache-dir -r requirements.txt
COPY demo.py test_demo.py ./
ENV USER=portfolio GIT_PYTHON_REFRESH=quiet PYTHONDONTWRITEBYTECODE=1 HOME=/tmp MLFLOW_ENABLE_TELEMETRY=false
RUN useradd --uid 10001 --no-create-home portfolio && chown 10001 /lab
USER 10001
CMD ["python","demo.py"]
