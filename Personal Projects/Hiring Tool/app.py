import streamlit as st
import os
from dotenv import load_dotenv
from document_parser import DocumentParser
from resume_optimizer import ResumeOptimizer
from pdf_generator import PDFGenerator
from docx_generator import DOCXGenerator

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Resume Optimizer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main title
st.title("🎯 AI Resume Optimizer")
st.markdown("Tailor your resume to match job requirements perfectly!")

# Sidebar for inputs
st.sidebar.header("📋 Input Details")

# File upload
uploaded_file = st.sidebar.file_uploader(
    "Upload Your Resume",
    type=['pdf', 'docx'],
    help="Upload your resume in PDF or DOCX format"
)

# Job details input
job_title = st.sidebar.text_input("Job Title/Role", placeholder="e.g., Senior Data Engineer")
# Removed company name input - focusing only on job requirements
# company_name = st.sidebar.text_input("Company Name", placeholder="e.g., Google, Microsoft")
job_description = st.sidebar.text_area(
    "Job Description",
    height=200,
    placeholder="Paste the complete job description here..."
)

# Process button
process_button = st.sidebar.button("🚀 Optimize Resume", type="primary")

# Main content area
if not uploaded_file:
    st.info("👆 Please upload your resume to get started")
    st.markdown("""
    ### How it works:
    1. **Upload** your resume (PDF or DOCX)
    2. **Enter** job title and job description
    3. **Click** optimize to get AI-powered suggestions
    4. **Review** the optimized version
    """)
    
elif not all([job_title, job_description]):
    st.warning("Please fill in job title and job description in the sidebar")
    
elif process_button:
    try:
        # Initialize components
        parser = DocumentParser()
        optimizer = ResumeOptimizer()
        pdf_gen = PDFGenerator()
        docx_gen = DOCXGenerator()
        
        # Parse resume
        with st.spinner("📖 Reading your resume..."):
            resume_text = parser.parse_document(uploaded_file)
        
        st.success("✅ Resume parsed successfully!")
        
        # Skip company analysis - focus on job requirements only
        
        # Optimize resume
        with st.spinner("🤖 AI is optimizing your resume..."):
            optimized_resume = optimizer.optimize_resume(
                resume_text=resume_text,
                job_title=job_title,
                job_description=job_description
            )
        
        # Display results
        st.success("🎉 Resume optimization complete!")
        
        # Create two columns for comparison
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📄 Original Resume")
            st.text_area("", value=resume_text, height=600, disabled=True)
        
        with col2:
            st.subheader("✨ Optimized Resume")
            st.text_area("", value=optimized_resume, height=600, disabled=True)
        
        # Download section
        st.markdown("---")
        st.subheader("📥 Download Options")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.download_button(
                label="📄 Download as TXT",
                data=optimized_resume,
                file_name=f"optimized_resume_{job_title.lower().replace(' ', '_')}.txt",
                mime="text/plain"
            )
        
        with col2:
            pdf_data = pdf_gen.generate_pdf(optimized_resume)
            st.download_button(
                label="📑 Download as PDF",
                data=pdf_data,
                file_name=f"optimized_resume_{job_title.lower().replace(' ', '_')}.pdf",
                mime="application/pdf"
            )
        
        with col3:
            docx_data = docx_gen.generate_docx(optimized_resume)
            st.download_button(
                label="📝 Download as DOCX",
                data=docx_data,
                file_name=f"optimized_resume_{job_title.lower().replace(' ', '_')}.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
        
        # Analysis insights
        st.markdown("---")
        st.subheader("🔍 Optimization Insights")
        with st.expander("View Analysis Details"):
            st.write(f"**Optimized for Role:** {job_title}")
            st.write("**Focus:** Job requirements and skill matching")
            st.write("**AI Model:** Ollama (Local) or Claude API")
            
    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")
        st.info("Please check your inputs and try again.")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit and AI")