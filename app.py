from flask import Flask, render_template,send_file
import config
import os
from routes.upload import register_upload_routes

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = config.UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/download/json")
def download_json():
    return send_file(
        os.path.join("output", "metrics.json"),
        as_attachment=True
    )
    
@app.route("/download/csv")
def download_csv():
    return send_file(
        os.path.join("output", "cleaned_data.csv"),
        as_attachment=True
    )
    

@app.route("/download/excel")
def download_excel():
    return send_file(
        os.path.join("output", "cleaned_data.xlsx"),
        as_attachment=True
    )



register_upload_routes(app)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)