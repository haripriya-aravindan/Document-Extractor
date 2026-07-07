import os
import json
import pandas as pd


def export_json(metrics, output_folder):
    filepath = os.path.join(output_folder, "metrics.json")

    with open(filepath, "w") as file:
        json.dump(metrics, file, indent=4, default=str)

    return filepath


def export_csv(df, output_folder):
    filepath = os.path.join(output_folder, "cleaned_data.csv")
    df.to_csv(filepath, index=False)
    return filepath


def export_excel(df, output_folder):
    filepath = os.path.join(output_folder, "cleaned_data.xlsx")
    df.to_excel(filepath, index=False)
    return filepath