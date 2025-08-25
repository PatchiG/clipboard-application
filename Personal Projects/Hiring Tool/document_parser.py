import PyPDF2
from docx import Document
import streamlit as st
from io import BytesIO

class DocumentParser:
    """Handles parsing of PDF and DOCX resume files"""
    
    def parse_document(self, uploaded_file):
        """
        Parse uploaded document and return text content
        
        Args:
            uploaded_file: Streamlit uploaded file object
            
        Returns:
            str: Extracted text from the document
        """
        file_type = uploaded_file.type
        
        if file_type == "application/pdf":
            return self._parse_pdf(uploaded_file)
        elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            return self._parse_docx(uploaded_file)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
    
    def _parse_pdf(self, uploaded_file):
        """Extract text from PDF file"""
        try:
            # Create a BytesIO object from the uploaded file
            pdf_bytes = BytesIO(uploaded_file.read())
            pdf_reader = PyPDF2.PdfReader(pdf_bytes)
            
            text = ""
            for page_num, page in enumerate(pdf_reader.pages):
                try:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                except Exception as e:
                    st.warning(f"Could not extract text from page {page_num + 1}: {str(e)}")
            
            if not text.strip():
                raise ValueError("No text could be extracted from the PDF. The file might be image-based or corrupted.")
            
            return text.strip()
            
        except Exception as e:
            raise Exception(f"Error parsing PDF: {str(e)}")
    
    def _parse_docx(self, uploaded_file):
        """Extract text from DOCX file"""
        try:
            # Create a BytesIO object from the uploaded file
            docx_bytes = BytesIO(uploaded_file.read())
            doc = Document(docx_bytes)
            
            text = ""
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text += paragraph.text + "\n"
            
            # Also extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            text += cell.text + "\n"
            
            if not text.strip():
                raise ValueError("No text could be extracted from the DOCX file.")
            
            return text.strip()
            
        except Exception as e:
            raise Exception(f"Error parsing DOCX: {str(e)}")
    
    def clean_text(self, text):
        """Clean and normalize extracted text"""
        # Remove excessive whitespace
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        # Join lines back together
        cleaned_text = '\n'.join(lines)
        
        # Remove any weird characters that might have been extracted
        cleaned_text = cleaned_text.replace('\x0c', '')  # Form feed
        cleaned_text = cleaned_text.replace('\x0b', '')  # Vertical tab
        
        return cleaned_text