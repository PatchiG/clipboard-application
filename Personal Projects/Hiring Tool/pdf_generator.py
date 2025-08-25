from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from io import BytesIO

class PDFGenerator:
    """Generate PDF files from resume text"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.body_style = ParagraphStyle(
            'CustomBody',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6,
            fontName='Helvetica'
        )
    
    def generate_pdf(self, resume_text: str) -> bytes:
        """Generate PDF from resume text"""
        try:
            buffer = BytesIO()
            
            # Create PDF document
            doc = SimpleDocTemplate(
                buffer,
                pagesize=letter,
                rightMargin=0.75*inch,
                leftMargin=0.75*inch,
                topMargin=0.75*inch,
                bottomMargin=0.75*inch
            )
            
            # Convert text to paragraphs
            story = []
            for line in resume_text.split('\n'):
                if line.strip():
                    story.append(Paragraph(line.strip(), self.body_style))
                else:
                    story.append(Spacer(1, 6))
            
            # Build PDF
            doc.build(story)
            
            pdf_bytes = buffer.getvalue()
            buffer.close()
            
            return pdf_bytes
            
        except Exception as e:
            return b""