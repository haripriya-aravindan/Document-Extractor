import pandas as pd
import re
from logger import get_logger

logger = get_logger(__name__)


def clean_price(value):
    if pd.isna(value):
        return None

    value = str(value)

    # Keeeping only digits and decimal point
    value = re.sub(r"[^0-9.]", "", value)

    if value == "":
        return None

    try:
        return float(value)
    except:
        return None


def clean_rating_count(value):
    if pd.isna(value):
        return None

    value = str(value)
    value = value.replace(",", "").strip()

    try:
        return int(value)
    except:
        return None


def clean_discount(value):
    if pd.isna(value):
        return None

    value = str(value)
    value = value.replace("%", "")
    value = value.strip()

    try:
        return float(value)
    except:
        return None


def clean_text(text):
    if pd.isna(text):
        return ""

    text = str(text).strip()
    text = re.sub(r"\s+", " ", text)

    return text


def clean_dataset(df):
    logger.info("Starting dataset cleaning")
    logger.info("Original dataset shape: %s", df.shape)
    df = df.copy()

    # Remove fully empty rows
    df = df.dropna(how="all")

    # remove duplicate rows
    df = df.drop_duplicates()

    # Clean price columns
    if "discounted_price" in df.columns:
        df["discounted_price"] = df["discounted_price"].apply(clean_price)
        
    logger.debug("After cleaning prices: %s", df["discounted_price"].head(6).tolist())

    if "actual_price" in df.columns:
        df["actual_price"] = df["actual_price"].apply(clean_price)

    # clean rating count
    if "rating_count" in df.columns:
        df["rating_count"] = df["rating_count"].apply(clean_rating_count)

    # clean discount column
    if "discount_percentage" in df.columns:
        df["discount_percentage"] = df["discount_percentage"].apply(clean_discount)

    # clean text columns
    text_columns = [
        "product_name",
        "category",
        "about_product",
        "review_content"
    ]

    for col in text_columns:
        if col in df.columns:
            df[col] = df[col].apply(clean_text)

    # clean rating column
    if "rating" in df.columns:
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
        df["rating"] = df["rating"].fillna(df["rating"].median())

    return df