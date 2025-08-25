import requests
from bs4 import BeautifulSoup
import streamlit as st
import time
import re

class CompanyAnalyzer:
    """Analyzes company information to understand culture, values, and requirements"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def get_company_info(self, company_name):
        """
        Gather basic company information
        
        Args:
            company_name (str): Name of the company
            
        Returns:
            dict: Company information including description, values, etc.
        """
        try:
            info = {
                'name': company_name,
                'description': '',
                'values': [],
                'industry': '',
                'keywords': []
            }
            
            # Try to get basic info from multiple sources
            info.update(self._search_company_website(company_name))
            info.update(self._get_industry_keywords(company_name))
            
            return info
            
        except Exception as e:
            st.warning(f"Could not fetch company info: {str(e)}")
            return {
                'name': company_name,
                'description': f"Unable to fetch detailed information for {company_name}",
                'values': [],
                'industry': '',
                'keywords': []
            }
    
    def _search_company_website(self, company_name):
        """Search for company website and extract basic info"""
        try:
            # Common company website patterns
            possible_urls = [
                f"https://www.{company_name.lower().replace(' ', '')}.com",
                f"https://{company_name.lower().replace(' ', '')}.com",
                f"https://www.{company_name.lower().replace(' ', '')}.io",
                f"https://{company_name.lower().replace(' ', '')}.io"
            ]
            
            for url in possible_urls:
                try:
                    response = self.session.get(url, timeout=5)
                    if response.status_code == 200:
                        return self._extract_website_info(response.text, company_name)
                except:
                    continue
            
            # If direct website access fails, try Google search
            return self._google_search_company(company_name)
            
        except Exception as e:
            return {'description': f"Basic information gathering for {company_name}"}
    
    def _extract_website_info(self, html_content, company_name):
        """Extract relevant information from company website"""
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Extract description from meta tags or about sections
            description = ""
            
            # Try meta description first
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            if meta_desc:
                description = meta_desc.get('content', '')
            
            # Look for about/mission sections
            if not description:
                about_sections = soup.find_all(['p', 'div'], string=re.compile(r'(about|mission|vision|company)', re.I))
                for section in about_sections:
                    parent = section.parent or section
                    text = parent.get_text().strip()
                    if len(text) > 50 and len(text) < 500:
                        description = text
                        break
            
            # Extract potential values/keywords
            keywords = self._extract_keywords_from_text(html_content)
            
            return {
                'description': description[:500] if description else f"{company_name} - Technology company",
                'keywords': keywords
            }
            
        except Exception as e:
            return {'description': f"{company_name} - Technology company"}
    
    def _google_search_company(self, company_name):
        """Fallback: Search for company information"""
        # This is a simplified version - in production, you'd use Google Custom Search API
        try:
            # For now, return basic industry-based information
            tech_keywords = ['innovative', 'technology', 'software', 'digital', 'data', 'cloud', 'AI', 'machine learning']
            
            return {
                'description': f"{company_name} is a technology company focused on innovation and digital solutions.",
                'keywords': tech_keywords[:5]  # Limit keywords
            }
        except:
            return {'description': f"{company_name} - Technology company"}
    
    def _get_industry_keywords(self, company_name):
        """Get industry-specific keywords based on company name and common patterns"""
        # This is a simplified keyword mapping - in production, you'd use more sophisticated NLP
        keyword_mapping = {
            'tech': ['software development', 'agile', 'DevOps', 'cloud computing', 'API', 'microservices'],
            'finance': ['financial services', 'compliance', 'risk management', 'fintech', 'regulatory'],
            'healthcare': ['healthcare', 'HIPAA', 'medical devices', 'patient care', 'clinical'],
            'retail': ['e-commerce', 'customer experience', 'inventory management', 'retail'],
            'consulting': ['consulting', 'client engagement', 'project management', 'strategic planning']
        }
        
        # Simple industry detection based on company name
        company_lower = company_name.lower()
        detected_keywords = []
        
        if any(word in company_lower for word in ['tech', 'software', 'systems', 'data', 'digital']):
            detected_keywords.extend(keyword_mapping['tech'])
        elif any(word in company_lower for word in ['bank', 'financial', 'capital', 'fund']):
            detected_keywords.extend(keyword_mapping['finance'])
        elif any(word in company_lower for word in ['health', 'medical', 'pharma', 'bio']):
            detected_keywords.extend(keyword_mapping['healthcare'])
        elif any(word in company_lower for word in ['retail', 'shop', 'commerce', 'store']):
            detected_keywords.extend(keyword_mapping['retail'])
        else:
            # Default to tech keywords
            detected_keywords.extend(keyword_mapping['tech'][:3])
        
        return {
            'industry_keywords': detected_keywords[:5]  # Limit to 5 keywords
        }
    
    def _extract_keywords_from_text(self, text):
        """Extract relevant keywords from text content"""
        # Common business/tech keywords to look for
        important_keywords = [
            'innovation', 'technology', 'digital', 'data', 'analytics', 'cloud',
            'artificial intelligence', 'machine learning', 'automation', 'scalability',
            'customer', 'solution', 'platform', 'software', 'development',
            'collaboration', 'agile', 'DevOps', 'security', 'privacy'
        ]
        
        text_lower = text.lower()
        found_keywords = []
        
        for keyword in important_keywords:
            if keyword in text_lower:
                found_keywords.append(keyword)
        
        return found_keywords[:8]  # Limit to 8 keywords