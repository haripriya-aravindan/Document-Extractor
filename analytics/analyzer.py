import pandas as pd

from logger import get_logger

logger = get_logger(__name__)


def analyze_dataset(df):
    """
    Analyze the uploaded dataset and return
    general information about it.
    """

    logger.info("Starting dataset analysis")

    analysis = {}

    # -----------------------------
    # Dataset Size
    # -----------------------------
    analysis["rows"] = len(df)
    analysis["columns"] = len(df.columns)

    logger.info(
        "Dataset Size: %d rows × %d columns",
        analysis["rows"],
        analysis["columns"],
    )

    # -----------------------------
    # Column Names
    # -----------------------------
    analysis["column_names"] = list(df.columns)

    # -----------------------------
    # Missing Values
    # -----------------------------
    analysis["missing_values"] = df.isna().sum().to_dict()

    # -----------------------------
    # Duplicate Rows
    # -----------------------------
    analysis["duplicate_rows"] = int(df.duplicated().sum())

    # -----------------------------
    # Numeric Columns
    # -----------------------------
    analysis["numeric_columns"] = (
        df.select_dtypes(include="number")
        .columns
        .tolist()
    )

    # -----------------------------
    # Text Columns
    # -----------------------------
    analysis["text_columns"] = (
        df.select_dtypes(include="object")
        .columns
        .tolist()
    )

    # -----------------------------
    # Datetime Columns
    # -----------------------------
    analysis["datetime_columns"] = (
        df.select_dtypes(include=["datetime", "datetime64[ns]"])
        .columns
        .tolist()
    )

    logger.info("Numeric Columns: %d", len(analysis["numeric_columns"]))
    logger.info("Text Columns: %d", len(analysis["text_columns"]))
    logger.info("Datetime Columns: %d", len(analysis["datetime_columns"]))

    logger.info("Dataset analysis completed")

    return analysis