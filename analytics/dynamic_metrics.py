import pandas as pd

from logger import get_logger

logger = get_logger(__name__)


def generate_dynamic_metrics(df, analysis):
    """
    Generate generic statistics for any dataset.
    """

    logger.info("Generating dynamic metrics")

    dynamic_metrics = {}

    
    # Numeric Columns
   

    numeric_stats = {}

    for column in analysis["numeric_columns"]:

        logger.info("Analyzing numeric column: %s", column)

        numeric_stats[column] = {
            "count": int(df[column].count()),
            "mean": round(df[column].mean(), 2),
            "median": round(df[column].median(), 2),
            "minimum": round(df[column].min(), 2),
            "maximum": round(df[column].max(), 2),
            "std": round(df[column].std(), 2),
        }

    dynamic_metrics["numeric"] = numeric_stats

   
    # Text Columns


    text_stats = {}

    for column in analysis["text_columns"]:

        logger.info("Analyzing text column: %s", column)

        text_stats[column] = {
            "unique_values": int(df[column].nunique()),

            "most_common": (
                df[column].mode().iloc[0]
                if not df[column].mode().empty
                else "N/A"
            ),

            "missing": int(df[column].isna().sum()),
        }

    dynamic_metrics["text"] = text_stats

    logger.info("Dynamic metrics generated successfully")

    return dynamic_metrics