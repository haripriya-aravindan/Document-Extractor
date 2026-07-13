from logger import get_logger

logger = get_logger(__name__)

def generate_metrics(df):
    logger.info("Generating dashboard metrics")
    metrics = {}

    # Total products
    metrics["total_products"] = len(df)

    # Average rating
    if "rating" in df.columns:
        metrics["average_rating"] = round(df["rating"].mean(), 2)

    # Highest rated product
    if "rating" in df.columns and "product_name" in df.columns:
        highest = df.loc[df["rating"].idxmax()]
        metrics["highest_rated_product"] = highest["product_name"]
        metrics["highest_rating"] = highest["rating"]

    # Most reviewed product
    if "rating_count" in df.columns and "product_name" in df.columns:
        most_reviewed = df.loc[df["rating_count"].idxmax()]
        metrics["most_reviewed_product"] = most_reviewed["product_name"]
        metrics["review_count"] = most_reviewed["rating_count"]
        
        
    # print("Columns:", df.columns)
    # print("First 5 discounted prices:")
    # print(df["discounted_price"].head())
    # print("NaN count:", df["discounted_price"].isna().sum())
    # print("Total rows:", len(df))

    # Price analytics
    if "discounted_price" in df.columns:
        metrics["average_price"] = round(df["discounted_price"].mean(), 2)
        metrics["highest_price"] = df["discounted_price"].max()
        metrics["lowest_price"] = df["discounted_price"].min()

    # Discount analytics
    if "discount_percentage" in df.columns:
        metrics["average_discount"] = round( df["discount_percentage"].mean(), 2)
        metrics["max_discount"] = df["discount_percentage"].max()

    # Category analytics
    if "category" in df.columns:
        metrics["total_categories"] = df["category"].nunique()

        metrics["top_categories"] = ( df["category"].value_counts().head(5) .to_dict())

    return metrics


def generate_chart_data(df):
    charts = {}

    # Rating Distribution
    if "rating" in df.columns:
        rating_counts = (
            df["rating"]
            .round(1)
            .value_counts()
            .sort_index()
        )

        charts["rating_chart"] = {
            "labels": [str(x) for x in rating_counts.index],
            "values": rating_counts.tolist()
        }

    # Top Categories
    if "category" in df.columns:
        top = df["category"].value_counts().head(10)

        charts["category_chart"] = {
            "labels": top.index.tolist(),
            "values": top.values.tolist()
        }

    # Price Comparison
    if "discounted_price" in df.columns:
        top_price = (
            df.nlargest(10, "discounted_price")
            [["product_name", "discounted_price"]]
        )

        charts["price_chart"] = {
            "labels": top_price["product_name"].tolist(),
            "values": top_price["discounted_price"].tolist()
        }

    # Discount Distribution
    if "discount_percentage" in df.columns:
        discount = (
            df["discount_percentage"]
            .value_counts()
            .sort_index()
        )

        charts["discount_chart"] = {
            "labels": discount.index.astype(str).tolist(),
            "values": discount.values.tolist()
        }

    return charts