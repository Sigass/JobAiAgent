from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def save_pdf(filename, content):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []
    for line in content.split("\n"):
        elements.append(Paragraph(line, styles["Normal"]))

    doc.build(elements)