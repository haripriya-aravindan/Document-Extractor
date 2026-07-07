from flask import request, render_template
import os
import config
from utils.validator import allowed_file
from processing.loader import load_dataset
from processing.cleaner import clean_dataset
from analytics.metrics import generate_metrics
from utils.exporter import (export_json,export_csv,export_excel)
 

def register_upload_routes(app):

    @app.route("/upload", methods=["POST"])
    def upload_file():

        if "dataset_file" not in request.files:
            return "No file uploaded"

        file = request.files["dataset_file"]

        if file.filename == "":
            return "No file selected"

        if not allowed_file(file.filename):
            return "Invalid file type"

        filepath = os.path.join(config.UPLOAD_FOLDER, file.filename)

        file.save(filepath)

        df = load_dataset(filepath)
        df = clean_dataset(df)
        metrics = generate_metrics(df)
        json_path = export_json(metrics, config.OUTPUT_FOLDER)
        csv_path = export_csv(df, config.OUTPUT_FOLDER)
        excel_path = export_excel(df, config.OUTPUT_FOLDER)

        print(metrics)

        return render_template("dashboard.html",metrics=metrics)
