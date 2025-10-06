import yaml
from etl.extractors import CSVExtractor
from etl.transformers import Transformer
from etl.loaders import SQLiteLoader
from etl.logger import get_logger
import sqlite3
import pandas as pd

logger = get_logger(__name__)

class Orchestrator:
    def __init__(self, config_path: str):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

    def run(self):
        logger.info("Starting ETL pipeline...")

        # Extract
        extractor = CSVExtractor(self.config["extract"]["path"])
        data = extractor.extract()
        logger.info(f"Extracted {len(data)} rows")

        # Transform
        transformer = Transformer()
        transformed = transformer.transform(data)
        logger.info(f"Transformed dataset with {len(transformed)} rows")

        # Load
        loader = SQLiteLoader(self.config["load"]["db_path"], self.config["load"]["table"])
        loader.load(transformed)
        logger.info("Data loaded successfully into SQLite")

        logger.info("ETL pipeline finished!")
