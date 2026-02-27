import argparse
import yaml
import pandas as pd
import numpy as np
import json
import time
import logging
import os
import sys

def main():
    start_time = time.time()

    parser = argparse.ArgumentParser(description="MLOps Pipeline Task")
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)
    args = parser.parse_args()

    logging.basicConfig(
        filename=args.log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    logging.info("Job started")

    try:
        with open(args.config, 'r') as file:
            config = yaml.safe_load(file)
            
        seed = config['seed']
        window = config['window']
        version = config['version']
        
        logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")
        np.random.seed(seed)

        if not os.path.exists(args.input):
            raise FileNotFoundError("Missing input file.")
            
        df = pd.read_csv(args.input)
        
        if df.empty:
            raise ValueError("Empty input file.")
        if 'close' not in df.columns:
            raise KeyError("Missing required 'close' column in the dataset.")

        rows_processed = len(df)
        logging.info(f"Data loaded: {rows_processed} rows")

        df['rolling_mean'] = df['close'].rolling(window=window, min_periods=1).mean()
        logging.info(f"Rolling mean calculated with window={window}")

        df['signal'] = np.where(df['close'] > df['rolling_mean'], 1, 0)
        logging.info("Signals generated")

        signal_rate = float(df['signal'].mean())
        latency_ms = int((time.time() - start_time) * 1000)
        
        logging.info(f"Metrics: signal_rate={signal_rate:.4f} rows_processed={rows_processed}")

        metrics = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }
        
        with open(args.output, 'w') as outfile:
            json.dump(metrics, outfile, indent=4)
            
        # NEW REQUIREMENT: Print JSON to stdout
        print(json.dumps(metrics, indent=4))
        logging.info(f"Job completed successfully in {latency_ms}ms")

    except Exception as e:
        error_message = str(e)
        logging.error(f"Validation error or exception: {error_message}")
        
        error_version = config.get('version', 'v1') if 'config' in locals() else 'v1'
        
        error_metrics = {
            "version": error_version,
            "status": "error",
            "error_message": error_message
        }
        
        with open(args.output, 'w') as outfile:
            json.dump(error_metrics, outfile, indent=4)
            
        # NEW REQUIREMENT: Print JSON to stdout on error
        print(json.dumps(error_metrics, indent=4))
        sys.exit(1)

if __name__ == "__main__":
    main()