from fpdf import FPDF

# --------------------------------
# Generate PDF report
# --------------------------------

def generate_report(
    filename,
    rows,
    cols,
    missing_values,
    anomalies
):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font(
        "Arial",
        size=16
    )

    pdf.cell(
        200,
        10,
        txt="AI Dataset Analysis Report",
        ln=True,
        align='C'
    )

    pdf.ln(10)

    pdf.set_font(
        "Arial",
        size=12
    )

    pdf.cell(
        200,
        10,
        txt=f"Rows: {rows}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"Columns: {cols}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"Missing Values: {missing_values}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"Detected Anomalies: {anomalies}",
        ln=True
    )

    output_path = "AI_Report.pdf"

    pdf.output(output_path)

    return output_path