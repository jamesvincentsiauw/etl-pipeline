import pandas as pd

class CSVExtractor:
    def __init__(self, path: str):
        self.path = path

    def extract(self) -> pd.DataFrame:
        return pd.read_csv(self.path)
