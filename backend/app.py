from flask import Flask, request, send_file
from flask_cors import CORS
from pdf_generator import gerar_pdf

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "API CTR OK"

@app.route("/gerar", methods=["POST"])
def gerar():
    data = request.json

    pdf = gerar_pdf(
        modo=data.get("modo"),
        origem=data.get("origem"),
        endereco=data.get("endereco"),
        ctrs=data.get("ctrs"),
        placa=data.get("placa"),
        data=data.get("data")
    )

    return send_file(pdf, as_attachment=True, download_name="ctrs.pdf", mimetype="application/pdf")
