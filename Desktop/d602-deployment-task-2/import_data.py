import sys
import pandas as pd
import mlflow
import os
# Default paths if no arguments provided
input_path = sys.argv[1] if len(sys.argv) > 1 else "flights.csv"
output_path = sys.argv[2] if len(sys.argv) > 2 else "raw_data.csv"

# Start an MLflow run
with mlflow.start_run():  # <-- ensures artifacts are logged properly
    # Load data
    data = pd.read_csv(input_path)
    # Save processed data
    data.to_csv(output_path, index=False)
    # Log the artifact to MLflow
    mlflow.log_artifact(output_path)
    print(f"Data imported from {os.path.abspath(input_path)} and saved to {os.path.abspath(output_path)}")