import os
import re
from anthropic import Anthropic
from typing import Dict, Any
import streamlit as st
import requests
import json

class ResumeOptimizer:
    """Main class for optimizing resumes using AI"""
    
    def __init__(self):
        self.anthropic_client = None
        self._setup_ai_client()
    
    def _setup_ai_client(self):
        """Setup Anthropic Claude client if API key is available"""
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if api_key:
            try:
                self.anthropic_client = Anthropic(api_key=api_key)
            except Exception as e:
                st.warning(f"Could not initialize Claude API: {str(e)}")
    
    def optimize_resume(self, resume_text: str, job_title: str, company_name: str, 
                       job_description: str, company_info: Dict[str, Any] = None) -> str:
        """
        Optimize resume based on job requirements
        
        Args:
            resume_text: Original resume content
            job_title: Target job title
            company_name: Target company name  
            job_description: Job description text
            company_info: Additional company information
            
        Returns:
            str: Optimized resume content
        """
        
        try:
            # Extract key information from job description
            jd_analysis = self._analyze_job_description(job_description, job_title)
            
            # Use Claude API if available, otherwise use local optimization
            if self.anthropic_client:
                return self._optimize_with_claude(
                    resume_text, job_title, company_name, 
                    job_description, jd_analysis, company_info
                )
            else:
                return self._optimize_locally(
                    resume_text, job_title, company_name, 
                    jd_analysis, company_info
                )
                
        except Exception as e:
            st.error(f"Error during optimization: {str(e)}")
            return resume_text  # Return original if optimization fails
    
    def _analyze_job_description(self, job_description: str, job_title: str) -> Dict[str, Any]:
        """Extract key requirements and skills from job description"""
        
        analysis = {
            'required_skills': [],
            'preferred_skills': [],
            'keywords': [],
            'experience_level': '',
            'key_responsibilities': []
        }
        
        jd_lower = job_description.lower()
        
        # Extract skills (common patterns)
        skill_patterns = [
            r'(?:experience with|knowledge of|proficient in|skilled in|expertise in)\s+([^.]+)',
            r'(?:required|must have|should have):\s*([^.]+)',
            r'(?:technologies|tools|languages):\s*([^.]+)'
        ]
        
        for pattern in skill_patterns:
            matches = re.findall(pattern, jd_lower)
            for match in matches:
                # Clean and split skills
                skills = [skill.strip() for skill in match.split(',')]
                analysis['required_skills'].extend(skills[:5])  # Limit to avoid too many
        
        # Extract common tech keywords
        tech_keywords = [
            'python', 'java', 'javascript', 'react', 'node.js', 'sql', 'aws', 'azure',
            'docker', 'kubernetes', 'git', 'agile', 'scrum', 'devops', 'ci/cd',
            'machine learning', 'data science', 'analytics', 'api', 'rest', 'microservices'
        ]
        
        found_keywords = [keyword for keyword in tech_keywords if keyword in jd_lower]
        analysis['keywords'] = found_keywords
        
        # Determine experience level
        if any(term in jd_lower for term in ['senior', '5+ years', 'lead', 'principal']):
            analysis['experience_level'] = 'senior'
        elif any(term in jd_lower for term in ['mid-level', '3+ years', '2+ years']):
            analysis['experience_level'] = 'mid-level'
        else:
            analysis['experience_level'] = 'entry-level'
        
        return analysis
    
    def _optimize_with_claude(self, resume_text: str, job_title: str, company_name: str,
                             job_description: str, jd_analysis: Dict, company_info: Dict = None) -> str:
        """Optimize resume using Claude API"""
        
        company_context = ""
        if company_info and company_info.get('description'):
            company_context = f"Company Background: {company_info['description']}\n"
            if company_info.get('keywords'):
                company_context += f"Company Focus Areas: {', '.join(company_info['keywords'])}\n"
        
        prompt = f"""You are an expert resume optimization specialist. Your task is to rewrite and enhance a resume to better match a specific job opportunity.

Job Details:
- Position: {job_title}
- Company: {company_name}
{company_context}

Key Requirements from Job Description:
- Required Skills: {', '.join(jd_analysis['required_skills'][:10])}
- Important Keywords: {', '.join(jd_analysis['keywords'][:15])}
- Experience Level: {jd_analysis['experience_level']}

Job Description:
{job_description[:1500]}

Current Resume:
{resume_text}

Instructions:
1. Rewrite bullet points to better highlight relevant experience using keywords from the job description
2. Emphasize skills and technologies mentioned in the job requirements  
3. Quantify achievements where possible
4. Use action verbs that align with the job requirements
5. Maintain truthfulness - don't add false information, only rephrase existing experience
6. Keep the same overall structure and sections
7. Ensure the language matches the company culture and job level
8. Optimize for ATS (Applicant Tracking Systems) by including relevant keywords naturally

Return only the optimized resume content, maintaining the original format and structure."""

        try:
            response = self.anthropic_client.messages.create(
                model="claude-3-haiku-20240307",  # Using Haiku for cost efficiency
                max_tokens=4000,
                temperature=0.3,
                messages=[{"role": "user", "content": prompt}]
            )
            
            return response.content[0].text
            
        except Exception as e:
            st.error(f"Claude API error: {str(e)}")
            return self._optimize_locally(resume_text, job_title, company_name, jd_analysis, company_info)
    
    def _optimize_locally(self, resume_text: str, job_title: str, company_name: str,
                         jd_analysis: Dict, company_info: Dict = None) -> str:
        """Fallback local optimization using rule-based approach"""
        
        optimized_lines = []
        resume_lines = resume_text.split('\n')
        
        # Keywords to emphasize
        important_keywords = set(jd_analysis['keywords'] + jd_analysis['required_skills'])
        
        for line in resume_lines:
            if line.strip():
                # Check if this line contains skills or achievements
                if any(keyword.lower() in line.lower() for keyword in important_keywords):
                    # Enhance lines that contain relevant keywords
                    enhanced_line = self._enhance_line(line, important_keywords)
                    optimized_lines.append(enhanced_line)
                else:
                    optimized_lines.append(line)
            else:
                optimized_lines.append(line)
        
        # Add a note about the optimization
        optimized_text = '\n'.join(optimized_lines)
        optimized_text += f"\n\n--- Resume optimized for {job_title} at {company_name} ---"
        
        return optimized_text
    
    def _enhance_line(self, line: str, keywords: set) -> str:
        """Enhance a resume line with better action verbs and keywords"""
        
        # Simple enhancements
        enhanced = line
        
        # Replace weak verbs with stronger ones
        verb_replacements = {
            'worked on': 'developed',
            'helped with': 'contributed to',
            'did': 'executed',
            'made': 'created',
            'used': 'leveraged',
            'was responsible for': 'managed'
        }
        
        for weak, strong in verb_replacements.items():
            if weak in enhanced.lower():
                enhanced = enhanced.replace(weak, strong)
        
        return enhanced