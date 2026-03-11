from flask import Flask, render_template, request, send_file
from fpdf import FPDF
import io

app = Flask(__name__)

def clean_text(text):
    if not text:
        return ""
    return text.replace("–","-").replace("—","-").replace("’","'").replace("“",'"').replace("”",'"')

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate_resume", methods=["POST"])
def generate_resume():

    name = clean_text(request.form.get("name"))
    email = clean_text(request.form.get("email"))
    education = clean_text(request.form.get("education"))
    skills = clean_text(request.form.get("skills"))
    projects = clean_text(request.form.get("projects"))

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial","B",20)
    pdf.cell(0,10,name,ln=True)

    pdf.set_font("Arial","",12)
    pdf.cell(0,8,email,ln=True)

    pdf.ln(10)

    pdf.set_font("Arial","B",14)
    pdf.cell(0,8,"Education",ln=True)

    pdf.set_font("Arial","",12)
    pdf.multi_cell(0,8,education)

    pdf.ln(5)

    pdf.set_font("Arial","B",14)
    pdf.cell(0,8,"Skills",ln=True)

    pdf.set_font("Arial","",12)
    pdf.multi_cell(0,8,skills)

    pdf.ln(5)

    pdf.set_font("Arial","B",14)
    pdf.cell(0,8,"Projects",ln=True)

    pdf.set_font("Arial","",12)
    pdf.multi_cell(0,8,projects)

    pdf_bytes = pdf.output(dest="S").encode("latin1")

    buffer = io.BytesIO(pdf_bytes)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="resume.pdf",
        mimetype="application/pdf"
    )

if __name__ == "__main__":
    app.run(debug=True)