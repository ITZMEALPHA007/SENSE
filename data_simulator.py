import pandas as pd
import time
import random
from datetime import datetime

FILE = "conveyor_raw_data.csv"

vibration = 1.5
temperature = 50
load = 58

data = []

print("Live conveyor data simulator started...")

while True:
    vibration += random.uniform(0.02, 0.08)
    temperature += random.uniform(0.3, 0.8)
    load += random.uniform(0.1, 0.3)

    timestamp = datetime.now().strftime("%H:%M:%S")

    data.append([
        timestamp,
        round(vibration, 2),
        round(temperature, 1),
        round(load, 1)
    ])

    df = pd.DataFrame(
        data[-20:],
        columns=["timestamp", "vibration_mm_s", "temperature_c", "load_percent"]
    )

    df.to_csv(FILE, index=False)

    time.sleep(3)
