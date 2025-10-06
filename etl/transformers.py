import pandas as pd
import numpy as np
import re

class Transformer:
    """Transformer that parses messy salary strings into min, max, and average."""

    def __init__(self, config=None):
        self.config = config or {}

    def parse_salary(self, salary_str: str):
        """
        Parse messy salary strings like:
        "2000 - 5000 NZD/month", "3k-5k NZD", "3500 NZD"
        Returns (salary_min, salary_max)
        """
        if pd.isna(salary_str):
            return np.nan, np.nan

        # Remove non-digit characters except dash
        cleaned = re.sub(r"[^\d\-kK]", "", salary_str)
        # Convert k/K to 1000
        cleaned = re.sub(r"(\d+)[kK]", lambda m: str(int(m.group(1)) * 1000), cleaned)

        # Extract numbers
        nums = re.findall(r"\d+", cleaned)
        if len(nums) == 0:
            return np.nan, np.nan
        elif len(nums) == 1:
            return int(nums[0]), int(nums[0])
        else:
            return int(nums[0]), int(nums[1])

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()

        # Drop rows missing essential fields
        df.dropna(subset=['Title', 'Salary', 'Type'], inplace=True)

        # Normalize text
        text_cols = ['Title', 'Company', 'Location', 'Type', 'Description']
        for col in text_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip().str.title()

        # Normalize Type
        df['Type'] = df['Type'].replace({
            'Fulltime': 'Full-Time',
            'Fulltime ': 'Full-Time',
            'Full-Time': 'Full-Time',
            'Part-Time': 'Part-Time',
            'Casual': 'Casual'
        })

        # Parse salary
        df[['salary_min', 'salary_max']] = df['Salary'].apply(
            lambda x: pd.Series(self.parse_salary(x))
        )
        df['salary_avg'] = df[['salary_min', 'salary_max']].mean(axis=1)

        # Filter by config
        min_salary = self.config.get('min_salary_avg', 0)
        allowed_types = self.config.get('types', ['Full-Time'])
        df = df[(df['Type'].isin(allowed_types)) & (df['salary_avg'] >= min_salary)]

        # Normalize dates
        df['Posted_date'] = pd.to_datetime(df['Posted_date'], errors='coerce', dayfirst=True)

        df.reset_index(drop=True, inplace=True)
        return df
