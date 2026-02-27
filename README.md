# MLOps Engineering Internship: Technical Assessment

## 1. Setup Instructions
To install the necessary dependencies, run:
`pip install -r requirements.txt`

## 2. Local Execution Instructions
To run the pipeline locally, use the exact command below:
`python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log`

## 3. Docker Instructions
To build the Docker image, run:
`docker build -t mlops-task .`

To run the containerized job, run:
`docker run --rm mlops-task`

## 4. Expected Output
If successful, the `metrics.json` file will look like this:
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4991,
    "latency_ms": 46,
    "seed": 42,
    "status": "success"
}

## 5. Dependencies
The pipeline requires the following standard Python packages:
- pandas
- numpy
- pyyaml