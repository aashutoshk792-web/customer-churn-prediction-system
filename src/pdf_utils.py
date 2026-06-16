from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def generate_pdf_report(
    dataframe,
    file_path
):

    pdf = SimpleDocTemplate(
        file_path
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Customer Churn Prediction Report",
            styles["Title"]
        )
    )

    elements.append(
        Spacer(1, 12)
    )

    elements.append(
        Paragraph(
            f"Total Records: {len(dataframe)}",
            styles["BodyText"]
        )
    )

    pdf.build(elements)