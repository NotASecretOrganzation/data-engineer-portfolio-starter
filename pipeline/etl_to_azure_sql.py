import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine


def build_connection_string() -> str:
    load_dotenv()
    server = os.getenv("AZURE_SQL_SERVER")
    database = os.getenv("AZURE_SQL_DATABASE")
    username = os.getenv("AZURE_SQL_USERNAME")
    password = os.getenv("AZURE_SQL_PASSWORD")
    driver = os.getenv("AZURE_SQL_DRIVER", "ODBC Driver 18 for SQL Server")

    if not all([server, database, username, password]):
        raise ValueError("Missing one or more Azure SQL environment variables.")

    return (
        f"mssql+pyodbc://{username}:{password}@{server}/{database}"
        f"?driver={driver.replace(' ', '+')}&Encrypt=yes&TrustServerCertificate=no"
    )


def main() -> None:
    processed_file = Path("data/processed/cleaned_data.csv")
    if not processed_file.exists():
        raise FileNotFoundError("Expected cleaned file at data/processed/cleaned_data.csv")

    df = pd.read_csv(processed_file)
    engine = create_engine(build_connection_string())
    df.to_sql("sales_clean", engine, schema="staging", if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into staging.sales_clean")


if __name__ == "__main__":
    main()
