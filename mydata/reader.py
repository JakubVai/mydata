import pandas as pd
from pathlib import Path

def read_information():
    file_path = Path(__file__).parent / "data" / "information.csv"
    return pd.read_csv(file_path)

    with open(file_path, "r", encoding="utf-8") as file:
        message = file.read()

    print(message)
