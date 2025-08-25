# 🎯 AI Resume Optimizer

An intelligent web application that tailors your resume to match specific job requirements using AI technology.

## Features

- **📄 Document Parsing**: Supports PDF and DOCX resume formats
- **🤖 AI-Powered Optimization**: Uses Claude API for intelligent resume enhancement
- **🏢 Company Analysis**: Researches company information and values
- **🔍 Job Description Analysis**: Extracts key skills and requirements
- **📊 Side-by-Side Comparison**: View original vs optimized resume
- **📥 Export Options**: Download optimized resume as text file

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Environment Variables**:
   - Copy `.env.example` to `.env`
   - Add your Anthropic API key:
     ```
     ANTHROPIC_API_KEY=your_claude_api_key_here
     ```

3. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

## Usage

1. **Upload Resume**: Upload your resume in PDF or DOCX format
2. **Enter Job Details**: Fill in job title, company name, and job description
3. **Click Optimize**: Let AI analyze and optimize your resume
4. **Review Results**: Compare original vs optimized versions
5. **Download**: Save the optimized resume

## How It Works

1. **Document Parsing**: Extracts text from your uploaded resume
2. **Job Analysis**: Analyzes job description for key skills and requirements
3. **Company Research**: Gathers basic company information and culture
4. **AI Optimization**: Uses Claude to rewrite and enhance resume content
5. **Presentation**: Displays results with comparison and insights

## Technology Stack

- **Frontend**: Streamlit (Python web framework)
- **Document Processing**: PyPDF2, python-docx
- **AI Processing**: Anthropic Claude API
- **Web Scraping**: BeautifulSoup, requests
- **Environment**: Python 3.8+

## Cost Considerations

- **Claude API**: ~$0.002 per 1K tokens (very affordable for resume processing)
- **Free Tier**: Anthropic provides free credits for new users
- **Estimated Cost**: $2-5/month for moderate usage (50+ resumes)

## Future Enhancements

- [ ] PDF/DOCX export of optimized resumes
- [ ] Multiple AI model support (GPT-4, local models)
- [ ] Enhanced company research with LinkedIn integration  
- [ ] Resume templates and formatting options
- [ ] Batch processing for multiple job applications
- [ ] ATS scoring and optimization feedback

## Contributing

Feel free to submit issues and enhancement requests!