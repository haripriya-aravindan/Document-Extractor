from flask import request, render_template
import os

from analytics.analyzer import analyze_dataset
from analytics.dynamic_metrics import generate_dynamic_metrics

import config
from logger import get_logger
from utils.validator import allowed_file
from processing.loader import load_dataset
from processing.cleaner import clean_dataset
from analytics.metrics import generate_metrics
# from utils.exporter import (export_json, export_csv, export_excel)
from utils.exporter import generate_pdf_report
from analytics.metrics import (generate_metrics,generate_chart_data)


 
logger = get_logger(__name__)


def register_upload_routes(app):

    @app.route("/upload", methods=["POST"])
    def upload_file():

        if "dataset_file" not in request.files:
            logger.warning("Upload request missing dataset_file")
            return "No file uploaded"

        file = request.files["dataset_file"]

        if file.filename == "":
            logger.warning("Upload request contained empty filename")
            return "No file selected"

        if not allowed_file(file.filename):
            logger.warning("Invalid file type submitted: %s", file.filename)
            return "Invalid file type"

        filepath = os.path.join(config.UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        logger.info("Saved upload to %s", filepath)

        df = load_dataset(filepath)
        df = clean_dataset(df)
        
        analysis = analyze_dataset(df)

        dynamic_metrics = generate_dynamic_metrics(df, analysis)

        metrics = generate_metrics(df)
        chart_data = generate_chart_data(df)
        # json_path = export_json(metrics, config.OUTPUT_FOLDER)
        # csv_path = export_csv(df, config.OUTPUT_FOLDER)
        # excel_path = export_excel(df, config.OUTPUT_FOLDER)
        pdf_path = generate_pdf_report(metrics,analysis,config.OUTPUT_FOLDER)
        
        pdf_path = generate_pdf_report(metrics,analysis,config.OUTPUT_FOLDER)

        logger.info("Processed upload %s; metrics generated", file.filename)
        logger.debug("Metrics values: %s", metrics)

        preview = df.head(10).to_dict(orient="records")
        columns = df.columns.tolist()

        return render_template(
    "dashboard.html",
    metrics=metrics,
    analysis=analysis,
    dynamic_metrics=dynamic_metrics,
    preview=preview,
    columns=columns,
    chart_data=chart_data,
)