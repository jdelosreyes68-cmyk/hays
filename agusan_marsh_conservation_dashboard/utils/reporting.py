import io
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

def excel_report(sheets):
    b=io.BytesIO()
    with pd.ExcelWriter(b,engine='openpyxl') as writer:
        for name,df in sheets.items(): df.to_excel(writer,sheet_name=name[:31],index=False)
    return b.getvalue()

def pdf_report(title, paragraphs):
    b=io.BytesIO(); doc=SimpleDocTemplate(b,pagesize=A4); styles=getSampleStyleSheet(); story=[Paragraph(title,styles['Title']),Spacer(1,14)]
    for p in paragraphs: story += [Paragraph(str(p),styles['BodyText']),Spacer(1,8)]
    doc.build(story); return b.getvalue()
