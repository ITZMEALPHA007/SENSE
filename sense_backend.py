import pandas as pd
import numpy as np

def run_sense_engine(csv_path):
    df = pd.read_csv(csv_path)

    BASELINE_WINDOW = 3
    VIB_WEIGHT = 0.6
    TEMP_WEIGHT = 0.4
    SCALING_FACTOR = 15

    baseline = df.iloc[:BASELINE_WINDOW]

    vib_mean = baseline["vibration_mm_s"].mean()
    vib_std = baseline["vibration_mm_s"].std() or 0.1

    temp_mean = baseline["temperature_c"].mean()
    temp_std = baseline["temperature_c"].std() or 0.1

    def anomaly(row):
        vib_dev = abs(row["vibration_mm_s"] - vib_mean) / vib_std
        temp_dev = abs(row["temperature_c"] - temp_mean) / temp_std
        return (VIB_WEIGHT * vib_dev) + (TEMP_WEIGHT * temp_dev)

    df["anomaly_score"] = df.apply(anomaly, axis=1)
    df["health_score"] = (100 - df["anomaly_score"] * SCALING_FACTOR).clip(0).round(1)

    def status_alert(score):
        if score >= 80:
            return "Healthy", "Operating within normal parameters"
        elif score >= 50:
            return "Warning", "Abnormal pattern detected. Monitor closely"
        else:
            return "Critical", "Preventive maintenance required immediately"

    df[["status", "alert"]] = df["health_score"].apply(
        lambda x: pd.Series(status_alert(x))
    )

    return df
