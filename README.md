# MLOps Batch Job Pipeline

A deterministic, reproducible, and observable Python batch processing pipeline that calculates a rolling mean indicator on asset close prices, computes trading signals, logs execution traces, and prints performance metrics.

This is structured to resemble a production trading-signal pipeline (MetaStackerBandit).

## Project Layout

- `run.py`: The main batch processing pipeline.
- `config.yaml`: The YAML configuration file (defines seed, window size, and version).
- `data.csv`: OHLCV pricing dataset (use your own or run the simulator).
- `generate_sample_data.py`: A helper script to generate 10,000 rows of mock data for testing.
- `requirements.txt`: Python package dependencies.
- `Dockerfile`: Docker configuration to run the batch job in containerized environments.
- `metrics.json`: Output metrics JSON file (created automatically).
- `run.log`: Detailed pipeline log file (created automatically).

---

## Local Run Instructions

### 1. Environment Setup

It is recommended to use a Python virtual environment. Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Generate Sample Data (Optional)

If you don't have the original `data.csv` placed in the directory, you can generate a simulated one with 10,000 rows using:

```bash
python generate_sample_data.py
```

### 3. Run the Pipeline

Execute the pipeline using the following command structure:

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## Docker Build & Run Commands

You can build and run the pipeline inside a lightweight Docker container.

### 1. Build the Docker Image

```bash
docker build -t mlops-task .
```

### 2. Run the Container

Running the container will execute the batch pipeline, output metrics to stdout, and persist them within the container:

```bash
docker run --rm mlops-task
```

*Note: The Dockerfile includes an automated fallback to run `generate_sample_data.py` during the build phase if `data.csv` is not present in the directory.*

---

## Example metrics.json Output

### Success Case

```json
{
  "version": "v1",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.4990,
  "latency_ms": 12,
  "seed": 42,
  "status": "success"
}
```

### Error Case (e.g. invalid config or missing CSV)

```json
{
  "version": "v1",
  "status": "error",
  "error_message": "Dataset file not found at path: data.csv",
  "seed": 42
}
```
