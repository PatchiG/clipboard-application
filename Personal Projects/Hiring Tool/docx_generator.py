from docx import Document
from docx.shared import Inches, Pt
from io import BytesIO

class DOCXGenerator:
    """Generate DOCX files from resume text"""
    
    def __init__(self):
        pass
    
    def generate_docx(self, resume_text: str) -> bytes:
        """Generate DOCX from resume text"""
        try:
            # Create document
            doc = Document()
            
            # Set document margins
            sections = doc.sections
            for section in sections:
                section.top_margin = Inches(0.75)
                section.bottom_margin = Inches(0.75)
                section.left_margin = Inches(0.75)
                section.right_margin = Inches(0.75)
            
            # Add content as simple paragraphs
            for line in resume_text.split('\n'):
                if line.strip():
                    paragraph = doc.add_paragraph()
                    run = paragraph.add_run(line.strip())
                    run.font.size = Pt(10)
                    run.font.name = 'Calibri'
            
            # Save to buffer
            buffer = BytesIO()
            doc.save(buffer)
            buffer.seek(0)
            
            return buffer.getvalue()
            
        except Exception as e:
            return b""