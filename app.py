from flask import Flask, render_template, send_file
import config
import os
from logger import get_logger, setup_logging
from routes.upload import register_upload_routes

setup_logging()
logger = get_logger(__name__)

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = config.UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/download/pdf")
def download_pdf():

    return send_file(
        os.path.join(config.OUTPUT_FOLDER, "analytics_report.pdf"),
        as_attachment=True
    )

register_upload_routes(app)


if __name__ == "__main__":
    logger.info("Starting Flask app on 0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000)